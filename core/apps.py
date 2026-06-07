from django.apps import AppConfig


class CoreConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'core'

    def ready(self):
        # Importing signals here ensures the @receiver decorators register
        # themselves when Django starts up.
        import core.signals  # noqa: F401
