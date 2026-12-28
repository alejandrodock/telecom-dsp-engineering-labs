"""
network_model.py
----------------
Define la clase NetworkModel que maneja la lógica de la red SDH (3 nodos en anillo)
y la asignación de tráfico (E1, E3, canales de 64 Kbps) sobre un STM-1.
"""

from model.capacity import STM1_CAPACITY_E1, E1_CHANNELS, E3_CAPACITY_E1, CHANNEL_64K_IN_E1

class NetworkModel:
    """
    Clase que representa un anillo SDH con 3 nodos y permite asignar tráfico 
    entre pares de nodos validando la capacidad de STM-1.
    """

    def __init__(self):
        """
        Inicializa la capacidad total y la ocupación actual en cada enlace.
        - En un anillo de 3 nodos: enlaces A-B, B-C, C-A.
        """
        # Para simplificar, asumimos 3 enlaces: AB, BC, CA
        self.links = {
            ('A', 'B'): 0,  # Capacidad ocupada en E1 (equivalente)
            ('B', 'C'): 0,
            ('C', 'A'): 0
        }
        # Capacidad máxima de STM-1 expresada en "E1 equivalentes"
        self.max_capacity_e1 = STM1_CAPACITY_E1

    def add_traffic(self, source, target, traffic_type, quantity):
        """
        Agrega tráfico entre source y target, validando que no exceda la capacidad.
        
        :param source: Nodo de origen (e.g. 'A')
        :param target: Nodo de destino (e.g. 'B')
        :param traffic_type: '64K', 'E1' o 'E3'
        :param quantity: Cantidad de circuitos
        :return: True si se pudo asignar, False si se excede la capacidad
        """
        # Determina la ocupación en términos de E1
        e1_equiv = self._traffic_to_e1(traffic_type, quantity)
        
        # Identifica el enlace que une source y target en un anillo de 3 nodos
        link = self._get_link(source, target)
        if link is None:
            return False  # Par no válido

        # Valida si hay capacidad
        if self.links[link] + e1_equiv > self.max_capacity_e1:
            return False
        
        # Asigna tráfico
        self.links[link] += e1_equiv
        return True

    def remove_traffic(self, source, target, traffic_type, quantity):
        """
        Elimina tráfico entre source y target (si existe).
        
        :param source: Nodo de origen
        :param target: Nodo de destino
        :param traffic_type: '64K', 'E1', 'E3'
        :param quantity: Cantidad de circuitos
        :return: True si se pudo eliminar, False si no había suficiente tráfico asignado
        """
        e1_equiv = self._traffic_to_e1(traffic_type, quantity)
        link = self._get_link(source, target)
        if link is None:
            return False
        
        # Valida si existe suficiente tráfico para remover
        if self.links[link] < e1_equiv:
            return False
        
        self.links[link] -= e1_equiv
        return True

    def get_link_usage(self, source, target):
        """
        Retorna la ocupación en E1 equivalentes de un enlace.
        """
        link = self._get_link(source, target)
        return self.links.get(link, 0)

    def get_link_free_capacity(self, source, target):
        """
        Retorna la capacidad libre en E1 equivalentes de un enlace.
        """
        return self.max_capacity_e1 - self.get_link_usage(source, target)

    def _traffic_to_e1(self, traffic_type, quantity):
        """
        Convierte una cantidad dada de tráfico en equivalentes E1.
        """
        if traffic_type == '64K':
            # 1 E1 = 31 canales de 64K (asumiendo no hay canal de señalización)
            return (quantity / CHANNEL_64K_IN_E1)
        elif traffic_type == 'E1':
            return quantity
        elif traffic_type == 'E3':
            # 1 E3 = 16 E1 (aprox, simplificado)
            return quantity * E3_CAPACITY_E1
        else:
            return 0

    def _get_link(self, source, target):
        """
        Dado un anillo con nodos A, B, C, retorna la tupla (min, max) 
        que representa el enlace. Ej: (A,B) o (B,C) o (C,A).
        """
        pair = tuple(sorted([source, target]))
        if pair in self.links:
            return pair
        else:
            return None
