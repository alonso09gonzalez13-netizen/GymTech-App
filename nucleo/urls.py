from django.contrib import admin
from django.urls import path
from entrenamientos import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.lista_atletas, name='inicio'),
    # LA NUEVA RUTA: Recibe un número (el ID del atleta)
    path('atleta/<int:atleta_id>/', views.perfil_atleta, name='perfil_atleta'),
]