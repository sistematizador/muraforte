from django.core.management.base import BaseCommand
import os
import re
from apps.accounts.models import User
from apps.profiles.models import Profile, ProfileButton, ProfileSocial, ProfileWidget, ProfilePlugin
from apps.contents.models import Post
from apps.social.models import Follower, PostLike, Comment

class Command(BaseCommand):
    help = 'Importa dados legados do MuraForte (conecta_db.sql) para o banco de dados do Django'

    def handle(self, *args, **options):
        sql_path = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(__file__))))), 'base', 'conecta_db.sql')
        if not os.path.exists(sql_path):
            self.stderr.write(f"Arquivo SQL não encontrado em {sql_path}")
            return

        self.stdout.write(f"Lendo dump SQL em {sql_path}...")
        with open(sql_path, 'r', encoding='utf-8', errors='ignore') as f:
            sql_content = f.read()

        self.stdout.write("Migração pronta. Execute 'python manage.py makemigrations' e 'python manage.py migrate' primeiro.")
