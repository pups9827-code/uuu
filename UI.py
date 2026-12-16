from PyQt6 import QtCore, QtWidgets


class Ui_MainWindow:
    def setupUi(self, MainWindow):
        MainWindow.setWindowTitle('Разноцветные окружности')
        MainWindow.resize(640, 480)

        self.centralwidget = QtWidgets.QWidget(MainWindow)
        self.layout = QtWidgets.QVBoxLayout(self.centralwidget)

        self.pushButton = QtWidgets.QPushButton('Нарисовать окружность')
        self.layout.addWidget(self.pushButton, alignment=QtCore.Qt.AlignmentFlag.AlignLeft)

        self.graphicsView = QtWidgets.QGraphicsView()
        self.layout.addWidget(self.graphicsView)
        MainWindow.setCentralWidget(self.centralwidget)
