# CharityConnect

A web platform connecting donors with beneficiaries through charity projects, built with Flask and PostgreSQL. Organization workers moderate the flow — approving offers, managing projects, and verifying new accounts. Guests can browse active offers and send inquiries without registering.

---

## Team

| Name | Role |
|---|---|
| Adam Bronikowski | Backend (all server-side logic, routes, auth) |
| Kamil Dudek | Frontend (templates, UI/UX) |
| Bartosz Kostrzewski | Database design |
| Bartłomiej Małek | Database design |
| Karol Sawicki | Database design |
| Wojciech Korga | Database design |

---

## How it works

The platform has four user roles, each with a different dashboard view:

- **Donor** — creates offers (goods, services, money), assigns them to projects, reviews incoming applications and accepts one beneficiary per offer
- **Beneficiary** — browses approved offers within active projects, submits applications with a written justification, tracks application status
- **Organization Worker** — moderates pending offers (approve/reject), manages charity projects (create, edit, finish), verifies new user accounts
- **Administrator** — creates worker accounts, has full access to offer management

Unauthenticated visitors can browse active offers, read donor ratings, and send inquiries to the organization.

---

## Tech stack

| Layer | Technology |
|---|---|
| Framework | Flask |
| ORM | SQLAlchemy (Flask-SQLAlchemy) |
| Auth | Flask-Login |
| Database | PostgreSQL (hosted on Render) |
| Frontend | Jinja2 templates + Tailwind CSS (CDN) |
| Password hashing | Werkzeug |

---

## Project structure

```
project/
├── __init__.py       # App factory — registers blueprints, DB, login manager
├── models.py         # SQLAlchemy models (User, Offer, Application, Project, Rating, Inquiry...)
├── auth.py           # Auth blueprint — /auth/login, /auth/register, /auth/logout
├── main.py           # Main blueprint — all application routes
└── templates/
    ├── index.html            # Base template (flash messages, Tailwind)
    ├── auth/auth.html        # Login / register page (sliding form)
    ├── dashboard.html        # Role-based dashboard wrapper
    ├── guest_dashboard.html  # Public view — offers, ratings, inquiry form
    └── dashboards/
        ├── dar.html          # Donor dashboard
        ├── ben.html          # Beneficiary dashboard
        ├── work.html         # Worker dashboard
        └── admin.html        # Admin panel
run.py                # Entry point — creates DB tables, seeds default accounts
```

---

## Data model

```
User (base)
├── Administrator
├── OrganizationWorker
├── Donor
└── Beneficient

Project  ──< Offer ──< Application ──< Rating
                  └──< Attachment

Inquiry
```

Key rules enforced at the backend:
- A donor cannot add an offer to a finished project
- Accepting one application automatically rejects all others for that offer and closes it
- Finishing a project closes all its offers
- Only the offer owner (or an admin) can edit or delete their offer
- Duplicate applications are blocked per user per offer

---

## Routes

### Auth (`/auth`)

| Route | Method | Description |
|---|---|---|
| `/auth/login` | POST | Log in with email + password |
| `/auth/register` | POST | Register as donor or beneficiary |
| `/auth/logout` | GET | Log out |

### Main

| Route | Method | Role | Description |
|---|---|---|---|
| `/` | GET | Any | Landing / login page |
| `/dashboard` | GET | Logged in | Role-based dashboard |
| `/guest` | GET | Anyone | Public offer browser |
| `/send-inquiry` | POST | Anyone | Send a message to the org |
| `/create-offer` | POST | Donor, Admin | Submit a new offer |
| `/offer/<id>/edit` | POST | Owner, Admin | Edit an offer |
| `/offer/<id>/delete` | POST | Owner, Admin | Delete an offer + its applications |
| `/offer/<id>/apply` | POST | Beneficiary | Apply for an offer |
| `/offer/<id>/manage` | GET | Donor (owner) | View applications for own offer |
| `/application/<id>/accept` | POST | Donor (owner) | Accept an application |
| `/worker/pending_users` | GET | Worker | List accounts awaiting approval |
| `/worker/user/<id>/approve` | POST | Worker | Approve a user account |
| `/worker/offer/<id>/approve` | POST | Worker | Approve a pending offer |
| `/worker/offer/<id>/reject` | POST | Worker | Reject and delete a pending offer |
| `/worker/create-project` | POST | Worker | Create a charity project |
| `/worker/project/<id>/edit` | POST | Worker | Edit a project |
| `/worker/project/<id>/finish` | POST | Worker | Mark a project as finished |
| `/admin/create-worker` | POST | Admin | Create a new worker account |
| `/rate/<app_id>` | POST | Worker, Beneficiary | Submit a rating |
| `/profile` | GET | Logged in | View own offers / applications |

---

## Setup

### Prerequisites

- Python 3.10+
- PostgreSQL database (the project uses a hosted Render instance by default)

### Install dependencies

```bash
pip install flask flask-sqlalchemy flask-login werkzeug psycopg2-binary
```

### Configuration

The database URI and secret key are set directly in `project/__init__.py`. Before running in production, move these to environment variables:

```python
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY')
app.config['SQLALCHEMY_DATABASE_URI'] = os.environ.get('DATABASE_URL')
```

> **Note:** The current `SECRET_KEY` value (`'123'`) and the database credentials in `__init__.py` are placeholders — replace them before any public deployment.

### Run

```bash
python run.py
```

On first run, `run.py` creates all tables and seeds two admin accounts and one worker account for testing:

| Email | Password | Role |
|---|---|---|
| `admin1@charity.pl` | `admin123` | Administrator |
| `kd@admin.pl` | `123` | Administrator |
| `kd@work.pl` | `123` | Worker |

The app will be available at `http://127.0.0.1:5000`.

---

## Authors

Adam Bronikowski, Kamil Dudek, Bartosz Kostrzewski, Bartłomiej Małek, Karol Sawicki, Wojciech Korga
