"""Local demo data: a demo user and some tasks. Safe to re-run."""
from datetime import date, timedelta

from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand

from tasks.models import Task

TITLES = [
    "Draft release notes", "Review onboarding flow", "Fix login redirect", "Update dependency versions",
    "Write API documentation", "Plan Q1 roadmap", "Audit access permissions", "Set up staging server",
    "Prepare customer demo", "Clean up old reports", "Add export to CSV", "Interview backend candidate",
    "Refresh test data", "Review security checklist", "Migrate background jobs", "Improve search results",
    "Design settings page", "Archive closed projects", "Tune database indexes", "Publish status update",
]


class Command(BaseCommand):
    help = "Create the demo user (demo / demo-pass) and sample tasks."

    def handle(self, *args, **options):
        User = get_user_model()
        if not User.objects.filter(username="demo").exists():
            User.objects.create_user("demo", first_name="Demo", last_name="User", password="demo-pass")
        if not Task.objects.exists():
            statuses = [Task.Status.TODO, Task.Status.IN_PROGRESS, Task.Status.DONE]
            priorities = [Task.Priority.LOW, Task.Priority.MEDIUM, Task.Priority.HIGH]
            Task.objects.bulk_create(
                Task(
                    title=title,
                    status=statuses[i % 3],
                    priority=priorities[(i // 2) % 3],
                    due_date=date.today() + timedelta(days=i * 3) if i % 4 else None,
                )
                for i, title in enumerate(TITLES)
            )
        self.stdout.write(self.style.SUCCESS("Demo data ready. Sign in with demo / demo-pass."))
