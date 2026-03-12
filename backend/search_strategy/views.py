from django.shortcuts import render

# Create your views here.
from datetime import datetime, timezone
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from rest_framework.views import APIView

@api_view(['GET'])
def health_check(request):
    """
    GET /api/health/
    Server alive hai ya nahi — yeh check karta hai.
    """
    db_status = "connected"
    try:
        from utils.mongodb import MongoDBClient
        mongo = MongoDBClient()
        mongo.client.admin.command("ping")
    except Exception:
        db_status = "disconnected"

    return Response({
        'status': 'ok',
        'service': 'AI Search Strategy Generator',
        'version': '1.0.0',
        'database': db_status,
        'timestamp': datetime.now(timezone.utc).isoformat(),
    })


@api_view(['GET'])
def llm_providers_info(request):
    from llm_engine.config import get_llm_config

    config = get_llm_config()
    return Response({
        'current_provider': config['provider'],
        'current_model': config['model'],
        'available_providers': ['groq', 'gemini', 'ollama'],
    })

class GenerateStrategyView(APIView):
    """
    POST /api/generate/

    Request body:
    {
        "problem_description": "Battery charging system that...",
        "domain": "patent",           (optional, default: patent)
        "max_concepts": 5              (optional, default: 5)
    }

    Response: Complete search strategy with concepts, synonyms,
              clusters, boolean query, strategies, exclusions.
    """

    def post(self, request):
        # ---- STEP A: Input validate karo ----
        data = request.data
        problem_description = data.get("problem_description", "").strip()

        # Check: problem_description diya ya nahi?
        if not problem_description:
            return Response(
                {"error": "problem_description is required"},
                status=status.HTTP_400_BAD_REQUEST,
            )

        # Check: minimum length
        if len(problem_description) < 10:
            return Response(
                {"error": "problem_description must be at least 10 characters"},
                status=status.HTTP_400_BAD_REQUEST,
            )

        domain = data.get("domain", "patent")
        max_concepts = data.get("max_concepts", 5)

        try:
            # ---- STEP B: LangGraph pipeline run karo ----
            from llm_engine.graph.workflow import run_search_strategy_pipeline

            result = run_search_strategy_pipeline(
                problem_description=problem_description,
                domain=domain,
                max_concepts=max_concepts,
            )

            # ---- STEP C: MongoDB mein save karo ----
            from utils.mongodb import MongoDBClient
            mongo = MongoDBClient()
            query_id = mongo.save_query(result)

            # Response mein query_id add karo
            result["query_id"] = query_id

            # ---- STEP D: Response bhejo ----
            return Response(result, status=status.HTTP_200_OK)

        except Exception as e:
            return Response(
                {
                    "error": "Generation failed",
                    "message": str(e),
                    "hint": "Check LLM provider config and API key in .env",
                },
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )


# ============================================
# 4. QUERY HISTORY — NAYA ENDPOINT
# Past queries list karo, details dekho, delete karo
# ============================================

class QueryHistoryListView(APIView):
    """
    GET /api/queries/
    Saari saved queries return karta hai (newest first).
    """

    def get(self, request):
        try:
            from utils.mongodb import MongoDBClient
            mongo = MongoDBClient()
            queries = mongo.list_queries(limit=50)

            # MongoDB datetime ko string mein convert karo
            for q in queries:
                if "generated_at" in q:
                    q["generated_at"] = q["generated_at"].isoformat()

            return Response(queries)
        except Exception as e:
            return Response(
                {"error": f"Failed to fetch history: {str(e)}"},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )


class QueryHistoryDetailView(APIView):
    """
    GET    /api/queries/<id>/   → Ek specific query ki full details
    DELETE /api/queries/<id>/   → Query delete karo
    """

    def get(self, request, query_id):
        try:
            from utils.mongodb import MongoDBClient
            mongo = MongoDBClient()
            query = mongo.get_query(query_id)

            if not query:
                return Response(
                    {"error": "Query not found"},
                    status=status.HTTP_404_NOT_FOUND,
                )

            # DateTime ko string mein convert karo
            if "generated_at" in query:
                query["generated_at"] = query["generated_at"].isoformat()

            return Response(query)
        except Exception as e:
            return Response(
                {"error": str(e)},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )

    def delete(self, request, query_id):
        try:
            from utils.mongodb import MongoDBClient
            mongo = MongoDBClient()
            deleted = mongo.delete_query(query_id)

            if not deleted:
                return Response(
                    {"error": "Query not found"},
                    status=status.HTTP_404_NOT_FOUND,
                )

            return Response({"message": "Query deleted successfully"})
        except Exception as e:
            return Response(
                {"error": str(e)},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )