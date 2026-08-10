import sys
from PyQt5.QtWidgets import QApplication,QMainWindow,QPushButton,QLabel

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setGeometry(700,300,500,500)
        self.button=QPushButton("Click me!",self)
        self.label=QLabel("Hello",self)
        self.initUI()

    def initUI(self):
        self.button.setGeometry(100,200,300,100)
        self.button.setStyleSheet("font-size:30px;")
        self.button.clicked.connect(self.on_click)


        self.label.setGeometry(200,300,200,100)
        self.label.setStyleSheet("font-size:30px;")

    def on_click(self):
        self.label.setText("GoodBye")


def main():
    app=QApplication(sys.argv)
    window=MainWindow()
    window.show()
    sys.exit(app.exec_())

main()            