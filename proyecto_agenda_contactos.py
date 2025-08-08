"""
Proyecto Agenda de Contactos:
Descripcion del problema:
Necesitamos desarrollar un sistema simple que permita:

Almacenar contactos (nombre, telefono, email, direccion)
Anadir nuevos contactos
Buscar contactos existentes
Actualizar informacion de contactos
Eliminar contactos
Listar todos los contactos
Guardar/cargar contactos desde un archivo

"""

"""
Identificacion e Entidades:
Contacto: representa cada entrada individual en nuestra agenda
AgendaContactos: gestiona la coleccion de contactos
InterfazConsola: maneja la interaccion con el usuario

"""

"""
Diagrama Conceptual de Clases

+------------------------+          +-----------------------+           +------------------------------+
|     Contacto           |          |    AgendaContactos    |           |       InterfazConsola         |
+------------------------+          +-----------------------+           +-------------------------------+
| - nombre               |          | - contactos           |           | - agenda                      |
| - telefono             | <------  | + agregar()           | <------   | + mostrar_menu()              |
| - email                |          | + buscar()            |           | + ejecutar()                  |
| - direccion            |          | + actualizar()        |           | + agregar_contacto()          |
+------------------------+          | + eliminar()          |           | + buscar_contacto()           |
| + __str__()            |          | + listar()            |           | + actualizar_contacto()       |
| + actualizar()         |          | + guardar()           |           | + eliminar_contacto()         |
+------------------------+          | + cargar()            |           | + listar_contacto()           |
                                    +-----------------------+           +-------------------------------+

Explicacion Diagrama Conceptual de Clases:
Estariamos hablando sobre la responsabilidad de cada clase, tendriamos una para el 'contacto', donde estariamos
almacenando la informacion de un contacto individual, permitir las actualizaciones de sus datos y representarse
como un texto legible, entonces si nos damos cuenta, nosotros aqui en el diagrama tendriamos a un 'contacto' que
estaria creando practicamente ese contacto individual, creariamos la agenda de contactos, en donde estariamos
manteniendo una coleccion de contactos, entonces aqui tenemos el contacto individua;
+--------------------------+
|      Contacto            |
+--------------------------+
Y la agenda va a manejar una coleccion de contactos y esta deberia realizar las operaciones SCW, el crear,
leer, actualizar y eliminar. Entonces vemos aca nosotros que tenemos a los contactos, tenemos, el crud, agregar
buscar, actualizar, eliminar. Y este todavia deberia darnos o persistir en en los datos en un archivo, este
podria listarlos, guardarlos y cargarlos, o sea que aqui ya vemos el uso de archivos como manejo como tal para
poder hirlo manejando.   

+--------------------------+
|   AgendaContactos        |
+--------------------------+
| - contactos              |
+--------------------------+
| + agregar()              |
| + buscar()               |
| + actualizar()...etc.    |
+--------------------------+


Vemos entonces que la analogia nos ha llevado a conocer elcontacto, nos lleva a conocer la agenda de contactos
y ahora nos lleva a la interfaz que vamos a utilizar, como indicamos al comienzo que vamos a estar trabajando
con la interfaz de consola. La interfaz de consola deberia manejar la agenda, mostramos el menu, ejecutar, 
agregar un contacto, buscar un contacto, actualizar un contacto, eliminar un contacto, y listar los contactos
Si ustedes se dan cuenta, esta interfaz de consola nos va a presentar opciones para el usuario y nos va a 
permitir capturar las entradas, tambien del usuario y nos permite comunicarse con la agenda para ejecutar 
operaciones.              
+-----------------------------------+
|      InterfazConsola              |
+-----------------------------------+
| - agenda                          |
| + mostrar_menu()                  |
| + ejecutar()                      |
| + agregar_contacto()              |
| + buscar_contacto...etc           |
+-----------------------------------+

1. contacto.py: Contiene la clase Contacto representa cada contacto individual

Se dan cuenta ustedes que importante es realmente los pasos para desarrollar una buena aplicacion? Cual es
la opcion para que nosotros pudieramos empezar a tratar estas modalidades tan interesantes que podemos ir 
nosotros viendo aca? o sea nosotros, podriamos venir y decir, "Bueno entre estas sugerencias, nosotros podemos
ver lo siguiente, como nosotros podemos pensar en iniciar nuestro desarrollo y nuestro analisis?", entonces
podemos pensar, en lo siguiente; deberiamos trabajar de que forma modular, y para ello nosotros deberiamos 
estar teniendo lo siguiente, deberiamos crear nosotros un archivo que se llamara 'contacto.py' que deberia
ser el primero y este archivo que va a tener? va a contener la clase 'Contacto' y que va a hacer esta clase?
representa cada contacto individual, entonces esto deberia de representarnos, precisamente el primer archivo
que estariamos creando, o sea nuestro primer modulo, 

2.agenda_contactos.py: Contiene la clase AgendaContactos que gestiona la coleccion de contactos y las 
operaciones CRUD

Despues un numero dos que deberia de estar manejando lo siguiente; deberiamos crear la agenda_contactos.py 
el cual contiene la clase AgendaContactos, que gestiona la coleccion de contactos y las operaciones CRUD
Entonces vemos nosotros que este deberia de poder estar manejando esto. No vamos a construir en un solo 
archivo todo, porque eso se nos va a volver un gran relajo, verdad? 

3. interfaz_consola.py: contiene la clase InterfazConsola que maneja la interaccion con el usuario   

Entonces deberiamos de implementar de esta maneras y de ahi que vamos a crear? vamos a crear una 
interfaz_consola.py, y que va a manejar? contiene la clase 'InterfazConsola', que maneja la interaccion con
el usuario.    


4. main.py: Es el punto de entrada de la aplicacion que inicia el programa.       

Vamos a construir un modulo final o sea un modulo, un archivo final que deberia ser el 'main.py', es el 
punto de entrada de la aplicacion que inicia el programa.   
 
Se dan cuenta lo que de verdad nos tenemos que sentar a evaluar de primero si o no? se dan cuenta que nos va
a ayudar? esta estructura modular va a seguir las buenas practicas de programacion orientada a objetos POO
donde cada archivo contiene una sola clase, con responsabilidades bien definidas, los archivos pueden importar
las clases que necesitan de otros modulos y la estructura facilita el mantenimiento y la expansion del codigo
Porque cuando nosotros separamos el codigo en diferentes archivos, se mejora esa legibilidad y el mantenimiento
o la mantenibilidad y se puede aplicar el principio de la responsabilidad unica, donde cada clase tiene un 
proposito especifico, eso es parte de la ingenieria de software, y para ejecutar el proyecto, necesitaremos
crear pues estos cuatro archivos Python, en el mismo directorio y luego ejecutar el del main.py, desde nuestra
linea de comandos.    
Y esto practicamente nos llevaria a estar manejando esta estructura tan interesante, verdad?, entonces se 
dan cuenta ustedes, tenemos modularidad, importacion de modulos, que es lo que vamos a estar manejando.    
Hemos manejado el diseno de arquitectura y hemos manejado la gestion de dependencias, eso nos va a ayudar 
mucho con nuestra estructura del programa.   

Observaciones: Importaremos los modulos entre ellos.     
Almacenaje de contactos a traves de un archivo JSON
    

Adicionalmente lo vamos a colocar como observaciones, le vamos a decir que importaremos los modulos entre 
ellos, y adicionalmente vamos a trabajar con almacenaje de contactos a traves de un archivo JSON.


    

    
    """
   


