from django.shortcuts import render
from .models import Ticket

def lista_ticket(request):
    # Recuperiamo tutti i ticket salvati nel database
    tutti_i_ticket = Ticket.objects.all()
    # Li mandiamo alla pagina HTML che creeremo tra poco
    return render(request, 'tickets/lista.html', {'tickets': tutti_i_ticket})