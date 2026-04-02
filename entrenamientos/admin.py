from django.contrib import admin
from .models import Atleta, RegistroRutina

@admin.register(Atleta)
class AtletaAdmin(admin.ModelAdmin):
    # Agregamos 'mostrar_calorias' a la lista
    list_display = ('nombre', 'edad', 'peso_kg', 'estatura_m', 'mostrar_imc', 'mostrar_calorias', 'enfoque')

    def mostrar_imc(self, obj):
        return obj.calcular_imc()
    mostrar_imc.short_description = 'IMC'
    
    # NUEVA COLUMNA VISUAL
    def mostrar_calorias(self, obj):
        return f"{obj.calcular_calorias()} kcal"
    mostrar_calorias.short_description = 'Gasto Diario'

admin.site.register(RegistroRutina)