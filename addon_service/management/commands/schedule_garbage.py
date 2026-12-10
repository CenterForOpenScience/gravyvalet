import time

from django.conf import settings
from django.core.management.base import BaseCommand

from addon_service.tasks.key_rotation import schedule_encryption_rotation__celery


class Command(BaseCommand):
    def handle(self, *args, **kwargs):
        if not settings.DEBUG:
            raise RuntimeError("scheduling garbage is only for debugging")
        while True:
            self.stdout.write("scheduling...")
            schedule_encryption_rotation__celery.apply_async()
            time.sleep(10)
