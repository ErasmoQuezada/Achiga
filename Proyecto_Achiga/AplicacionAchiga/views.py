from django.shortcuts import render, get_object_or_404, redirect
from .models import Recetas_postre, Recetas_desayuno, Recetas_almuerzo, Recetas_cena, Ingredientes_postre, Ingredientes_desayuno, Ingredientes_almuerzo, Ingredientes_cena, Preparacion_postre, Preparacion_desayuno, Preparacion_almuerzo, Preparacion_cena, Publicidad
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserChangeForm

from .forms import CustomUserCreationForm, RecetasPostreForm, RecetasDesayunoForm, RecetasAlmuerzoForm, RecetasCenaForm #Traemos los formularios desde el .forms

from .forms import (
    PreparacionPostreForm, PreparacionDesayunoForm, 
    PreparacionAlmuerzoForm, PreparacionCenaForm,
    IngredientesPostreForm, IngredientesDesayunoForm,
    IngredientesAlmuerzoForm, IngredientesCenaForm,
    PublicidadForm
)


from django.contrib.auth import authenticate, login #Estas 2 funciones me permiten autenticar al usuario de forma manual
from django.contrib import messages # Mensajes de django

from django.contrib.auth.decorators import permission_required, login_required

from rest_framework import viewsets
from .serializers import UserSerializer

# Definir un conjunto de vistas para el modelo User
class UserViewSet(viewsets.ModelViewSet):
    queryset = User.objects.all()
    serializer_class = UserSerializer


# Vista principal
def Principal(request):

    postre = Recetas_postre.objects.all()
    desayuno = Recetas_desayuno.objects.all()
    almuerzo = Recetas_almuerzo.objects.all()
    cena = Recetas_cena.objects.all()

    data = {
        'postre': postre,
        'desayuno': desayuno,
        'almuerzo': almuerzo,
        'cena': cena
    }

    return render(request, "Achiga/index.html", data)

# Vista de detalle de receta para postre
def RecetaPos(request, id):
    # Obtener la receta específica de postre
    receta = get_object_or_404(Recetas_postre, id=id)

    # Obtener ingredientes, preparación y publicidades relacionadas
    ingredientes = Ingredientes_postre.objects.filter(id_postre=receta)
    postre = Recetas_postre.objects.all()
    preparacion = Preparacion_postre.objects.filter(id_postre=receta)
    publicidades = Publicidad.objects.all()

    # Crear un diccionario de datos para pasar al template
    data = {
        'receta': receta,
        'ingredientes': ingredientes,
        'preparacion': preparacion,
        'postre': postre,
        'imagen_receta': receta.Imagen.url,
        'publicidades': publicidades,
    }

    # Renderizar la página de detalle de receta
    return render(request, "Achiga/receta.html", data)

# Repetir el patrón para las vistas de RecetaDes, RecetaAlm y RecetaCen

def RecetaDes(request, id):
    receta = get_object_or_404(Recetas_desayuno, id=id)
    ingredientes = Ingredientes_desayuno.objects.filter(id_desayuno = receta)
    desayuno = Recetas_desayuno.objects.all()
    preparacion = Preparacion_desayuno.objects.filter(id_desayuno = receta)
    publicidades = Publicidad.objects.all()

    data = {
        'receta': receta,
        'ingredientes': ingredientes,
        'preparacion' : preparacion,
        'desayuno': desayuno,
        'imagen_receta': receta.Imagen.url,
        'publicidades': publicidades,
    }

    return render(request, "Achiga/receta.html", data);


def RecetaAlm(request, id):
    receta = get_object_or_404(Recetas_almuerzo, id=id)
    ingredientes = Ingredientes_almuerzo.objects.filter(id_almuerzo = receta)
    almuerzo = Recetas_almuerzo.objects.all()
    preparacion = Preparacion_almuerzo.objects.filter(id_almuerzo = receta)
    publicidades = Publicidad.objects.all()

    data = {
        'receta': receta,
        'ingredientes': ingredientes,
        'preparacion' : preparacion,
        'almuerzo': almuerzo,
        'imagen_receta': receta.Imagen.url,
        'publicidades': publicidades,
    }

    return render(request, "Achiga/receta.html", data);

def RecetaCen(request, id):
    receta = get_object_or_404(Recetas_cena, id=id)
    ingredientes = Ingredientes_cena.objects.filter(id_cena = receta)
    cena = Recetas_cena.objects.all()
    preparacion = Preparacion_cena.objects.filter(id_cena = receta)
    publicidades = Publicidad.objects.all()

    data = {
        'receta': receta,
        'ingredientes': ingredientes,
        'preparacion' : preparacion,
        'cena': cena,
        'imagen_receta': receta.Imagen.url,
        'publicidades': publicidades,
    }

    return render(request, "Achiga/receta.html", data);

# Vista de registro de usuario
@permission_required('auth.add_user')
def Registro(request):

    # Crear un formulario de registro de usuario
    data = {
        'form' : CustomUserCreationForm()
    }

    # Procesar el formulario cuando se envía
    if request.method == 'POST':
        formulario = CustomUserCreationForm(data=request.POST)
        if formulario.is_valid():
            formulario.save()
            # autenticamos las credenciales del usuario
            user = authenticate(username=formulario.cleaned_data["username"], password=formulario.cleaned_data["password1"])
            #login(request, user) linea necesaria si quiero crear un usuario y que se me logue con ese usuario.
            messages.success(request, "Registro exitoso")
            # redirigir al mismo register
            return redirect(to='Registro')
        
        data["form"] = formulario

    # Renderizar la página de registro
    return render(request, 'registration/registro.html', data)


# Vista para mostrar un formulario de usuarios
def Formulario(request):
    return render(request, "Achiga/formulario_usuarios.html");






# Repetir el patrón para las vistas de Listar, agregar, modificar y eliminar recetas
# Repetir el patrón para las vistas de ListarUsuarios, modificar_usuario y eliminar_usuario
# Repetir el patrón para las vistas de ListarIngredientes, ingredientes_receta, agregar_ingrediente, modificar_ingrediente y eliminar_ingrediente
# Repetir el patrón para las vistas de ListarPreparacion, preparacion_receta, agregar_preparacion, modificar_preparacion y eliminar_preparacion
# Repetir el patrón para las vistas de ListarPublicidad, publicidad_receta, agregar_publicidad, modificar_publicidad y eliminar_publicidad





""" recetas """








@permission_required('AplicacionAchiga.view_recetas_postre')
def Listar(request):
    receta1 = Recetas_postre.objects.all()
    receta2 = Recetas_desayuno.objects.all()
    receta3 = Recetas_almuerzo.objects.all()
    receta4 = Recetas_cena.objects.all()

    data = {
        'receta1' : receta1,
        'receta2' : receta2,
        'receta3' : receta3,
        'receta4' : receta4,
    }

    return render(request, 'Achiga/recetasCrud/listar.html', data)

def agregar_receta(request, form_class):
    data = {'form': form_class()}

    if request.method == 'POST':
        formulario = form_class(request.POST, files=request.FILES)
        if formulario.is_valid():
            formulario.save()
            messages.success(request, 'Receta agregada')
            return redirect(to=request.path)
        else:
            data['form'] = formulario

    return render(request, 'Achiga/recetasCrud/agregar.html', data)

@permission_required('AplicacionAchiga.add_recetas_postre')
def agregar_postre(request):
    return agregar_receta(request, RecetasPostreForm)
@permission_required('AplicacionAchiga.add_recetas_desayuno')
def agregar_desayuno(request):
    return agregar_receta(request, RecetasDesayunoForm)
@permission_required('AplicacionAchiga.add_recetas_almuerzo')
def agregar_almuerzo(request):
    return agregar_receta(request, RecetasAlmuerzoForm)
@permission_required('AplicacionAchiga.add_recetas_cena')
def agregar_cena(request):
    return agregar_receta(request, RecetasCenaForm)


@permission_required('AplicacionAchiga.change_recetas_postre')
def modificar_receta1(request, id):

    receta = get_object_or_404(Recetas_postre, id=id)

    data = {
        'form' : RecetasPostreForm(instance=receta)
    }

    if request.method == 'POST':
        formulario = RecetasPostreForm(request.POST, instance=receta, files=request.FILES)
        if formulario.is_valid():
            formulario.save()
            messages.success(request, 'Receta modificada')
            return redirect(to=request.path)
        else:
            data['form'] = formulario

    return render(request, 'Achiga/recetasCrud/modificar.html', data)

@permission_required('AplicacionAchiga.change_recetas_desayuno')
def modificar_receta2(request, id):

    receta = get_object_or_404(Recetas_desayuno, id=id)

    data = {
        'form' : RecetasDesayunoForm(instance=receta)
    }

    if request.method == 'POST':
        formulario = RecetasDesayunoForm(request.POST, instance=receta, files=request.FILES)
        if formulario.is_valid():
            formulario.save()
            messages.success(request, 'Receta modificada')
            return redirect(to=request.path)
        else:
            data['form'] = formulario

    return render(request, 'Achiga/recetasCrud/modificar.html', data)

@permission_required('AplicacionAchiga.change_recetas_almuerzo')
def modificar_receta3(request, id):

    receta = get_object_or_404(Recetas_almuerzo, id=id)

    data = {
        'form' : RecetasAlmuerzoForm(instance=receta)
    }

    if request.method == 'POST':
        formulario = RecetasAlmuerzoForm(request.POST, instance=receta, files=request.FILES)
        if formulario.is_valid():
            formulario.save()
            messages.success(request, 'Receta modificada')
            return redirect(to=request.path)
        else:
            data['form'] = formulario

    return render(request, 'Achiga/recetasCrud/modificar.html', data)

@permission_required('AplicacionAchiga.change_recetas_cena')
def modificar_receta4(request, id):

    receta = get_object_or_404(Recetas_cena, id=id)

    data = {
        'form' : RecetasCenaForm(instance=receta)
    }

    if request.method == 'POST':
        formulario = RecetasCenaForm(request.POST, instance=receta, files=request.FILES)
        if formulario.is_valid():
            formulario.save()
            messages.success(request, 'Receta modificada')
            return redirect(to=request.path)
        else:
            data['form'] = formulario

    return render(request, 'Achiga/recetasCrud/modificar.html', data)



@permission_required('AplicacionAchiga.delete_recetas_postre')
def eliminar_receta1(request, id):
    receta = get_object_or_404(Recetas_postre, id=id)
    receta.delete()
    return redirect(to="Listar")
@permission_required('AplicacionAchiga.delete_recetas_desayuno')
def eliminar_receta2(request, id):
    receta = get_object_or_404(Recetas_desayuno, id=id)
    receta.delete()
    return redirect(to="Listar")
@permission_required('AplicacionAchiga.delete_recetas_almuerzo')
def eliminar_receta3(request, id):
    receta = get_object_or_404(Recetas_almuerzo, id=id)
    receta.delete()
    return redirect(to="Listar")
@permission_required('AplicacionAchiga.delete_recetas_cena')
def eliminar_receta4(request, id):
    receta = get_object_or_404(Recetas_cena, id=id)
    receta.delete()
    return redirect(to="Listar")









""" usuarios """








@permission_required('auth.view_user')
def ListarUsuarios(request):
    usuarios = User.objects.all()

    data = {
        'usuarios' : usuarios,
    }

    return render(request, 'Achiga/usuariosCrud/listar.html', data)

@permission_required('auth.change_user')
def modificar_usuario(request, id):
    usuario = get_object_or_404(User, id=id)

    data = {
        'form': UserChangeForm(instance=usuario)
    }

    if request.method == 'POST':
        formulario = UserChangeForm(request.POST, instance=usuario)
        if formulario.is_valid():
            formulario.save()
            messages.success(request, 'Usuario modificado')
            return redirect(to=request.path)
        else:
            data['form'] = formulario

    return render(request, 'Achiga/usuariosCrud/modificar.html', data)

@permission_required('auth.delete_user')
def eliminar_usuario(request, id):
    usuario = get_object_or_404(User, id=id)
    usuario.delete()
    return redirect(to="ListarUsuarios")






















""" ingredientes """










@permission_required('AplicacionAchiga.view_ingredientes_postre')
def ListarIngredientes(request):
    receta1 = Ingredientes_postre.objects.all()
    receta2 = Ingredientes_desayuno.objects.all()
    receta3 = Ingredientes_almuerzo.objects.all()
    receta4 = Ingredientes_cena.objects.all()

    data = {
        'receta1' : receta1,
        'receta2' : receta2,
        'receta3' : receta3,
        'receta4' : receta4,
    }

    return render(request, 'Achiga/recetasCrud/Ingredientes/listaringre.html', data)

def ingredientes_receta(request, form_class):
    data = {'form': form_class()}

    if request.method == 'POST':
        formulario = form_class(request.POST, files=request.FILES)
        if formulario.is_valid():
            formulario.save()
            messages.success(request, 'Ingredientes agregados')
            return redirect(to=request.path)
        else:
            data['form'] = formulario

    return render(request, 'Achiga/recetasCrud/Ingredientes/ingredientes.html', data)

@permission_required('AplicacionAchiga.add_ingredientes_postre')
def ingredientes_postre(request):
    return ingredientes_receta(request, IngredientesPostreForm)
@permission_required('AplicacionAchiga.add_ingredientes_desayuno')
def ingredientes_desayuno(request):
    return ingredientes_receta(request, IngredientesDesayunoForm)
@permission_required('AplicacionAchiga.add_ingredientes_almuerzo')
def ingredientes_almuerzo(request):
    return ingredientes_receta(request, IngredientesAlmuerzoForm)
@permission_required('AplicacionAchiga.add_ingredientes_cena')
def ingredientes_cena(request):
    return ingredientes_receta(request, IngredientesCenaForm)



@permission_required('AplicacionAchiga.change_ingredientes_postre')
def modificar_ingredientes_receta1(request, id):
    ingredientes = get_object_or_404(Ingredientes_postre, id=id)

    data = {
        'form': IngredientesPostreForm(instance=ingredientes)
    }

    if request.method == 'POST':
        formulario = IngredientesPostreForm(request.POST, instance=ingredientes, files=request.FILES)
        if formulario.is_valid():
            formulario.save()
            messages.success(request, 'Ingredientes modificados')
            return redirect(to=request.path)
        else:
            data['form'] = formulario

    return render(request, 'Achiga/recetasCrud/Ingredientes/modificar.html', data)

# Repite el patrón para las demás vistas de modificar ingredientes...

@permission_required('AplicacionAchiga.change_ingredientes_desayuno')
def modificar_ingredientes_receta2(request, id):
    ingredientes = get_object_or_404(Ingredientes_desayuno, id=id)

    data = {
        'form': IngredientesDesayunoForm(instance=ingredientes)
    }

    if request.method == 'POST':
        formulario = IngredientesDesayunoForm(request.POST, instance=ingredientes, files=request.FILES)
        if formulario.is_valid():
            formulario.save()
            messages.success(request, 'Ingredientes modificados')
            return redirect(to=request.path)
        else:
            data['form'] = formulario

    return render(request, 'Achiga/recetasCrud/Ingredientes/modificar.html', data)

# Repite el patrón para las demás vistas de modificar ingredientes...

@permission_required('AplicacionAchiga.change_ingredientes_almuerzo')
def modificar_ingredientes_receta3(request, id):
    ingredientes = get_object_or_404(Ingredientes_almuerzo, id=id)

    data = {
        'form': IngredientesAlmuerzoForm(instance=ingredientes)
    }

    if request.method == 'POST':
        formulario = IngredientesAlmuerzoForm(request.POST, instance=ingredientes, files=request.FILES)
        if formulario.is_valid():
            formulario.save()
            messages.success(request, 'Ingredientes modificados')
            return redirect(to=request.path)
        else:
            data['form'] = formulario

    return render(request, 'Achiga/recetasCrud/Ingredientes/modificar.html', data)

# Repite el patrón para las demás vistas de modificar ingredientes...

@permission_required('AplicacionAchiga.change_ingredientes_cena')
def modificar_ingredientes_receta4(request, id):
    ingredientes = get_object_or_404(Ingredientes_cena, id=id)

    data = {
        'form': IngredientesCenaForm(instance=ingredientes)
    }

    if request.method == 'POST':
        formulario = IngredientesCenaForm(request.POST, instance=ingredientes, files=request.FILES)
        if formulario.is_valid():
            formulario.save()
            messages.success(request, 'Ingredientes modificados')
            return redirect(to=request.path)
        else:
            data['form'] = formulario

    return render(request, 'Achiga/recetasCrud/Ingredientes/modificar.html', data)




@permission_required('AplicacionAchiga.delete_ingredientes_postre')
def eliminar_ingrediente_receta1(request, id):
    ingrediente = get_object_or_404(Ingredientes_postre, id=id)
    ingrediente.delete()
    return redirect(to="ListarIngred")
@permission_required('AplicacionAchiga.delete_ingredientes_desayuno')
def eliminar_ingrediente_receta2(request, id):
    ingrediente = get_object_or_404(Ingredientes_desayuno, id=id)
    ingrediente.delete()
    return redirect(to="ListarIngred")
@permission_required('AplicacionAchiga.delete_ingredientes_almuerzo')
def eliminar_ingrediente_receta3(request, id):
    ingrediente = get_object_or_404(Ingredientes_almuerzo, id=id)
    ingrediente.delete()
    return redirect(to="ListarIngred")
@permission_required('AplicacionAchiga.delete_ingredientes_cena')
def eliminar_ingrediente_receta4(request, id):
    ingrediente = get_object_or_404(Ingredientes_cena, id=id)
    ingrediente.delete()
    return redirect(to="ListarIngred")




























""" preparacion """







@permission_required('AplicacionAchiga.view_preparacion_postre')
def ListarPreparacion(request):
    receta1 = Preparacion_postre.objects.all()
    receta2 = Preparacion_desayuno.objects.all()
    receta3 = Preparacion_almuerzo.objects.all()
    receta4 = Preparacion_cena.objects.all()

    data = {
        'receta1' : receta1,
        'receta2' : receta2,
        'receta3' : receta3,
        'receta4' : receta4,
    }

    return render(request, 'Achiga/recetasCrud/Preparacion/listarprepa.html', data)

def preparacion_receta(request, form_class):
    data = {'form': form_class()}

    if request.method == 'POST':
        formulario = form_class(request.POST, files=request.FILES)
        if formulario.is_valid():
            formulario.save()
            messages.success(request, 'Receta agregada')
            return redirect(to=request.path)
        else:
            data['form'] = formulario

    return render(request, 'Achiga/recetasCrud/Preparacion/preparacion.html', data)

@permission_required('AplicacionAchiga.add_preparacion_postre')
def preparacion_postre(request):
    return preparacion_receta(request, PreparacionPostreForm)
@permission_required('AplicacionAchiga.add_preparacion_desayuno')
def preparacion_desayuno(request):
    return preparacion_receta(request, PreparacionDesayunoForm)
@permission_required('AplicacionAchiga.add_preparacion_almuerzo')
def preparacion_almuerzo(request):
    return preparacion_receta(request, PreparacionAlmuerzoForm)
@permission_required('AplicacionAchiga.add_preparacion_cena')
def preparacion_cena(request):
    return preparacion_receta(request, PreparacionCenaForm)
@permission_required('AplicacionAchiga.change_preparacion_postre')



@permission_required('AplicacionAchiga.change_preparacion_postre')
def modificar_preparacion_receta1(request, id):
    preparacion = get_object_or_404(Preparacion_postre, id=id)

    data = {
        'form': PreparacionPostreForm(instance=preparacion)
    }

    if request.method == 'POST':
        formulario = PreparacionPostreForm(request.POST, instance=preparacion, files=request.FILES)
        if formulario.is_valid():
            formulario.save()
            messages.success(request, 'Preparacion modificada')
            return redirect(to=request.path)
        else:
            data['form'] = formulario

    return render(request, 'Achiga/recetasCrud/Preparacion/modificar.html', data)

# Repite el patrón para las demás vistas de modificar ingredientes...

@permission_required('AplicacionAchiga.change_preparacion_desayuno')
def modificar_preparacion_receta2(request, id):
    preparacion = get_object_or_404(Preparacion_desayuno, id=id)

    data = {
        'form': PreparacionDesayunoForm(instance=preparacion)
    }

    if request.method == 'POST':
        formulario = PreparacionDesayunoForm(request.POST, instance=preparacion, files=request.FILES)
        if formulario.is_valid():
            formulario.save()
            messages.success(request, 'Preparacion modificada')
            return redirect(to=request.path)
        else:
            data['form'] = formulario

    return render(request, 'Achiga/recetasCrud/Preparacion/modificar.html', data)

# Repite el patrón para las demás vistas de modificar ingredientes...

@permission_required('AplicacionAchiga.change_preparacion_almuerzo')
def modificar_preparacion_receta3(request, id):
    preparacion = get_object_or_404(Preparacion_almuerzo, id=id)

    data = {
        'form': PreparacionAlmuerzoForm(instance=preparacion)
    }

    if request.method == 'POST':
        formulario = PreparacionAlmuerzoForm(request.POST, instance=preparacion, files=request.FILES)
        if formulario.is_valid():
            formulario.save()
            messages.success(request, 'Preparacion modificada')
            return redirect(to=request.path)
        else:
            data['form'] = formulario

    return render(request, 'Achiga/recetasCrud/Preparacion/modificar.html', data)

# Repite el patrón para las demás vistas de modificar ingredientes...

@permission_required('AplicacionAchiga.change_preparacion_cena')
def modificar_preparacion_receta4(request, id):
    preparacion = get_object_or_404(Preparacion_cena, id=id)

    data = {
        'form': PreparacionCenaForm(instance=preparacion)
    }

    if request.method == 'POST':
        formulario = PreparacionCenaForm(request.POST, instance=preparacion, files=request.FILES)
        if formulario.is_valid():
            formulario.save()
            messages.success(request, 'Preparacion modificada')
            return redirect(to=request.path)
        else:
            data['form'] = formulario

    return render(request, 'Achiga/recetasCrud/Preparacion/modificar.html', data)






@permission_required('AplicacionAchiga.delete_preparacion_postre')
def eliminar_preparacion_receta1(request, id):
    preparacion = get_object_or_404(Preparacion_postre, id=id)
    preparacion.delete()
    return redirect(to="ListarPrepa")
@permission_required('AplicacionAchiga.delete_preparacion_desayuno')
def eliminar_preparacion_receta2(request, id):
    preparacion = get_object_or_404(Preparacion_desayuno, id=id)
    preparacion.delete()
    return redirect(to="ListarPrepa")
@permission_required('AplicacionAchiga.delete_preparacion_almuerzo')
def eliminar_preparacion_receta3(request, id):
    preparacion = get_object_or_404(Preparacion_almuerzo, id=id)
    preparacion.delete()
    return redirect(to="ListarPrepa")
@permission_required('AplicacionAchiga.delete_preparacion_cena')
def eliminar_preparacion_receta4(request, id):
    preparacion = get_object_or_404(Preparacion_cena, id=id)
    preparacion.delete()
    return redirect(to="ListarPrepa")














@permission_required('AplicacionAchiga.view_publicidad')
def ListarPublicidad(request):
    publicidad = Publicidad.objects.all()

    data = {
        'publicidad' : publicidad,

    }

    return render(request, 'Achiga/publicidad/publicidad.html', data)

def publicidad_receta(request, form_class):
    data = {'form': form_class()}

    if request.method == 'POST':
        formulario = form_class(request.POST, files=request.FILES)
        if formulario.is_valid():
            formulario.save()
            messages.success(request, 'Publicidad agregada')
            return redirect(to=request.path)
        else:
            data['form'] = formulario

    return render(request, 'Achiga/publicidad/publicidad_receta.html', data)

@permission_required('AplicacionAchiga.add_publicidad')
def publicidad(request):
    return publicidad_receta (request, PublicidadForm)    

@permission_required('AplicacionAchiga.change_publicidad')
def modificar_publicidad_receta(request, id):
    publicidad = get_object_or_404(Publicidad, id=id)

    data = {
        'form': PublicidadForm(instance=publicidad)
    }

    if request.method == 'POST':
        formulario = PublicidadForm(request.POST, instance=publicidad, files=request.FILES)
        if formulario.is_valid():
            formulario.save()
            messages.success(request, 'Publicidad modificada')
            return redirect(to=request.path)
        else:
            data['form'] = formulario

    return render(request, 'Achiga/publicidad/publicidad_receta.html', data)

@permission_required('AplicacionAchiga.delete_publicidad')
def eliminar_publicidad_receta(request, id):
    publicidad = get_object_or_404(Publicidad, id=id)
    publicidad.delete()
    return redirect(to="Publicidad")