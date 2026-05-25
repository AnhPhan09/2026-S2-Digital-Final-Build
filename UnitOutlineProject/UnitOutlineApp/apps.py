from django.apps import AppConfig

class UnitoutlineappConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'UnitOutlineApp'

    def ready(self):
        import UnitOutlineApp.signals