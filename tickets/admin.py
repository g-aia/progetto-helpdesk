from django.contrib import admin
from .models import Ticket # Importa il modello che hai creato

# Questo comando dice a Django di mostrare i Ticket nell'admin
admin.site.register(Ticket)