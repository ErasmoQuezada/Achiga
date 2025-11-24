from django.db import models
from django.contrib.auth.models import User

# Create your models here.


#### RECETAS ####


class Recetas_postre(models.Model):
    Nombre = models.CharField(max_length=40)
    Imagen = models.ImageField(upload_to="recetas", null=True)
    id_achiga =  models.ForeignKey(User, on_delete=models.CASCADE)

    def __str__(self):
        return self.Nombre

class Recetas_desayuno(models.Model):
    Nombre = models.CharField(max_length=40)
    Imagen = models.ImageField(upload_to="recetas", null=True)
    id_achiga =  models.ForeignKey(User, on_delete=models.CASCADE)

    def __str__(self):
        return self.Nombre

class Recetas_almuerzo(models.Model):
    Nombre = models.CharField(max_length=40)
    Imagen = models.ImageField(upload_to="recetas", null=True)
    id_achiga =  models.ForeignKey(User, on_delete=models.CASCADE)

    def __str__(self):
        return self.Nombre

class Recetas_cena(models.Model):
    Nombre = models.CharField(max_length=40)
    Imagen = models.ImageField(upload_to="recetas", null=True)
    id_achiga =  models.ForeignKey(User, on_delete=models.CASCADE)

    def __str__(self):
        return self.Nombre
    


#### INGREDIENTES ####


class Ingredientes_postre(models.Model):
    Ingredientes = models.TextField()
    Cantidad_unidad = models.IntegerField()
    id_postre = models.ForeignKey(Recetas_postre, on_delete=models.CASCADE)

    def __str__(self):
        return self.Ingredientes
    
class Ingredientes_desayuno(models.Model):
    Ingredientes = models.TextField()
    Cantidad_unidad = models.IntegerField()
    id_desayuno = models.ForeignKey(Recetas_desayuno, on_delete=models.CASCADE)

    def __str__(self):
        return self.Ingredientes
    
class Ingredientes_almuerzo(models.Model):
    Ingredientes = models.TextField()
    Cantidad_unidad = models.IntegerField()
    id_almuerzo = models.ForeignKey(Recetas_almuerzo, on_delete=models.CASCADE)

    def __str__(self):
        return self.Ingredientes
    
class Ingredientes_cena(models.Model):
    Ingredientes = models.TextField()
    Cantidad_unidad = models.IntegerField()
    id_cena = models.ForeignKey(Recetas_cena, on_delete=models.CASCADE)

    def __str__(self):
        return self.Ingredientes
    


#### PREPARACION ####


class Preparacion_postre(models.Model):
    Preparacion = models.TextField()
    id_postre = models.ForeignKey(Recetas_postre, on_delete=models.CASCADE)

    def __str__(self):
        return self.Preparacion
    
class Preparacion_desayuno(models.Model):
    Preparacion = models.TextField()
    id_desayuno = models.ForeignKey(Recetas_desayuno, on_delete=models.CASCADE)

    def __str__(self):
        return self.Preparacion
    
class Preparacion_almuerzo(models.Model):
    Preparacion = models.TextField()
    id_almuerzo = models.ForeignKey(Recetas_almuerzo, on_delete=models.CASCADE)

    def __str__(self):
        return self.Preparacion
    

class Preparacion_cena(models.Model):
    Preparacion = models.TextField()
    id_cena = models.ForeignKey(Recetas_cena, on_delete=models.CASCADE)

    def __str__(self):
        return self.Preparacion
    

#### PUBLICIDAD ####


class Publicidad(models.Model):
    Nombre = models.CharField(max_length=25)
    Imagen = models.ImageField(upload_to="publicidad", null=True)

        