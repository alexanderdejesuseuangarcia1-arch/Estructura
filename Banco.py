class TurnoBanco:
    def __init__(self):
        # Colas separadas por nivel de prioridad
        self.cola_diamante = []
        self.cola_oro = []
        self.cola_plata = []
        self.cola_sin = []
        self.contador = 0

        # Tiempos de espera según categoría (en minutos)
        self.tiempos_espera = {
            "diamante": "≤ 2 minutos",
            "oro": "≤ 5 minutos",
            "plata": "15 a 30 minutos",
            "sin_categoria": "30 a 60 minutos"
        }

        # Orden de prioridad (mayor a menor)
        self.orden_prioridad = ["diamante", "oro", "plata", "sin_categoria"]

    def generar_turno(self, nombre, categoria, area_atencion):
        """Crea un nuevo turno y lo agrega a su cola correspondiente"""
        # Validar categoría
        categorias_validas = ["diamante", "oro", "plata", "sin_categoria"]
        if categoria.lower() not in categorias_validas:
            print("❌ Categoría inválida. Usa: diamante, oro, plata o sin_categoria")
            return None

        # Validar área de atención
        areas_validas = ["cajas", "ejecutivos", "consulta de credito"]
        if area_atencion.lower() not in areas_validas:
            print("❌ Área inválida. Usa: cajas, ejecutivos o consulta de credito")
            return None

        self.contador += 1
        categoria = categoria.lower()
        area_atencion = area_atencion.lower()

        turno = {
            "numero": self.contador,
            "nombre": nombre,
            "categoria": categoria,
            "area": area_atencion,
            "tiempo_espera_estimado": self.tiempos_espera[categoria],
            "estado": "En espera"
        }

        # Agregar a la cola correspondiente
        if categoria == "diamante":
            self.cola_diamante.append(turno)
            etiqueta = f"D-{self.contador}"
        elif categoria == "oro":
            self.cola_oro.append(turno)
            etiqueta = f"O-{self.contador}"
        elif categoria == "plata":
            self.cola_plata.append(turno)
            etiqueta = f"P-{self.contador}"
        else:
            self.cola_sin.append(turno)
            etiqueta = f"S-{self.contador}"

        print("\n" + "-"*50)
        print(f"✅ TURNO GENERADO: {etiqueta}")
        print(f"👤 Cliente: {nombre}")
        print(f"⭐ Categoría: {categoria.upper()}")
        print(f"📍 Dirección: {area_atencion.upper()}")
        print(f"⏱️ Tiempo de espera estimado: {turno['tiempo_espera_estimado']}")
        print("-"*50)
        return turno

    def siguiente_turno(self):
        """Devuelve el siguiente turno a atender por orden de prioridad"""
        if self.cola_diamante:
            return self.cola_diamante.pop(0)
        elif self.cola_oro:
            return self.cola_oro.pop(0)
        elif self.cola_plata:
            return self.cola_plata.pop(0)
        elif self.cola_sin:
            return self.cola_sin.pop(0)
        return None

    def atender_siguiente(self):
        """Llama y atiende al siguiente cliente"""
        turno = self.siguiente_turno()
        if turno:
            turno["estado"] = "Atendiendo"
            prefijo = {"diamante":"D", "oro":"O", "plata":"P", "sin_categoria":"S"}[turno["categoria"]]
            etiqueta = f"{prefijo}-{turno['numero']}"

            print("\n" + "="*50)
            print(f"🔔 LLAMANDO AL TURNO: {etiqueta}")
            print(f"👤 Cliente: {turno['nombre']}")
            print(f"⭐ Categoría: {turno['categoria'].upper()}")
            print(f"📍 Área: {turno['area'].upper()}")
            print(f"⏱️ Tiempo de espera estimado: {turno['tiempo_espera_estimado']}")
            print("="*50)
            return turno
        else:
            print("\nℹ️ No hay clientes en espera")
            return None

    def mostrar_cola(self):
        """Muestra todos los turnos pendientes organizados por prioridad"""
        total = len(self.cola_diamante) + len(self.cola_oro) + len(self.cola_plata) + len(self.cola_sin)
        if total == 0:
            print("\nℹ️ No hay turnos pendientes")
            return

        print("\n" + "="*60)
        print(f"📋 LISTA DE ESPERA — Total clientes: {total}")
        print("="*60)

        if self.cola_diamante:
            print("\n💎 DIAMANTE (Espera: ≤ 2 min):")
            for t in self.cola_diamante:
                print(f"   D-{t['numero']} | {t['nombre']} → {t['area']}")

        if self.cola_oro:
            print("\n🥇 ORO (Espera: ≤ 5 min):")
            for t in self.cola_oro:
                print(f"   O-{t['numero']} | {t['nombre']} → {t['area']}")

        if self.cola_plata:
            print("\n🥈 PLATA (Espera: 15-30 min):")
            for t in self.cola_plata:
                print(f"   P-{t['numero']} | {t['nombre']} → {t['area']}")

        if self.cola_sin:
            print("\n📋 SIN CATEGORÍA (Espera: 30-60 min):")
            for t in self.cola_sin:
                print(f"   S-{t['numero']} | {t['nombre']} → {t['area']}")

        print("="*60)


# ------------------- MENÚ INTERACTIVO -------------------
def menu_principal():
    banco = TurnoBanco()
    while True:
        print("\n" + "█"*50)
        print("   SISTEMA DE TURNOS PRIORITARIOS — BANCO")
        print("█"*50)
        print(" 1. Generar nuevo turno")
        print(" 2. Atender siguiente cliente")
        print(" 3. Ver lista de espera completa")
        print(" 4. Salir del sistema")
        opcion = input("\n Selecciona una opción: ")

        if opcion == "1":
            print("\n--- Datos del cliente ---")
            nombre = input(" Nombre del cliente: ").strip()
            if not nombre:
                print("⚠️ Ingresa un nombre válido")
                continue

            print("\n Categorías disponibles:")
            print("   diamante  → Espera máxima 2 min")
            print("   oro       → Espera máxima 5 min")
            print("   plata     → Espera 15 a 30 min")
            print("   sin_categoria → Espera 30 a 60 min")
            cat = input(" Categoría del cliente: ").strip().lower()

            print("\n Áreas de atención:")
            print("   cajas / ejecutivos / consulta de credito")
            area = input(" Área a donde se dirige: ").strip().lower()

            banco.generar_turno(nombre, cat, area)

        elif opcion == "2":
            banco.atender_siguiente()

        elif opcion == "3":
            banco.mostrar_cola()

        elif opcion == "4":
            print("\n👋 Gracias por usar el sistema. ¡Hasta luego!")
            break

        else:
            print("❌ Opción no válida. Intenta nuevamente.")


if __name__ == "__main__":
    menu_principal()