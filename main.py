import random
import sys
from pathlib import Path

from PyQt5 import uic
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QColor, QPainter, QPen
from PyQt5.QtWidgets import QApplication, QMainWindow


class Window(QMainWindow):
    def __init__(self):
        super().__init__()
        uic.loadUi(str(Path(__file__).with_name("UI.ui")), self)
        self.circles = []
        self.pushButton.clicked.connect(self.add_circle)

    def add_circle(self):
        # Оставляем место для кнопки в верхней части окна.
        top = self.pushButton.geometry().bottom() + 10
        available_width = self.width() - 20
        available_height = self.height() - top - 10
        max_diameter = min(200, available_width, available_height)
        if max_diameter < 10:
            return

        diameter = random.randint(10, max_diameter)
        x = random.randint(10, self.width() - diameter - 10)
        y = random.randint(top, self.height() - diameter - 10)
        self.circles.append((x, y, diameter))
        self.update()

    def paintEvent(self, event):
        super().paintEvent(event)
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)
        painter.setPen(QPen(QColor("yellow"), 3))
        painter.setBrush(Qt.NoBrush)
        for x, y, diameter in self.circles:
            painter.drawEllipse(x, y, diameter, diameter)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = Window()
    window.show()
    sys.exit(app.exec_())
