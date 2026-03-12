from django.urls import path
from . import views

urlpatterns = [
    path('health/', views.health_check, name='health-check'),
    path('providers/', views.llm_providers_info, name='llm-providers'),
    # LLM provider info
    path('providers/', views.llm_providers_info, name='llm-providers'),

    # Generate search strategy (MAIN ENDPOINT)
    path('generate/', views.GenerateStrategyView.as_view(), name='generate'),

    # Query history
    path('queries/', views.QueryHistoryListView.as_view(), name='query-list'),
    path('queries/<str:query_id>/', views.QueryHistoryDetailView.as_view(), name='query-detail'),
]