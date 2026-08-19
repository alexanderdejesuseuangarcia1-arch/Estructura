class CuentaBancaria:
    # Constructor
    def __init__(self, numero_cuenta, nombre_titular, saldo_inicial):
        # Atributos privados
        self.__numero_cuenta = numero_cuenta
        self.__nombre_titular = nombre_titular

        # Validación del saldo inicial
        if saldo_inicial >= 0:
            self.__saldo = saldo_inicial
        else:
            print("El saldo inicial no puede ser negativo. Se establecerá en $0.00")
            self.__saldo = 0.0

        print("\nLa cuenta fue creada correctamente.")

    # Método para depositar
    def depositar(self, monto):
        if monto > 0:
            self.__saldo += monto
            print(f"Depósito realizado. Nuevo saldo: ${self.__saldo:.2f}")
        else:
            print("No se permiten depósitos de monto negativo o cero.")

    # Método para retirar
    def retirar(self, monto):
        if monto <= 0:
            print("El monto a retirar debe ser mayor a cero.")
        elif monto > self.__saldo:
            print(f"Fondos insuficientes. Saldo disponible: ${self.__saldo:.2f}")
        else:
            self.__saldo -= monto
            print(f"Retiro realizado. Nuevo saldo: ${self.__saldo:.2f}")

    # Método para consultar saldo
    def consultar_saldo(self):
        return f"Saldo actual: ${self.__saldo:.2f}"

    # Método para mostrar todos los datos
    def mostrar_datos(self):
        return (
            "\nDatos completos de la cuenta:\n"
            f"Número de cuenta: {self.__numero_cuenta}\n"
            f"Titular: {self.__nombre_titular}\n"
            f"Saldo actual: ${self.__saldo:.2f}\n"
        )

    # Destructor
    def __del__(self):
        print("\nLa cuenta bancaria ha sido cerrada correctamente.")


# ------------------- PROGRAMA PRINCIPAL CON MENÚ -------------------
if __name__ == "__main__":
    print("=== SISTEMA DE CUENTA BANCARIA ===")

    # Solicitar datos al usuario con validación
    numero_cuenta = input("Ingrese el número de cuenta: ")
    nombre_titular = input("Ingrese el nombre completo del titular: ")

    while True:
        try:
            saldo_inicial = float(input("Ingrese el saldo inicial: "))
            break
        except ValueError:
            print("Entrada no válida. Por favor ingrese un valor numérico.")

    # Crear la cuenta
    cuenta = CuentaBancaria(numero_cuenta, nombre_titular, saldo_inicial)

    # Menú de opciones
    while True:
        print("\n===== MENÚ DE OPCIONES =====")
        print("1. Consultar saldo")
        print("2. Realizar depósito")
        print("3. Realizar retiro")
        print("4. Mostrar todos los datos de la cuenta")
        print("5. Salir y cerrar cuenta")
        print("=============================")

        opcion = input("Seleccione una opción (1-5): ")

        if opcion == "1":
            print(cuenta.consultar_saldo())

        elif opcion == "2":
            while True:
                try:
                    monto = float(input("Ingrese el monto a depositar: "))
                    break
                except ValueError:
                    print("Monto inválido. Ingrese un número.")
            cuenta.depositar(monto)

        elif opcion == "3":
            while True:
                try:
                    monto = float(input("Ingrese el monto a retirar: "))
                    break
                except ValueError:
                    print("Monto inválido. Ingrese un número.")
            cuenta.retirar(monto)

        elif opcion == "4":
            print(cuenta.mostrar_datos())

        elif opcion == "5":
            print("Saliendo del sistema...")
            del cuenta  # Se activa el destructor
            break

        else:
            print("Opción no válida. Intente nuevamente.")