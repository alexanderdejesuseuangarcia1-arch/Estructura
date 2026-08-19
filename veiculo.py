# ------------------------------
# Clase Base: Vehiculo
# ------------------------------
class Vehiculo:
    def __init__(self, marca, modelo, anio):
        # Atributos privados
        self.__marca = marca
        self.__modelo = modelo
        self.__anio = anio
        self.__velocidad_actual = 0  # Valor inicial por defecto

    # Método para acelerar
    def acelerar(self, incremento):
        if incremento > 0:
            self.__velocidad_actual += incremento
            print(f"{self.__marca} {self.__modelo} acelera. Velocidad actual: {self.__velocidad_actual} km/h")
        else:
            print("El incremento de velocidad debe ser positivo.")

    # Método para frenar
    def frenar(self, decremento):
        if decremento > 0 and self.__velocidad_actual >= decremento:
            self.__velocidad_actual -= decremento
            print(f"{self.__marca} {self.__modelo} frena. Velocidad actual: {self.__velocidad_actual} km/h")
        elif self.__velocidad_actual < decremento:
            self.__velocidad_actual = 0
            print(f"{self.__marca} {self.__modelo} frena hasta detenerse. Velocidad actual: 0 km/h")
        else:
            print("El decremento de velocidad debe ser positivo.")

    # Método para mostrar información general
    def mostrar_informacion(self):
        print(f"--- Información del Vehículo ---")
        print(f"Marca: {self.__marca}")
        print(f"Modelo: {self.__modelo}")
        print(f"Año: {self.__anio}")
        print(f"Velocidad actual: {self.__velocidad_actual} km/h")

    # Método polimórfico (se sobrescribirá en las clases hijas)
    def describir(self):
        return f"Vehículo genérico: {self.__marca} {self.__modelo} del año {self.__anio}"

    # Métodos getters para acceder a atributos privados en clases hijas
    def get_marca(self):
        return self.__marca
    def get_modelo(self):
        return self.__modelo
    def get_anio(self):
        return self.__anio
    def get_velocidad(self):
        return self.__velocidad_actual


# ------------------------------
# Clase Derivada: Automovil
# ------------------------------
class Automovil(Vehiculo):
    def __init__(self, marca, modelo, anio, numero_puertas):
        # Llamada al constructor de la clase padre
        super().__init__(marca, modelo, anio)
        self.__numero_puertas = numero_puertas

    # Método específico de Automóvil
    def encender_aire_acondicionado(self):
        print(f"El automóvil {self.get_marca()} {self.get_modelo()} ha encendido el aire acondicionado.")

    # Sobreescritura del método describir() (Polimorfismo)
    def describir(self):
        return f"Soy un automóvil de {self.__numero_puertas} puertas."

    # Sobreescritura de mostrar_informacion para agregar atributo propio
    def mostrar_informacion(self):
        super().mostrar_informacion()
        print(f"Número de puertas: {self.__numero_puertas}\n")


# ------------------------------
# Clase Derivada: Motocicleta
# ------------------------------
class Motocicleta(Vehiculo):
    def __init__(self, marca, modelo, anio, cilindraje):
        super().__init__(marca, modelo, anio)
        self.__cilindraje = cilindraje

    # Método específico de Motocicleta
    def realizar_caballito(self):
        if self.get_velocidad() > 0:
            print(f"¡La motocicleta {self.get_marca()} {self.get_modelo()} realiza un caballito! 🛵🏍️")
        else:
            print("No se puede realizar el caballito: la motocicleta está detenida.")

    # Sobreescritura del método describir() (Polimorfismo)
    def describir(self):
        return f"Soy una motocicleta de {self.__cilindraje} cc."

    # Sobreescritura de mostrar_informacion
    def mostrar_informacion(self):
        super().mostrar_informacion()
        print(f"Cilindraje: {self.__cilindraje} cc\n")


# ------------------------------
# Clase Derivada: Camion
# ------------------------------
class Camion(Vehiculo):
    def __init__(self, marca, modelo, anio, capacidad_carga):
        super().__init__(marca, modelo, anio)
        self.__capacidad_carga = capacidad_carga
        self.__carga_actual = 0

    # Método específico de Camión
    def cargar_mercancia(self, peso):
        if peso > 0:
            if self.__carga_actual + peso <= self.__capacidad_carga:
                self.__carga_actual += peso
                print(f"Se han cargado {peso} toneladas. Carga total: {self.__carga_actual}/{self.__capacidad_carga} toneladas.")
            else:
                print(f"Error: Excede la capacidad máxima de {self.__capacidad_carga} toneladas.")
        else:
            print("El peso a cargar debe ser positivo.")

    # Sobreescritura del método describir() (Polimorfismo)
    def describir(self):
        return f"Soy un camión con capacidad de {self.__capacidad_carga} toneladas."

    # Sobreescritura de mostrar_informacion
    def mostrar_informacion(self):
        super().mostrar_informacion()
        print(f"Capacidad de carga: {self.__capacidad_carga} toneladas")
        print(f"Carga actual: {self.__carga_actual} toneladas\n")


# ------------------------------
# Programa Principal
# ------------------------------
if __name__ == "__main__":
    print("===== CREACIÓN DE OBJETOS Y LLAMADA DE MÉTODOS =====")

    # Creación de objetos solicitados
    auto1 = Automovil("Toyota", "Corolla", 2024, 4)
    auto2 = Automovil("Ford", "Mustang", 2023, 2)

    moto1 = Motocicleta("Yamaha", "YZF-R3", 2025, 321)
    moto2 = Motocicleta("Honda", "CB125F", 2024, 125)

    camion1 = Camion("Mercedes-Benz", "Actros", 2022, 20)

    # Prueba de métodos específicos y generales
    print("\n--- Prueba de Automóviles ---")
    auto1.mostrar_informacion()
    auto1.acelerar(50)
    auto1.encender_aire_acondicionado()
    auto1.frenar(20)

    auto2.mostrar_informacion()
    auto2.acelerar(80)
    auto2.frenar(80)

    print("\n--- Prueba de Motocicletas ---")
    moto1.mostrar_informacion()
    moto1.acelerar(30)
    moto1.realizar_caballito()

    moto2.mostrar_informacion()
    moto2.realizar_caballito()  # No podrá por estar detenida

    print("\n--- Prueba de Camión ---")
    camion1.mostrar_informacion()
    camion1.cargar_mercancia(12)
    camion1.cargar_mercancia(5)
    camion1.cargar_mercancia(4)  # Excederá la capacidad
    camion1.acelerar(60)


    # Demostración de POLIMORFISMO
    print("\n" + "="*60)
    print("===== DEMOSTRACIÓN DE POLIMORFISMO =====")
    # Lista de objetos de diferentes tipos (todos heredan de Vehiculo)
    lista_vehiculos = [auto1, auto2, moto1, moto2, camion1]

    # Ciclo para llamar al método describir() en cada objeto
    for vehiculo in lista_vehiculos:
        print(f"→ {vehiculo.describir()}")