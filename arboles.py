class NodoPersona:
    def __init__(self, nombre):
        self.nombre = nombre       # Nombre de la persona
        self.izquierdo = None      # Hijo izquierdo
        self.derecho = None        # Hijo derecho
class ArbolGenealogico:
    def __init__(self):
        self.raiz = None

    # ------------------- Insertar persona -------------------
    def insertar(self, nombre_padre, nombre_nuevo, posicion="izquierda"):
        """Inserta un nuevo miembro como hijo izquierdo o derecho del padre"""
        nuevo_nodo = NodoPersona(nombre_nuevo)

        # Si el árbol está vacío, el nuevo nodo es la raíz
        if self.raiz is None:
            self.raiz = nuevo_nodo
            return True

        # Buscar al nodo padre
        nodo_padre = self.buscar_nodo(self.raiz, nombre_padre)
        if nodo_padre is None:
            print(f"⚠️ No se encontró a '{nombre_padre}' en el árbol")
            return False

        # Asignar en la posición indicada
        if posicion.lower() == "izquierda":
            if nodo_padre.izquierdo is None:
                nodo_padre.izquierdo = nuevo_nodo
                return True
            else:
                print(f"⚠️ El hijo izquierdo de '{nombre_padre}' ya está ocupado")
                return False
        elif posicion.lower() == "derecha":
            if nodo_padre.derecho is None:
                nodo_padre.derecho = nuevo_nodo
                return True
            else:
                print(f"⚠️ El hijo derecho de '{nombre_padre}' ya está ocupado")
                return False
        return False

    # ------------------- Buscar persona -------------------
    def buscar_nodo(self, nodo_actual, nombre):
        """Busca un nodo por nombre y lo devuelve (recursivo)"""
        if nodo_actual is None:
            return None
        if nodo_actual.nombre == nombre:
            return nodo_actual
        # Buscar en subárbol izquierdo
        encontrado = self.buscar_nodo(nodo_actual.izquierdo, nombre)
        if encontrado:
            return encontrado
        # Buscar en subárbol derecho
        return self.buscar_nodo(nodo_actual.derecho, nombre)

    # ------------------- Mostrar árbol jerárquico -------------------
    def mostrar_arbol(self):
        """Muestra la estructura con formato de árbol jerárquico"""
        if self.raiz is None:
            print("El árbol está vacío")
            return

        def recorrer(nodo, prefijo, es_ultimo):
            # Imprimir línea actual
            simbolo_rama = "└── " if es_ultimo else "├── "
            print(prefijo + simbolo_rama + nodo.nombre)

            # Preparar prefijo para niveles siguientes
            nuevo_prefijo = prefijo + ("    " if es_ultimo else "│   ")

            # Obtener lista de hijos existentes
            hijos = []
            if nodo.izquierdo: hijos.append(nodo.izquierdo)
            if nodo.derecho: hijos.append(nodo.derecho)

            # Recorrer hijos
            for i, hijo in enumerate(hijos):
                recorrer(hijo, nuevo_prefijo, i == len(hijos) - 1)

        # Imprimir raíz primero
        print(self.raiz.nombre)
        hijos_raiz = []
        if self.raiz.izquierdo: hijos_raiz.append(self.raiz.izquierdo)
        if self.raiz.derecho: hijos_raiz.append(self.raiz.derecho)

        for i, hijo in enumerate(hijos_raiz):
            recorrer(hijo, "", i == len(hijos_raiz) - 1)

    # ------------------- Contar total de nodos -------------------
    def contar_nodos(self):
        """Devuelve el número total de personas en el árbol"""
        def _contar(nodo):
            if nodo is None:
                return 0
            return 1 + _contar(nodo.izquierdo) + _contar(nodo.derecho)
        return _contar(self.raiz)

    # ------------------- Identificar nodos hoja -------------------
    def obtener_hojas(self):
        """Devuelve lista con los nombres de los nodos sin descendientes"""
        hojas = []
        def _buscar_hojas(nodo):
            if nodo is None:
                return
            if nodo.izquierdo is None and nodo.derecho is None:
                hojas.append(nodo.nombre)
                return
            _buscar_hojas(nodo.izquierdo)
            _buscar_hojas(nodo.derecho)
        _buscar_hojas(self.raiz)
        return hojas
# ------------------- CONSTRUCCIÓN DEL ÁRBOL -------------------
arbol = ArbolGenealogico()

# Nivel 0 → Raíz
arbol.insertar(None, "Abuelo Pedro")

# Nivel 1 → Hijos directos de la raíz
arbol.insertar("Abuelo Pedro", "Padre Juan", posicion="izquierda")
arbol.insertar("Abuelo Pedro", "Tío Luis", posicion="derecha")

# Nivel 2 → Hijos de Padre Juan
arbol.insertar("Padre Juan", "Hijo Carlos", posicion="izquierda")
arbol.insertar("Padre Juan", "Hija Sofía", posicion="derecha")

# Nivel 2 → Hijos de Tío Luis
arbol.insertar("Tío Luis", "Primo Mario", posicion="izquierda")
arbol.insertar("Tío Luis", "Prima Ana", posicion="derecha")

# Nivel 3 → Descendientes de Hijo Carlos
arbol.insertar("Hijo Carlos", "Nieto Diego", posicion="izquierda")
arbol.insertar("Hijo Carlos", "Nieta Valeria", posicion="derecha")

# Nivel 3 → Descendientes de Hija Sofía
arbol.insertar("Hija Sofía", "Nieto Leo", posicion="izquierda")
print("🌳 ESTRUCTURA DEL ÁRBOL GENEALÓGICO")
arbol.mostrar_arbol()

print(f"\n👥 Total de personas: {arbol.contar_nodos()}")
print(f"🍂 Nodos hoja (sin descendientes): {', '.join(arbol.obtener_hojas())}")            