"""
diagram_scene.py
----------------
Escena y elementos gráficos para representar el anillo de 3 nodos (A, B, C).
"""
from PyQt5.QtWidgets import QGraphicsScene, QGraphicsPixmapItem, QGraphicsLineItem
from PyQt5.QtGui import QPen, QBrush, QColor, QPixmap
from PyQt5.QtCore import Qt

class DiagramScene(QGraphicsScene):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.node_positions = {
            'A': (100, 200),
            'B': (300, 100),
            'C': (300, 300),
        }
        # Diccionario para guardar referencias a ítems gráficos
        self.node_items = {}
        self.link_items = {}
        self._setup_scene()

    def _setup_scene(self):
        """
        Crea los nodos y enlaces (líneas) en la escena.
        """
        # Crear nodos
        for node, pos in self.node_positions.items():
            icon_item = QGraphicsPixmapItem(QPixmap("gui/resources/adm_icon.png"))
            icon_item.setOffset(-icon_item.pixmap().width()/2, -icon_item.pixmap().height()/2)
            icon_item.setPos(pos[0], pos[1])
            self.addItem(icon_item)
            self.node_items[node] = icon_item

        # Crear enlaces (A-B, B-C, C-A)
        self._create_link('A', 'B')
        self._create_link('B', 'C')
        self._create_link('C', 'A')

    def _create_link(self, node1, node2):
        """
        Crea una línea que represente el enlace entre node1 y node2.
        """
        x1, y1 = self.node_positions[node1]
        x2, y2 = self.node_positions[node2]
        line_item = QGraphicsLineItem(x1, y1, x2, y2)
        pen = QPen(Qt.darkGreen, 4)
        line_item.setPen(pen)
        self.addItem(line_item)
        # Guardamos referencia usando una tupla ordenada
        link_key = tuple(sorted([node1, node2]))
        self.link_items[link_key] = line_item

    def update_link_usage(self, node1, node2, usage_e1, max_e1):
        """
        Actualiza el color del enlace en función de su ocupación.
        :param usage_e1: ocupación en E1 equivalentes
        :param max_e1: capacidad total en E1 equivalentes
        """
        link_key = tuple(sorted([node1, node2]))
        if link_key not in self.link_items:
            return

        ratio = usage_e1 / max_e1
        # Escoger un color según el porcentaje
        if ratio < 0.5:
            color = Qt.green
        elif ratio < 0.8:
            color = Qt.yellow
        else:
            color = Qt.red

        pen = QPen(color, 4)
        self.link_items[link_key].setPen(pen)
