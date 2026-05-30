
(function (){
    console.log("¡El archivo JS de Almacenes, S.A. ha cargado!"); // Si ves esto en la consola F12, el archivo está bien conectado.
    const btnEliminacion=document.querySelectorAll(".btnEliminación");

    btnEliminacion.forEach(btn =>{
        btn.addEventListener('click', (e)=>{
            const confirmacion=confirm ('¿Seguro que quiere elminar el registro?');
            if(!confirmacion){
                e.preventDefault();
            }
        });
    });

}) ();