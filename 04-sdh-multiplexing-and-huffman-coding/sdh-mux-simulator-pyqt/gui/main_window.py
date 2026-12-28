"""
main_window.py
--------------
Ventana principal de la aplicación. Contiene:
- Un QGraphicsView para el diagrama (DiagramScene).
- Un panel de control para asignar tráfico y mostrar estado.
"""

from PyQt5.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QGraphicsView,
    QLabel, QPushButton, QComboBox, QSpinBox, QMessageBox
)
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QPainter

from gui.diagram_scene import DiagramScene
from model.net_model import NetworkModel

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Simulación MUX SDH STM-1 (Anillo de 3 Nodos)")
        self.setGeometry(100, 100, 800, 600)

        # Modelo de la red
        self.network_model = NetworkModel()

        # Escena y vista gráfica
        self.scene = DiagramScene()
        self.view = QGraphicsView(self.scene)
        self.view.setRenderHints(self.view.renderHints() | QPainter.Antialiasing)

        # Panel de control
        control_panel = self._create_control_panel()

        # Layout principal
        main_layout = QHBoxLayout()
        main_layout.addWidget(self.view, stretch=3)
        main_layout.addWidget(control_panel, stretch=1)

        container = QWidget()
        container.setLayout(main_layout)
        self.setCentralWidget(container)

        # Actualizar la interfaz inicialmente
        self._update_diagram_links()

    def _create_control_panel(self):
        """
        Crea el panel lateral con los controles para asignar/eliminar tráfico.
        """
        panel = QWidget()
        layout = QVBoxLayout()

        # Etiqueta de instrucciones
        label = QLabel("Asignar Tráfico")
        label.setStyleSheet("font-weight: bold; font-size: 14px;")
        layout.addWidget(label)

        # ComboBox para nodo origen
        self.combo_source = QComboBox()
        self.combo_source.addItems(["A", "B", "C"])
        layout.addWidget(QLabel("Nodo Origen:"))
        layout.addWidget(self.combo_source)

        # ComboBox para nodo destino
        self.combo_target = QComboBox()
        self.combo_target.addItems(["A", "B", "C"])
        layout.addWidget(QLabel("Nodo Destino:"))
        layout.addWidget(self.combo_target)

        # Tipo de tráfico
        self.combo_traffic_type = QComboBox()
        self.combo_traffic_type.addItems(["64K", "E1", "E3"])
        layout.addWidget(QLabel("Tipo de Tráfico:"))
        layout.addWidget(self.combo_traffic_type)

        # Cantidad
        self.spin_quantity = QSpinBox()
        self.spin_quantity.setRange(1, 1000)
        layout.addWidget(QLabel("Cantidad:"))
        layout.addWidget(self.spin_quantity)

        # Botones Asignar y Eliminar
        btn_assign = QPushButton("Asignar")
        btn_assign.clicked.connect(self._on_assign_traffic)
        layout.addWidget(btn_assign)

        btn_remove = QPushButton("Eliminar")
        btn_remove.clicked.connect(self._on_remove_traffic)
        layout.addWidget(btn_remove)

        layout.addStretch()
        panel.setLayout(layout)
        return panel

    def _on_assign_traffic(self):
        """
        Maneja el evento de asignar tráfico.
        """
        source = self.combo_source.currentText()
        target = self.combo_target.currentText()
        traffic_type = self.combo_traffic_type.currentText()
        quantity = self.spin_quantity.value()

        if source == target:
            QMessageBox.warning(self, "Error", "El nodo origen y destino deben ser distintos.")
            return

        success = self.network_model.add_traffic(source, target, traffic_type, quantity)
        if not success:
            QMessageBox.critical(self, "Error", "Se excede la capacidad de STM-1 en el enlace.")
        self._update_diagram_links()

    def _on_remove_traffic(self):
        """
        Maneja el evento de eliminar tráfico.
        """
        source = self.combo_source.currentText()
        target = self.combo_target.currentText()
        traffic_type = self.combo_traffic_type.currentText()
        quantity = self.spin_quantity.value()

        success = self.network_model.remove_traffic(source, target, traffic_type, quantity)
        if not success:
            QMessageBox.warning(self, "Error", "No hay suficiente tráfico asignado para eliminar.")
        self._update_diagram_links()

    def _update_diagram_links(self):
        """
        Actualiza los colores de los enlaces en función de la ocupación.
        """
        for (n1, n2) in self.scene.link_items.keys():
            usage = self.network_model.get_link_usage(n1, n2)
            max_e1 = self.network_model.max_capacity_e1
            self.scene.update_link_usage(n1, n2, usage, max_e1)
