class Contacto: 
    """
    Clase que representa un contacto en la agenda.    
    Attributes:
        nombre (str): Nombre completo del contacto
        telefono (str): Numero telefonico del contacto
        email (str): Direccion de correo electronico del contacto
        direccion (str): Direccion fisica del contacto
    """

    def __init__(self, nombre, telefono, email, direccion):
        """ Inicializa un nuevo contacto """
        self.nombre = nombre
        self.telefono = telefono
        self.email = email
        self.direccion = direccion
    """Vamos a tener la creacion y la inicializacion del contacto y vamos a poder actualizar el contacto
    Entonces lo vamos a hacer aqui en este modulo de una vez, no es el CRUD directamente completo, solo 
    vamos a permitir que si un contacto en algun momento dado lo hayamos ingresado con algun error, se 
    pudiera actualizar aqui mismo, entonces le vamos a decir 'actualizar()', le decimos que los atributos 
    sean igual a 'None', si en algun momento no esta ingresado ningun dato, y eso lo conseguimos con 'None'
    """
    def actualizar(self, nombre=None, telefono=None, email=None, direccion=None):
        """Actualizar los datos del contacto con los valores proporcionados, que los campos no puedan estar
        vacios para empezar a cargarse, entonces le vamos a decir 
        'if nombre is not None':
            self.nombre = nombre
        Y este proceso lo vamos a repetir
        """
        if nombre is not None:
            self.nombre = nombre
        if telefono is not None:
            self.telefono = telefono
        if email is not None:
            self.email = email
        if direccion is not None:
            self.direccion = direccion

    """
    Ya tenemos nuestro modulo actulizar tambien trabajando. Bueno ahora necesitamos devolver el contacto en
    un momento dado, ya ingresado, poder ver el contacto en cualquier momento, entonces vamos a usar un 
    modulo (str) y que le vamos a ir a decir?, este modulo lo que va a hacernos es 'Devuelve una representacion
    en texto del contacto', __str__ es un metodo establecido por Python que automaticamente maneja lo que es
    el regreso de informacion en modo texto, o sea ya es directamente una representacion legible de lo que 
    nosotros tengamos, es como un 'print' que se dispara automaticamente al igual que '__init__, entonces 
    usamos 'return f"Nombre: {self.nombre}", el constructor __init__, va a tener el metodo 'actualizar' y va 
    a tener el metodo __str__ automaticamente, entonces el objeto va a cargar, cuando yo instancie un objeto
    va a cargar directamente los atributos, va a trabajar el modulo de actualizar, para cargar los datos y
    va a disparar __str__, para devolvernos el contacto automaticamente, es como cuando en una app ingresas
    los datos, automaticamente sale la plantilla llena, tu estas en el modo edicion pero cuando le dices 
    'guardar', ella lo que hace, es presentarte la planilla con los datos. 
    
    """
    def __str__(self):
        """Devuelve una representacion en texto del contacto"""
        return f"Nombre: {self.nombre}\n Telefono: {self.telefono}\n Email: {self.email}\n Direccion: {self.direccion}"
        
        
        

    
            