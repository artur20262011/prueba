
import sys
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QLineEdit, QPushButton, QGridLayout

class Calculadora(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Calculadora Simple")

        self.layout = QVBoxLayout()

        self.pantalla = QLineEdit()
        self.layout.addWidget(self.pantalla)

        grid = QGridLayout()
        botones = [
            ('7',0,0), ('8',0,1), ('9',0,2), ('/',0,3),
            ('4',1,0), ('5',1,1), ('6',1,2), ('*',1,3),
            ('1',2,0), ('2',2,1), ('3',2,2), ('-',2,3),
            ('0',3,0), ('.',3,1), ('=',3,2), ('+',3,3),
        ]

        for texto, fila, col in botones:
            boton = QPushButton(texto)
            boton.clicked.connect(self.click_boton)
            grid.addWidget(boton, fila, col)

        self.layout.addLayout(grid)
        self.setLayout(self.layout)

    def click_boton(self):
        boton = self.sender()
        texto = boton.text()

        if texto == '=':
            try:
                resultado = str(eval(self.pantalla.text()))
                self.pantalla.setText(resultado)
            except:
                self.pantalla.setText("Error")
        else:
            self.pantalla.setText(self.pantalla.text() + texto)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    ventana = Calculadora()
    ventana.show()
    sys.exit(app.exec_())