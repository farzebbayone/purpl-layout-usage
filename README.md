# Task Tracker: purpl-layout usage example

A small Django task tracker built to show how to use the
[purpl-layout](https://github.com/BayOne-Solutions/purpl-layout) app shell with
[Purpl](https://github.com/BayOne-Solutions/purpl) components: sidebar navigation,
top bar search, breadcrumbs, stat tiles, tags, tables and forms.

## Features

- **Dashboard**: total, in-progress, done and high-priority-open counts, a completion
  percentage and the five most recent tasks.
- **Task list**: search by title or description, 8 tasks per page.
- **New task form**: title, description, status, priority and due date.
- **Components page**: a reference page of the Purpl components used in this app.
- **Sign-in**: every page needs a login (Django's built-in auth).

## Tech stack

- Python 3.11
- Django 5.2
- `purpl_django` v0.20.0 and `purpl_layout` v0.1.0
- SQLite

## Getting started

```bash
git clone https://github.com/farzebbayone/purpl-layout-usage.git
cd purpl-layout-usage

python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS / Linux
source .venv/bin/activate

pip install "django>=5.2,<5.3"
pip install "git+https://github.com/BayOne-Solutions/purpl.git@v0.20.0#subdirectory=django"
pip install "git+https://github.com/BayOne-Solutions/purpl-layout.git@v0.1.0"

python manage.py migrate
python manage.py seed_demo
python manage.py runserver
```

Open http://127.0.0.1:8000/ and sign in with **demo / demo-pass**.

`seed_demo` creates the demo user and 20 sample tasks. You can run it more than once:
it skips anything that already exists.

## Pages

| URL | Page |
|---|---|
| `/` | Dashboard |
| `/tasks/` | Task list (`?q=` to search) |
| `/tasks/new/` | New task |
| `/components/` | Components reference |
| `/purpl-layout/` | purpl-layout's own reference pages, for comparison |
| `/login/`, `/logout/` | Sign in / sign out |
| `/admin/` | Django admin |

## Project structure

```
config/                  Django settings and root URLs
tasks/
  models.py              Task model (status, priority, due date)
  nav.py                 Sidebar navigation used by purpl-layout
  views.py               Dashboard, task list, new task, components
  forms.py               TaskForm
  templates/tasks/       Pages built on purpl_layout/shell.html
  management/commands/   seed_demo command
```

## Configuration

`SECRET_KEY` is read from the `DJANGO_SECRET_KEY` environment variable. If that isn't set,
it falls back to a dev-only placeholder. Set a real key and turn off `DEBUG` before you
deploy this anywhere.
