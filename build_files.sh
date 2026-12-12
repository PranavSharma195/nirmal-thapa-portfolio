#!/bin/bash
# Runs on Vercel during the build: installs dependencies, collects static
# files, and (when a database is connected) updates the database tables and
# creates the first admin login.
set -e

pip install -r requirements.txt --break-system-packages
python3 manage.py collectstatic --noinput --clear

if [ -n "$DATABASE_URL" ]; then
  python3 manage.py migrate --noinput
  python3 manage.py ensure_admin
else
  echo "DATABASE_URL not set: skipping database setup."
fi
