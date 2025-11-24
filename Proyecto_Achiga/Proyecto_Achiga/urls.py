"""
URL configuration for Proyecto_Achiga project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

from AplicacionAchiga import views
from rest_framework import routers

from AplicacionAchiga.views import UserViewSet

router = routers.DefaultRouter()
router.register('usuarios', UserViewSet)

urlpatterns = [

    path('admin/', admin.site.urls),
    path('Principal/', views.Principal, name = "Principal"),
    path('receta/postre/<int:id>/', views.RecetaPos, name="RecetaPos"),
    path('receta/desayuno/<int:id>/', views.RecetaDes, name="RecetaDes"),
    path('receta/almuerzo/<int:id>/', views.RecetaAlm, name="RecetaAlm"),
    path('receta/cena/<int:id>/', views.RecetaCen, name="RecetaCen"),
    path('Formulario/', views.Formulario, name = "Formulario"),
    path('accounts/', include('django.contrib.auth.urls')),
    path('Registro/', views.Registro, name = "Registro"),



    path('Agregar/postre/', views.agregar_postre, name="AgregarPostre"),
    path('Agregar/desayuno/', views.agregar_desayuno, name="AgregarDesayuno"),
    path('Agregar/almuerzo/', views.agregar_almuerzo, name="AgregarAlmuerzo"),
    path('Agregar/cena/', views.agregar_cena, name="AgregarCena"),

    path('Listar/', views.Listar, name="Listar"),
    path('Modificar/postre/<int:id>/', views.modificar_receta1 , name="ModificarPostre"),
    path('Modificar/desayuno/<int:id>/', views.modificar_receta2 , name="ModificarDesayuno"),
    path('Modificar/almuerzo/<int:id>/', views.modificar_receta3 , name="ModificarAlmuerzo"),
    path('Modificar/cena/<int:id>/', views.modificar_receta4 , name="ModificarCena"),

    path("Eliminar/postre/<int:id>/", views.eliminar_receta1, name="EliminarPostre"),
    path("Eliminar/desayuno/<int:id>/", views.eliminar_receta2, name="EliminarDesayuno"),
    path("Eliminar/almuerzo/<int:id>/", views.eliminar_receta3, name="EliminarAlmuerzo"),
    path("Eliminar/cena/<int:id>/", views.eliminar_receta4, name="EliminarCena"),



    path('ListarUsuarios/', views.ListarUsuarios, name="ListarUsuarios"),
    path('ModificarUsuario/<int:id>/', views.modificar_usuario, name='ModificarUsuarios'),
    path('EliminarUsuario/<int:id>/', views.eliminar_usuario, name='EliminarUsuario'),



    path('ListarIngred/', views.ListarIngredientes, name="ListarIngred"),
    path('Ingredientes/postre/', views.ingredientes_postre, name="IngredientesPostre"),
    path('Ingredientes/desayuno/', views.ingredientes_desayuno, name="IngredientesDesayuno"),
    path('Ingredientes/almuerzo/', views.ingredientes_almuerzo, name="IngredientesAlmuerzo"),
    path('Ingredientes/cena/', views.ingredientes_cena, name="IngredientesCena"),

    path('ModificarIngred/postre/<int:id>/', views.modificar_ingredientes_receta1 , name="ModificarIngredientePostre"),
    path('ModificarIngred/desayuno/<int:id>/', views.modificar_ingredientes_receta2 , name="ModificaIngredienterDesayuno"),
    path('ModificarIngred/almuerzo/<int:id>/', views.modificar_ingredientes_receta3 , name="ModificarIngredienteAlmuerzo"),
    path('ModificarIngred/cena/<int:id>/', views.modificar_ingredientes_receta4 , name="ModificarIngredienteCena"),

    path("EliminarIngred/postre/<int:id>/", views.eliminar_ingrediente_receta1, name="EliminarIngredPostre"),
    path("EliminarIngred/desayuno/<int:id>/", views.eliminar_ingrediente_receta2, name="EliminarIngredDesayuno"),
    path("EliminarIngred/almuerzo/<int:id>/", views.eliminar_ingrediente_receta3, name="EliminarIngredAlmuerzo"),
    path("EliminarIngred/cena/<int:id>/", views.eliminar_ingrediente_receta4, name="EliminarIngredCena"),




    path('ListarPrepa/', views.ListarPreparacion, name="ListarPrepa"),
    path('Preparacion/postre/', views.preparacion_postre, name="PrepaPostre"),
    path('Preparacion/desayuno/', views.preparacion_desayuno, name="PrepaDesayuno"),
    path('Preparacion/almuerzo/', views.preparacion_almuerzo, name="PrepaAlmuerzo"),
    path('Preparacion/cena/', views.preparacion_cena, name="PrepaCena"),

    path('ModificarPrepa/postre/<int:id>/', views.modificar_preparacion_receta1 , name="ModificarPreparacionPostre"),
    path('ModificarPrepa/desayuno/<int:id>/', views.modificar_preparacion_receta2 , name="ModificaPreparacionrDesayuno"),
    path('ModificarPrepa/almuerzo/<int:id>/', views.modificar_preparacion_receta3 , name="ModificarPreparacionAlmuerzo"),
    path('ModificarPrepa/cena/<int:id>/', views.modificar_preparacion_receta4 , name="ModificarPreparacionCena"),

    path("EliminarPrepa/postre/<int:id>/", views.eliminar_preparacion_receta1, name="EliminarPrepaPostre"),
    path("EliminarPrepa/desayuno/<int:id>/", views.eliminar_preparacion_receta2, name="EliminarPrepaDesayuno"),
    path("EliminarPrepa/almuerzo/<int:id>/", views.eliminar_preparacion_receta3, name="EliminarPrepaAlmuerzo"),
    path("EliminarPrepa/cena/<int:id>/", views.eliminar_preparacion_receta4, name="EliminarPrepaCena"),



    path('Publicidad', views.ListarPublicidad, name='Publicidad'),
    path('AgregarPubli/publicidad/', views.publicidad, name='AgregarPubli'),
    path('ModificarPublicidad/<int:id>/', views.modificar_publicidad_receta, name='ModificarPubli'),
    path('EliminarPublicidad/<int:id>/', views.eliminar_publicidad_receta, name='EliminarPubli'),

    path('api/', include(router.urls)),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root = settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)