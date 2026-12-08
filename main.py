import random
import sys

from PyQt5.QtGui import QColor, QPen
from PyQt5.QtWidgets import QApplication, QGraphicsScene, QMainWindow
from UI import Ui_MainWindow


class Window(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)

        self.scene = QGraphicsScene(0, 0, 580, 350)
        self.ui.graphicsView.setScene(self.scene)
        self.ui.pushButton.clicked.connect(self.draw_circle)

    def draw_circle(self):
        diameter = random.randint(20, 150)
        x = random.randint(0, 580 - diameter)
        y = random.randint(0, 350 - diameter)
        color = QColor(random.randint(0, 255), random.randint(0, 255),
                       random.randint(0, 255))
        self.scene.addEllipse(x, y, diameter, diameter, QPen(color, 3))


if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = Window()
    window.show()
    sys.exit(app.exec_())
