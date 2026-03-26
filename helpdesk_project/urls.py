from django.contrib import admin
from django.urls import path
from tickets.views import lista_ticket

urlpatterns = [
    path('admin/', admin.site.urls),  # <--- Ho tolto quel ".admin_site" di troppo
    path('lista/', lista_ticket, name='lista'),
]