function agregarReceta() {
    var tipoReceta = document.getElementById("tipo_receta").value;
    // Redirigir a la vista correspondiente según el tipo de receta seleccionado
    window.location.href = "/Agregar/" + tipoReceta + "/";
}


function eliminarUsuario(id){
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
            window.location.href = "/EliminarUsuario/"+id+"/"
        }
    })
}

function eliminarPostre(id){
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
            window.location.href = "/Eliminar/postre/"+id+"/"
        }
    })
}

function eliminarDesayuno(id){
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
            window.location.href = "/Eliminar/desayuno/"+id+"/"
        }
    })
}

function eliminarAlmuerzo(id){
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
            window.location.href = "/Eliminar/almuerzo/"+id+"/"
        }
    })
}

function eliminarCena(id){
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
            window.location.href = "/Eliminar/cena/"+id+"/"
        }
    })
}
