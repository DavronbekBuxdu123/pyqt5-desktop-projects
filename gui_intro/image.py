import sys
from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import QApplication,QMainWindow,QLabel, QWidget
from PyQt5.QtGui import QPixmap,QIcon
image_url='D:\\Backend\\pyqt5\\gui_intro\\icon.png'
class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setGeometry(1000,400,500,500)
        self.setWindowIcon(QIcon(image_url))

        label=QLabel(self)
        label.setGeometry(0,0,250,250)

        pixmap=QPixmap(image_url)
        label.setPixmap(pixmap)

        label.setScaledContents(True)

    

def main():
    app=QApplication(sys.argv)
    window=MainWindow()
    window.show()
    sys.exit(app.exec_())


main()    