# Facebook Profile Clone (Django)

## Run locally
    python -m venv venv && source venv/bin/activate   # Windows: venv\Scripts\activate
    pip install -r requirements.txt
    python manage.py makemigrations profileapp
    python manage.py migrate
    python manage.py createsuperuser   # optional, for /admin
    python manage.py runserver

Open http://127.0.0.1:8000/

## PythonAnywhere
See the steps given in the chat reply (Web tab -> Static files mapping for /static/ and /media/).
