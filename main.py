import sys
import random
from PyQt6.QtWidgets import QApplication, QMainWindow, QPushButton, QVBoxLayout, QWidget
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QPainter, QColor


class Ui_MainWindow:
    def setupUi(self, MainWindow):
        MainWindow.setObjectName("MainWindow")
        MainWindow.setWindowTitle('Генератор окружностей')
        MainWindow.setGeometry(300, 300, 600, 400)
        self.centralwidget = QWidget(MainWindow)
        MainWindow.setCentralWidget(self.centralwidget)
        self.pushButton = QPushButton(self.centralwidget)
        self.pushButton.setText('Нажми меня')
        self.layout = QVBoxLayout(self.centralwidget)
        self.layout.addWidget(self.pushButton)
        self.centralwidget.setLayout(self.layout)


class CircleDrawer(QMainWindow):
    def __init__(self):
        super().__init__()
        self.circles = []  
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        self.ui.pushButton.clicked.connect(self.add_circle)

    def add_circle(self):
        diameter = random.randint(30, 150)
        x = random.randint(diameter // 2, self.width() - diameter // 2)
        y = random.randint(diameter // 2, self.height() - 50 - diameter // 2)
        color = QColor(
            random.randint(0, 255), 
            random.randint(0, 255),  
            random.randint(0, 255)  
        )
        self.circles.append((x, y, diameter, color))
        self.update()

    def paintEvent(self, event):
        if self.circles:
            painter = QPainter(self)
            painter.setPen(Qt.PenStyle.NoPen)
            for x, y, diameter, color in self.circles:
                painter.setBrush(color)
                painter.drawEllipse(
                    x - diameter // 2,
                    y - diameter // 2,
                    diameter,
                    diameter
                )


if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = CircleDrawer()
    window.show()
    sys.exit(app.exec())
