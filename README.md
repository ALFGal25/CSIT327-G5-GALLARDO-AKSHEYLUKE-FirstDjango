# Cart & Case

Cart & Case helps retro game collectors keep track of their physical game collections and answer "Do I already own this?" while shopping.

- **Deployment link:** PASTE-YOUR-RENDER-LINK-HERE
- **GitHub repository:** https://github.com/ALFGal25/CSIT327-G5-GALLARDO-AKSHEYLUKE-FirstDjango

The site runs on a free plan, so the first visit after a while can be slow.

## Features

- Sign up, log in, log out, edit profile and change password
- Add, view, edit and delete owned games
- Search the collection by title or platform
- Want list, with "I bought it" to move a game into the collection
- Dashboard with game counts and estimated collection value
- Admin page listing all users
- Custom error pages

## Test accounts

| Role | Username | Password |
|---|---|---|
| Admin | `superadmin` | `admin123` |
| Collector | `testuser` | `Testing2005` |

These are test passwords only.

## Run locally

Requires Python 3.12.

```
py -3.12 -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env
python manage.py migrate
python manage.py seed_demo
python manage.py runserver
```

Run the tests with `python manage.py test`.

## Deployment steps

Hosting is on Render, with a PostgreSQL database on Supabase.

1. Added production settings, `build.sh` and the `seed_demo` command on the `deploy/production-settings` branch.
2. Merged it into `develop`, then `develop` into `main`, using Pull Requests.
3. Created a Supabase project and copied its Session pooler connection string.
4. Created a Render Web Service from the `main` branch.
   - Build command: `bash build.sh`
   - Start command: `gunicorn campusconnect.wsgi:application`
5. Set these environment variables on Render: `SECRET_KEY`, `DEBUG=False`, `DATABASE_URL`, `USE_HTTPS=True`, `PYTHON_VERSION=3.12.3`.
6. `build.sh` installs the packages, collects static files, applies migrations and adds the test data.
