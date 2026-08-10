import sys
from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import QApplication,QMainWindow,QLabel
from PyQt5.QtGui import QIcon
from PyQt5.QtGui import QFont
from PyQt5.QtCore import Qt

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("My first GUI")    
        self.setGeometry(100,200,1000,700)
        self.setWindowIcon(QIcon('D:\\Backend\\pyqt5\\gui_intro\\icon.png'))
        label=QLabel("Hello",self)
        label.setFont(QFont("Arial",40))
        label.setGeometry(0,0,500,500)
        label.setStyleSheet("color:blue;"
                            "background-color:yellow;"
                            "font-weight:bold;"
                            "text-decoration:underline;")
        # label.setAlignment(Qt.AlignmentFlag.AlignTop)
        # label.setAlignment(Qt.AlignmentFlag.AlignBottom)
        # label.setAlignment(Qt.AlignmentFlag.AlignVCenter)
        # label.setAlignment(Qt.AlignmentFlag.AlignHCenter)
        # label.setAlignment(Qt.AlignmentFlag.AlignRight)
        # label.setAlignment(Qt.AlignmentFlag.AlignLeft)
        # label.setAlignment(Qt.AlignmentFlag.AlignBottom | Qt.AlignmentFlag.AlignCenter)
        # label.setAlignment(Qt.AlignmentFlag.AlignTop | Qt.AlignmentFlag.AlignHCenter)
        # label.setAlignment(Qt.AlignmentFlag.AlignBottom | Qt.AlignmentFlag.AlignHCenter)
        # label.setAlignment(Qt.AlignmentFlag.AlignVCenter | Qt.AlignmentFlag.AlignHCenter)

def main():
    app=QApplication(sys.argv)
    window=MainWindow()
    window.show()
    sys.exit(app.exec_())


main()