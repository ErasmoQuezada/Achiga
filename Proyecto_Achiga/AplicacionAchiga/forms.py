# Esta plantilla de forms es la creación de formularios desde python que django luego trasnforma en html.
from django import forms
from django.contrib.auth.forms import UserCreationForm # Esto es un formulario de registro, simplemente lo importo y lo guardo en una clase.
from django.contrib.auth.models import User
from .models import Recetas_postre, Recetas_desayuno, Recetas_almuerzo, Recetas_cena, Ingredientes_almuerzo, Ingredientes_cena, Ingredientes_desayuno, Ingredientes_postre, Preparacion_almuerzo, Preparacion_cena, Preparacion_desayuno, Preparacion_postre, Publicidad

# Esta clase hereda de UserCreationForm, por lo que no tengo que hacer casi nada, despúes le puedo dar las validaciones que yo quiera.
class CustomUserCreationForm(UserCreationForm):
    class Meta:
        model = User
        fields = ["username","first_name","last_name","email","password1","password2"]


class RecetasPostreForm(forms.ModelForm):
    class Meta:
        model = Recetas_postre
        fields = '__all__'

class RecetasDesayunoForm(forms.ModelForm):
    class Meta:
        model = Recetas_desayuno
        fields = '__all__'

class RecetasAlmuerzoForm(forms.ModelForm):
    class Meta:
        model = Recetas_almuerzo
        fields = '__all__'

class RecetasCenaForm(forms.ModelForm):
    class Meta:
        model = Recetas_cena
        fields = '__all__'



""" preparacion """


class PreparacionPostreForm(forms.ModelForm):
    class Meta:
        model = Preparacion_postre
        fields = '__all__'

class PreparacionDesayunoForm(forms.ModelForm):
    class Meta:
        model = Preparacion_desayuno
        fields = '__all__'

class PreparacionAlmuerzoForm(forms.ModelForm):
    class Meta:
        model = Preparacion_almuerzo
        fields = '__all__'

class PreparacionCenaForm(forms.ModelForm):
    class Meta:
        model = Preparacion_cena
        fields = '__all__'



""" ingredientes """


class IngredientesPostreForm(forms.ModelForm):
    class Meta:
        model = Ingredientes_postre
        fields = '__all__'

class IngredientesDesayunoForm(forms.ModelForm):
    class Meta:
        model = Ingredientes_desayuno
        fields = '__all__'

class IngredientesAlmuerzoForm(forms.ModelForm):
    class Meta:
        model = Ingredientes_almuerzo
        fields = '__all__'

class IngredientesCenaForm(forms.ModelForm):
    class Meta:
        model = Ingredientes_cena
        fields = '__all__'








class PublicidadForm(forms.ModelForm):
    class Meta:
        model = Publicidad
        fields = '__all__'