from django.apps import AppConfig


class AlibabaConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'Alibaba'
<<<<<<< HEAD
    def ready(self):
        import Alibaba.signals

=======
>>>>>>> 7cf5a6f0e875bf2e8586cbc2edea410a68a7abd3
