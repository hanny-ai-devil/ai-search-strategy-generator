from django.apps import AppConfig


class SearchStrategyConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'search_strategy'

    def ready(self):
        from utils.langsmith_setup import setup_langsmith
        setup_langsmith()
