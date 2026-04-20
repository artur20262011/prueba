import sys
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QLineEdit, QPushButton
class Calculadora(QWidget):
    def estrutura(self):
        self.setWindowTitle('culculardora')
        layout = QVBoxLayout()

        self.pantalla = QLineEdit()
        layout.addWidget(self.pantalla)
        for telefono in [
            '7','8','9','+'
        ]
