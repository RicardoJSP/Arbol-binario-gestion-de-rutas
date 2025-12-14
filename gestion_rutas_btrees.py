class NodoRuta:
    def __init__(self, IDruta, comuna, distanciaKM, capacidad):
        self.IDruta = IDruta
        self.comuna = comuna
        self.distanciaKM = distanciaKM
        self.capacidad = capacidad
        self.izq = None
        self.der = None
        
class ArbolBinario:
    def __init__(self):
        self.raiz = None

# En esta función, primero creamos el nodo con todos sus datos, luego vemos si el arbol esta vacio,
# Si se encuentra vacío, el nuevo nodo lo agregamos como raiz, para luego iterar sobre el y comparar
# los valores de IDruta para ir agregando los nodos, si el nodo es menor al que ya se encuentra insertado,
# y si está vacío el espacio, insertamos en la izquierda, lo mismo aplica para un valor mayor, pero en ese
# caso, se agrega a la derecha. Importante destacar que cuando un espacio no se encuentra vacío, este tipo
# de algoritmo va recorriendo hacia abajo, hasta llegar al final.
    def agregar_ruta(self, IDruta, comuna, distanciaKM, capacidad):
        nuevo_nodo = NodoRuta(IDruta, comuna, distanciaKM, capacidad)
        if self.raiz == None:
            self.raiz = nuevo_nodo
        else:
          nodo_actual = self.raiz
          while True:
            if nuevo_nodo.IDruta == nodo_actual.IDruta:
                print(f"La ruta con ID {IDruta} ya existe. No se puede agregar rutas duplicadas.")
                return False
            elif nuevo_nodo.IDruta < nodo_actual.IDruta:
                if nodo_actual.izq is None:
                 nodo_actual.izq = nuevo_nodo
                 break
                else:
                 nodo_actual = nodo_actual.izq
            else:
                if nuevo_nodo.IDruta > nodo_actual.IDruta:
                  if nodo_actual.der is None:
                   nodo_actual.der = nuevo_nodo
                   break
                  else:
                     nodo_actual = nodo_actual.der



    def eliminar_ruta(self, IDruta):
     self.raiz = self.eliminar_recursivo(self.raiz, IDruta)
     print(f"Ruta {IDruta} eliminada correctamente.")

    def eliminar_recursivo(self, nodo, IDruta):
     if nodo is None:
        print("No hay nada que eliminar")
        return nodo
     
  # Buscamos el nodo a eliminar:
     if IDruta < nodo.IDruta:
        nodo.izq = self.eliminar_recursivo(nodo.izq, IDruta)
     elif IDruta > nodo.IDruta:
        nodo.der = self.eliminar_recursivo(nodo.der, IDruta)
     else: # (Encontramos el nodo porque es igual)
        if nodo.izq is None: # Caso 1: Nodo sin hijos o con un hijo derecho
           return nodo.der
        elif nodo.der is None: # Caso 2: Nodo con un hijo izquierdo
           return nodo.izq
        else: # Caso 3: Nodo con dos hijos
           sucesor = self.encontrar_minimo(nodo.der)
           nodo.IDruta = sucesor.IDruta
           nodo.comuna = sucesor.comuna
           nodo.distanciaKM = sucesor.distanciaKM
           nodo.capacidad = sucesor.capacidad

           nodo.der = self.eliminar_recursivo(nodo.der, sucesor.IDruta)
     return nodo
    
    def encontrar_minimo(self, nodo):
       actual = nodo
       while actual.izq is not None:
          actual = actual.izq
       return actual
    
    def buscar_ruta(self, IDruta):
       if self.raiz is None:
            print("El arbol esta vacio")
            return None
       
       nodo_actual = self.raiz
       while nodo_actual is not None:
          if IDruta == nodo_actual.IDruta:
             return nodo_actual
          elif IDruta < nodo_actual.IDruta:
             nodo_actual = nodo_actual.izq
          else:
             nodo_actual = nodo_actual.der
       print(f"Ruta {IDruta} no encontrada")
       return None
    
    def generar_informe(self):
       print("---INFORME RUTAS DE ENTREGA-----")
       if self.raiz is None:
          print("No hay rutas registradas")
       else:
          self.recorrido_inorden(self.raiz)

    def recorrido_inorden(self, nodo):
       if nodo is not None:
          self.recorrido_inorden(nodo.izq)
          print(f"ID ruta: {nodo.IDruta}, {nodo.comuna}, Distancia (KM): {nodo.distanciaKM}, Capacidad: {nodo.capacidad} encomiendas")
          self.recorrido_inorden(nodo.der)

# Ejemplo de uso:

arbol = ArbolBinario()
arbol.agregar_ruta(101, "Comuna Talcahuano", 25, 250)
arbol.agregar_ruta(50, "Comuna Concepcion", 15, 150)
arbol.agregar_ruta(150, "Comuna Hualpen", 30, 300)

ruta = arbol.buscar_ruta(50)
if ruta:
    print(f"Ruta encontrada: ID {ruta.IDruta}, {ruta.comuna}, Distancia {ruta.distanciaKM} KM, Capacidad {ruta.capacidad} encomiendas")
arbol.generar_informe()
arbol.eliminar_ruta(101)
arbol.generar_informe()
