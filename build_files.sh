#!/bin/bash
# Runs on Vercel during the build: installs dependencies and collects
# static files into staticfiles/ so they are served directly.
set -e

pip install -r requirements.txt --break-system-packages
python3 manage.py collectstatic --noinput --clear
