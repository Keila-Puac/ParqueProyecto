from abc import ABC, abstractmethod

class Atraccion(ABC):
    def __init__(self, nombre, capacidad, duracion):
        self.nombre = nombre
        self.capacidad = capacidad
        self.duracion = duracion

    def mostrar_informacion(self):
        print(f"Nombre: {self.nombre}")
        print(f"Capacidad: {self.capacidad} personas")
        print(f"Duración: {self.duracion} minutos")

    @abstractmethod
    def activar(self):
        pass

class Montaña_rusa(Atraccion):
    def __init__(self, nombre, capacidad, duracion, velocidad_maxima):
        super().__init__(nombre, capacidad, duracion)
        self.velocidad_maxima = velocidad_maxima
    
    def mostrar_informacion(self):
            super().mostrar_informacion()
            print(f"La velocidad maxima es de {self.velocidad_maxima} km/h")
    
    def activar(self):
        print(f"La montaña rusa {self.nombre} arranca a toda velocidad ({self.velocidad_maxima} km/h)")

class Carrusel(Atraccion):
    def __init__(self, nombre, capacidad, duracion, asientos):
        super().__init__(nombre, capacidad, duracion)
        self.asientos = asientos 

    def mostrar_informacion(self):
        super().mostrar_informacion()
        print(f"Asientos ocupados: {self.asientos}/{self.capacidad}")

    def activar(self):
        if self.asientos >= self.capacidad:
            print(f"El carrusel empieza con todos los {self.capacidad} asientos ocupados.")
        else:
            print(f"El carrusel empieza con {self.asientos}/{self.capacidad} asientos ocupados.")

    def esta_lleno(self):
        return self.asientos >= self.capacidad

    def ocupar_asientos(self, cantidad):
        if self.asientos + cantidad <= self.capacidad:
            self.asientos += cantidad
            print(f"Se ocuparon {cantidad} asientos. Ahora hay {self.asientos}/{self.capacidad} ocupados.")
        else:
            print("No hay suficientes asientos disponibles.")

class Juegos_Agua(Atraccion):
    def __init__(self, nombre, capacidad, duracion, altura_caida):
        super().__init__(nombre, capacidad, duracion)
        self.altura_caida = altura_caida

    def mostrar_informacion(self):
        super().mostrar_informacion()
        print(f"Altura de caída: {self.altura_caida} metros")

    def activar(self):
         print(f"El juego de agua {self.nombre} lanza a los visitantes desde {self.altura_caida} metros")