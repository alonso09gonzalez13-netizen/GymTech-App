from django.db import models

class Atleta(models.Model):
    SEXO_CHOICES = [
        ('M', 'Masculino'),
        ('F', 'Femenino'),
    ]

    nombre = models.CharField(max_length=100)
    edad = models.IntegerField()
    sexo = models.CharField(max_length=1, choices=SEXO_CHOICES)
    estatura_m = models.DecimalField(max_digits=3, decimal_places=2, help_text="Ejemplo: 1.75")
    peso_kg = models.DecimalField(max_digits=5, decimal_places=2)
    enfoque = models.CharField(max_length=100, help_text="Ej: Hipertrofia, Fuerza, Pérdida de grasa")

    def calcular_imc(self):
        if self.estatura_m > 0:
            return round(self.peso_kg / (self.estatura_m ** 2), 2)
        return 0

    # NUEVO MOTOR DE CÁLCULO CALÓRICO
    def calcular_calorias(self):
        # Convertimos los valores para la fórmula
        peso = float(self.peso_kg)
        estatura_cm = float(self.estatura_m) * 100
        
        # Fórmula base (Tasa Metabólica Basal)
        if self.sexo == 'M':
            tmb = (10 * peso) + (6.25 * estatura_cm) - (5 * self.edad) + 5
        else:
            tmb = (10 * peso) + (6.25 * estatura_cm) - (5 * self.edad) - 161
            
        # Multiplicamos por 1.55 asumiendo entrenamiento de fuerza de 3 a 5 días (Mantenimiento)
        kcal_mantenimiento = tmb * 1.55
        
        return round(kcal_mantenimiento)

    def __str__(self):
        return f"{self.nombre} (IMC: {self.calcular_imc()})"

class RegistroRutina(models.Model):
    atleta = models.ForeignKey(Atleta, on_delete=models.CASCADE)
    ejercicio = models.CharField(max_length=100)
    peso_levantado_kg = models.DecimalField(max_digits=5, decimal_places=1)
    repeticiones = models.IntegerField()
    series = models.IntegerField(default=1) # <--- NUEVA COLUMNA CON VALOR INICIAL 1
    fecha_entrenamiento = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"{self.atleta.nombre} - {self.ejercicio} ({self.series}x{self.repeticiones})"