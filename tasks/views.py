from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.db.models import Q
from django.shortcuts import redirect, render
from django.urls import reverse

from .forms import TaskForm
from .models import Task


def _search_context():
    """Point the top bar's search box at the task list, from every page."""
    return {"search_url": reverse("task_list"), "search_placeholder": "Search tasks"}


@login_required
def home(request):
    tasks = Task.objects.all()
    total = tasks.count()
    done = tasks.filter(status=Task.Status.DONE).count()
    return render(request, "tasks/home.html", {
        **_search_context(),
        "total": total,
        "done": done,
        "in_progress": tasks.filter(status=Task.Status.IN_PROGRESS).count(),
        "high_priority": tasks.filter(priority=Task.Priority.HIGH).exclude(status=Task.Status.DONE).count(),
        "percent_done": round(done / total * 100) if total else 0,
        "recent": tasks[:5],
        "breadcrumbs": [{"label": "Dashboard"}],
    })


@login_required
def task_list(request):
    query = request.GET.get("q", "").strip()
    tasks = Task.objects.all()
    if query:
        tasks = tasks.filter(Q(title__icontains=query) | Q(description__icontains=query))
    page_obj = Paginator(tasks, 8).get_page(request.GET.get("page"))
    return render(request, "tasks/task_list.html", {
        **_search_context(),
        "page_obj": page_obj,
        "query": query,
        "breadcrumbs": [{"label": "Dashboard", "url": reverse("home")}, {"label": "All tasks"}],
    })


@login_required
def task_new(request):
    form = TaskForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        task = form.save()
        messages.success(request, f"Task “{task.title}” created.")
        return redirect("task_list")
    return render(request, "tasks/task_form.html", {
        **_search_context(),
        "form": form,
        "breadcrumbs": [
            {"label": "Dashboard", "url": reverse("home")},
            {"label": "All tasks", "url": reverse("task_list")},
            {"label": "New task"},
        ],
    })


@login_required
def components(request):
    """Interactive Purpl components, to exercise purpl.js through purpl-layout's base template."""
    return render(request, "tasks/components.html", {
        **_search_context(),
        "breadcrumbs": [{"label": "Dashboard", "url": reverse("home")}, {"label": "Components"}],
    })
