from django.contrib import admin
from .models import Recetas_postre, Recetas_desayuno, Recetas_almuerzo, Recetas_cena, Ingredientes_postre, Ingredientes_desayuno, Ingredientes_almuerzo, Ingredientes_cena, Preparacion_postre, Preparacion_desayuno, Preparacion_almuerzo, Preparacion_cena, Publicidad
from django.contrib.auth.models import Permission
from django.contrib.contenttypes.models import ContentType


# Register your models here.


admin.site.register(Permission)
admin.site.register(ContentType)


# RECETAS


class RecetasPosAdmin(admin.ModelAdmin):
    list_display = ["Nombre", "Imagen", "id_achiga"]

class RecetasDesAdmin(admin.ModelAdmin):
    list_display = ["Nombre", "Imagen", "id_achiga"]

class RecetasAlmAdmin(admin.ModelAdmin):
    list_display = ["Nombre", "Imagen", "id_achiga"]

class RecetasCenAdmin(admin.ModelAdmin):
    list_display = ["Nombre", "Imagen", "id_achiga"]


# INGREDIENTES


class IngredientesPosAdmin(admin.ModelAdmin):
    list_display = ["Ingredientes", "Cantidad_unidad", "id_postre"]


class IngredientesDesAdmin(admin.ModelAdmin):
    list_display = ["Ingredientes", "Cantidad_unidad", "id_desayuno"]

class IngredientesAlmAdmin(admin.ModelAdmin):
    list_display = ["Ingredientes", "Cantidad_unidad", "id_almuerzo"]

class IngredientesCenAdmin(admin.ModelAdmin):
    list_display = ["Ingredientes", "Cantidad_unidad", "id_cena"]


# PREPARACIONES


class PreparacionPosAdmin(admin.ModelAdmin):
    list_display = ["Preparacion", "id_postre"]

class PreparacionDesAdmin(admin.ModelAdmin):
    list_display = ["Preparacion", "id_desayuno"]

class PreparacionAlmAdmin(admin.ModelAdmin):
    list_display = ["Preparacion", "id_almuerzo"]

class PreparacionCenAdmin(admin.ModelAdmin):
    list_display = ["Preparacion", "id_cena"]


# PUBLICIDAD


class PublicidadAdmin(admin.ModelAdmin):
    list_display = ["Nombre", "Imagen"]


admin.site.register(Recetas_postre, RecetasPosAdmin)
admin.site.register(Recetas_desayuno, RecetasDesAdmin)
admin.site.register(Recetas_almuerzo, RecetasAlmAdmin)
admin.site.register(Recetas_cena, RecetasCenAdmin)

admin.site.register(Ingredientes_postre, IngredientesPosAdmin)
admin.site.register(Ingredientes_desayuno, IngredientesDesAdmin)
admin.site.register(Ingredientes_almuerzo, IngredientesAlmAdmin)
admin.site.register(Ingredientes_cena, IngredientesCenAdmin)

admin.site.register(Preparacion_postre, PreparacionPosAdmin)
admin.site.register(Preparacion_desayuno, PreparacionDesAdmin)
admin.site.register(Preparacion_almuerzo, PreparacionAlmAdmin)
admin.site.register(Preparacion_cena, PreparacionCenAdmin)

admin.site.register(Publicidad, PublicidadAdmin)