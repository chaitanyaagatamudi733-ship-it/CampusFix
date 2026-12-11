
#!/usr/bin/env bash
set -o errexit

pip install -r requirements.txt

python campusfix/manage.py collectstatic --noinput

python campusfix/manage.py migrate

python create_admin.py
