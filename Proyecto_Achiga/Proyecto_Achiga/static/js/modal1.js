function agregarPreparacion() {
    var tipoReceta1 = document.getElementById("tipo_receta1").value;
    // Redirigir a la vista correspondiente según el tipo de receta seleccionado
    window.location.href = "/Preparacion/" + tipoReceta1 + "/";
}

function eliminar_preparacion1(id){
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
            window.location.href = "/EliminarPrepa/postre/"+id+"/"
        }
    })
}

function eliminar_preparacion2(id){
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
            window.location.href = "/EliminarPrepa/desayuno/"+id+"/"
        }
    })
}

function eliminar_preparacion3(id){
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
            window.location.href = "/EliminarPrepa/almuerzo/"+id+"/"
        }
    })
}

function eliminar_preparacion4(id){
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
            window.location.href = "/EliminarPrepa/cena/"+id+"/"
        }
    })
}