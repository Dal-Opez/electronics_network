from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model

User = get_user_model()

class Command(BaseCommand):
    help = 'Create a test user for API testing'

    def handle(self, *args, **options):
        user, created = User.objects.get_or_create(
            username='testuser',
            defaults={
                'email': 'test@example.com',
                'is_active': True
            }
        )
        if created:
            user.set_password('testpass123')
            user.save()
            self.stdout.write(self.style.SUCCESS('Test user created successfully'))
        else:
            user.set_password('testpass123')
            user.save()
            self.stdout.write(self.style.SUCCESS('Test user password updated'))