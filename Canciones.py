# ------------------------------
# Parte 1: Clase NodoCancion
# ------------------------------
class NodoCancion:
    def __init__(self, nombre, artista):
        self.nombre = nombre
        self.artista = artista
        self.siguiente = None  # Referencia al nodo siguiente
        self.anterior = None   # Referencia al nodo anterior


# ------------------------------
# Parte 2: Clase ListaReproduccion
# ------------------------------
class ListaReproduccion:
    def __init__(self):
        self.primero = None  # Primer nodo de la lista
        self.actual = None   # Canción actualmente seleccionada

    # Insertar canción al final de la lista
    def insertar_cancion(self, nombre, artista):
        nuevo_nodo = NodoCancion(nombre, artista)
        
        # Si la lista está vacía
        if self.primero is None:
            self.primero = nuevo_nodo
            nuevo_nodo.siguiente = nuevo_nodo
            nuevo_nodo.anterior = nuevo_nodo
            self.actual = nuevo_nodo
        else:
            # El último nodo es el anterior del primero
            ultimo = self.primero.anterior
            
            # Conectar el nuevo nodo
            ultimo.siguiente = nuevo_nodo
            nuevo_nodo.anterior = ultimo
            nuevo_nodo.siguiente = self.primero
            self.primero.anterior = nuevo_nodo

    # Eliminar canción por nombre
    def eliminar_cancion(self, nombre):
        if self.primero is None:
            print("❌ La lista está vacía")
            return False
        
        nodo_actual = self.primero
        encontrado = False

        # Recorrer la lista circular
        while True:
            if nodo_actual.nombre == nombre:
                encontrado = True
                break
            nodo_actual = nodo_actual.siguiente
            if nodo_actual == self.primero:
                break
        
        if not encontrado:
            print(f"⚠️ Canción '{nombre}' no encontrada")
            return False

        # Caso 1: Solo hay un nodo
        if nodo_actual.siguiente == nodo_actual:
            self.primero = None
            self.actual = None
        
        # Caso 2: Más de un nodo
        else:
            nodo_actual.anterior.siguiente = nodo_actual.siguiente
            nodo_actual.siguiente.anterior = nodo_actual.anterior
            
            # Si eliminamos el primero, actualizar la referencia
            if nodo_actual == self.primero:
                self.primero = nodo_actual.siguiente
            
            # Si eliminamos la canción actual, mover al siguiente
            if nodo_actual == self.actual:
                self.actual = nodo_actual.siguiente

        print(f"✅ Canción '{nombre}' eliminada correctamente")
        return True

    # Buscar canción por nombre
    def buscar_cancion(self, nombre):
        if self.primero is None:
            print("❌ La lista está vacía")
            return None
        
        nodo_actual = self.primero
        while True:
            if nodo_actual.nombre == nombre:
                return nodo_actual
            nodo_actual = nodo_actual.siguiente
            if nodo_actual == self.primero:
                break
        
        return None

    # Mostrar toda la lista
    def mostrar_lista(self):
        if self.primero is None:
            print("📋 Lista de reproducción vacía")
            return
        
        print("\n🎶 Lista de reproducción completa:")
        nodo_actual = self.primero
        contador = 1
        while True:
            print(f"{contador}. {nodo_actual.nombre} - {nodo_actual.artista}")
            nodo_actual = nodo_actual.siguiente
            contador += 1
            if nodo_actual == self.primero:
                break

    # Reproducir siguiente canción
    def reproducir_siguiente(self):
        if self.actual is not None:
            self.actual = self.actual.siguiente
            print(f"➡️ Siguiente: {self.actual.nombre} - {self.actual.artista}")

    # Reproducir canción anterior
    def reproducir_anterior(self):
        if self.actual is not None:
            self.actual = self.actual.anterior
            print(f"⬅️ Anterior: {self.actual.nombre} - {self.actual.artista}")

    # Mostrar canción actual
    def mostrar_actual(self):
        if self.actual is None:
            print("🎵 No hay canción seleccionada")
        else:
            print(f"🎵 Canción actual: {self.actual.nombre} - {self.actual.artista}")


# ------------------------------
# Parte 3: Pruebas del Sistema
# ------------------------------
if __name__ == "__main__":
    # Crear la lista de reproducción
    mi_lista = ListaReproduccion()

    # Registrar 10 canciones con 5 artistas distintos
    canciones = [
        ("Blinding Lights", "The Weeknd"),
        ("Shape of You", "Ed Sheeran"),
        ("Levitating", "Dua Lipa"),
        ("Bad Guy", "Billie Eilish"),
        ("Watermelon Sugar", "Harry Styles"),
        ("Save Your Tears", "The Weeknd"),
        ("Perfect", "Ed Sheeran"),
        ("Don't Start Now", "Dua Lipa"),
        ("Ocean Eyes", "Billie Eilish"),
        ("As It Was", "Harry Styles")
    ]

    print("=== 1. INSERTANDO CANCIONES ===")
    for nombre, artista in canciones:
        mi_lista.insertar_cancion(nombre, artista)
        print(f"✅ Agregada: {nombre} - {artista}")

    # Mostrar lista completa
    print("\n=== 2. LISTA COMPLETA ===")
    mi_lista.mostrar_lista()

    # Mostrar canción inicial
    print("\n=== 3. CANCIÓN INICIAL ===")
    mi_lista.mostrar_actual()

    # Avanzar varias veces
    print("\n=== 4. AVANZAR CANCIONES ===")
    mi_lista.reproducir_siguiente()
    mi_lista.reproducir_siguiente()
    mi_lista.reproducir_siguiente()

    # Retroceder varias veces
    print("\n=== 5. RETROCEDER CANCIONES ===")
    mi_lista.reproducir_anterior()
    mi_lista.reproducir_anterior()

    # Buscar una canción
    print("\n=== 6. BUSCAR CANCIÓN ===")
    busqueda = mi_lista.buscar_cancion("Levitating")
    if busqueda:
        print(f"✅ Encontrada: {busqueda.nombre} - {busqueda.artista}")
    else:
        print("❌ Canción no encontrada")

    # Eliminar una canción
    print("\n=== 7. ELIMINAR CANCIÓN ===")
    mi_lista.eliminar_cancion("Bad Guy")

    # Mostrar lista actualizada
    print("\n=== 8. LISTA DESPUÉS DE ELIMINAR ===")
    mi_lista.mostrar_lista()