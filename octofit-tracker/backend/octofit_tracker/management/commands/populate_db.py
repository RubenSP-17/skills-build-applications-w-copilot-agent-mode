from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from djongo import models
from pymongo import MongoClient

from octofit_tracker import settings

# Modelos Django para referencia (no se usan para inserción directa)
User = get_user_model()

# Datos de ejemplo
USERS = [
    {"name": "Superman", "email": "superman@dc.com", "team": "dc"},
    {"name": "Batman", "email": "batman@dc.com", "team": "dc"},
    {"name": "Wonder Woman", "email": "wonderwoman@dc.com", "team": "dc"},
    {"name": "Iron Man", "email": "ironman@marvel.com", "team": "marvel"},
    {"name": "Spider-Man", "email": "spiderman@marvel.com", "team": "marvel"},
    {"name": "Captain Marvel", "email": "captainmarvel@marvel.com", "team": "marvel"},
]

TEAMS = [
    {"name": "marvel", "members": ["Iron Man", "Spider-Man", "Captain Marvel"]},
    {"name": "dc", "members": ["Superman", "Batman", "Wonder Woman"]},
]

ACTIVITIES = [
    {"user": "Superman", "activity": "Volar", "duration": 60},
    {"user": "Batman", "activity": "Entrenamiento", "duration": 45},
    {"user": "Iron Man", "activity": "Vuelo en traje", "duration": 50},
]

LEADERBOARD = [
    {"user": "Superman", "score": 100},
    {"user": "Iron Man", "score": 90},
    {"user": "Batman", "score": 80},
]

WORKOUTS = [
    {"name": "Cardio Marvel", "team": "marvel", "duration": 30},
    {"name": "Fuerza DC", "team": "dc", "duration": 40},
]

class Command(BaseCommand):
    help = 'Populate the octofit_db database with test data'

    def handle(self, *args, **kwargs):
        client = MongoClient(settings.DATABASES['default']['CLIENT']['host'], settings.DATABASES['default']['CLIENT']['port'])
        db = client[settings.DATABASES['default']['NAME']]

        # Eliminar datos previos
        db.users.delete_many({})
        db.teams.delete_many({})
        db.activities.delete_many({})
        db.leaderboard.delete_many({})
        db.workouts.delete_many({})

        # Insertar datos
        db.users.insert_many(USERS)
        db.teams.insert_many(TEAMS)
        db.activities.insert_many(ACTIVITIES)
        db.leaderboard.insert_many(LEADERBOARD)
        db.workouts.insert_many(WORKOUTS)

        # Índice único en email
        db.users.create_index([("email", 1)], unique=True)

        self.stdout.write(self.style.SUCCESS('octofit_db poblada con datos de ejemplo.'))
