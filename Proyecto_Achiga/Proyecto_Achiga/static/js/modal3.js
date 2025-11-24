function agregarPublicidad() {
    var tipoPublicidad = document.getElementById("tipo_publicidad").value;
    // Redirigir a la vista correspondiente según el tipo de receta seleccionado
    window.location.href = "/AgregarPubli/" + tipoPublicidad + "/";
}

function eliminar_publicidad(id){
    Swal.fire({
        "title":"¿Estás seguro?",
        "text":"Esta acción no se puede revertir",
        "icon":"warning",
        "showCancelButton":true,
        "cancelButtonText":"No, cancelar",
        "confirmButtonText":"Si, eliminar",
        "reverseButton":true,
        "confirmButtonColor":"#dc3545"
    })
    .then(function(result){
        if(result.isConfirmed){
            window.location.href = "/EliminarPublicidad/"+id+"/"
        }
    })
}