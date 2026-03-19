from collections import deque

from arbol import Nodo


CONEXIONES_VUELOS = {
    "Jiloyork": {"Celaya", "CDMX", "Queretaro"},
    "CDMX": {"Jiloyork"},
    "Sonora": {"Zacatecas", "Sinaloa"},
    "Guanajuato": {"Aguascalientes"},
    "Oaxaca": {"Queretaro"},
    "Sinaloa": {"Celaya", "Sonora", "Jiloyork"},
    "Queretaro": {"Monterrey"},
    "Celaya": {"Jiloyork", "Sinaloa"},
    "Zacatecas": {"Sonora", "Monterrey", "Queretaro"},
    "Monterrey": {"Zacatecas", "Sinaloa"},
    "Tamaulipas": {"Queretaro"},
    "Qeretaro": {"Tamaulipas", "Zacatecas", "Sinaloa", "Jiloyork", "Oaxaca"},
}


def obtener_ciudades(conexiones=None):
    conexiones = conexiones or CONEXIONES_VUELOS
    return sorted(conexiones.keys())


def validar_ciudad(ciudad, conexiones=None):
    conexiones = conexiones or CONEXIONES_VUELOS
    return ciudad in conexiones


def buscar_solucion_bfs(conexiones, estado_inicial, solucion):
    nodos_visitados = []
    nodos_frontera = deque([Nodo(estado_inicial)])

    while nodos_frontera:
        nodo = nodos_frontera.popleft()
        nodos_visitados.append(nodo)

        if nodo.get_datos() == solucion:
            return nodo

        hijos = []
        for siguiente in sorted(conexiones.get(nodo.get_datos(), [])):
            hijo = Nodo(siguiente)
            if not hijo.en_lista(nodos_visitados) and not hijo.en_lista(list(nodos_frontera)):
                hijos.append(hijo)
                nodos_frontera.append(hijo)
        nodo.set_hijos(hijos)

    return None


def reconstruir_camino(nodo_solucion, estado_inicial):
    if nodo_solucion is None:
        return []

    camino = []
    nodo = nodo_solucion
    while nodo.get_padre() is not None:
        camino.append(nodo.get_datos())
        nodo = nodo.get_padre()

    camino.append(estado_inicial)
    camino.reverse()
    return camino


def obtener_ruta_mas_corta(origen, destino, conexiones=None):
    conexiones = conexiones or CONEXIONES_VUELOS

    if not validar_ciudad(origen, conexiones):
        raise ValueError(f"La ciudad de origen '{origen}' no existe en la red.")

    if not validar_ciudad(destino, conexiones):
        raise ValueError(f"La ciudad de destino '{destino}' no existe en la red.")

    if origen == destino:
        return [origen]

    return reconstruir_camino(buscar_solucion_bfs(conexiones, origen, destino), origen)


if __name__ == "__main__":
    print("Solucion :", obtener_ruta_mas_corta("Jiloyork", "Zacatecas"))