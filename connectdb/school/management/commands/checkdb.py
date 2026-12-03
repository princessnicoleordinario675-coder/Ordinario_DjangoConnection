from django.core.management.base import BaseCommand, CommandError
from django.db import connection
from django.db.utils import OperationalError
from school.models import Student


class Command(BaseCommand):
    requires_system_checks = []
    help = 'Check database connection and display information'

    def handle(self, *args, **options):
        try:
            with connection.cursor() as cursor:
                cursor.execute("SELECT VERSION();")
                version = cursor.fetchone()[0]

            self.stdout.write("Database connection successful!")
            self.stdout.write(f"Database Engine: {connection.settings_dict['ENGINE']}")
            self.stdout.write(f"Database Name: {connection.settings_dict['NAME']}")
            self.stdout.write(f"Database Version: {version}")
            self.stdout.write(f"Number of Students: {Student.objects.count()}")

        except OperationalError as e:
            raise CommandError(f"Database connection failed: {e}")