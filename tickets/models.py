from django.db import models
from django.contrib.auth.models import User

class Ticket(models.Model):
    PRIORITA_CHOICES = [('B', 'Bassa'), ('M', 'Media'), ('A', 'Alta')]
    STATO_CHOICES = [('Aperto', 'Aperto'), ('Chiuso', 'Chiuso')]

    titolo = models.CharField(max_length=200)
    descrizione = models.TextField()
    priorita = models.CharField(max_length=1, choices=PRIORITA_CHOICES, default='M')
    stato = models.CharField(max_length=10, choices=STATO_CHOICES, default='Aperto')
    data_creazione = models.DateTimeField(auto_now_add=True)
    utente = models.ForeignKey(User, on_delete=models.CASCADE) # Relazione SQL

    def __str__(self):
        return self.titolo