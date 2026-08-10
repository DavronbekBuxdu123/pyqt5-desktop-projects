import sys
from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import QApplication,QMainWindow,QHBoxLayout,QWidget,QPushButton

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setGeometry(700,300,700,200)
        self.button1=QPushButton("#1",self)
        self.button2=QPushButton("#2",self)
        self.button3=QPushButton("#3",self)
        self.initUI()

    def initUI(self):
        central_widget=QWidget()
        self.setCentralWidget(central_widget)

        hbox=QHBoxLayout()

        hbox.addWidget(self.button1)
        hbox.addWidget(self.button2)
        hbox.addWidget(self.button3)

        central_widget.setLayout(hbox)
        self.button1.setObjectName("button1")
        self.button2.setObjectName("button2")
        self.button3.setObjectName("button3")

        self.setStyleSheet(""" 
            QPushButton{
                           font-size:40px;
                           font-family:Arial;
                           padding: 15px;
                           margin:25px;
                           border-radius:15px;
                           border:3px solid;
                           }
            QPushButton#button1{
                           background-color:#e05a51;
                           }         
            QPushButton#button2{
                           background-color:#1be03f;
                           }   
            QPushButton#button3{
                           background-color:#1b8be0;
                           }                                           
            QPushButton#button1:hover{
                           background-color:#f21607;
                           }         
            QPushButton#button2:hover{
                           background-color:#05f030;
                           }   
            QPushButton#button3:hover{
                           background-color:#0892fc;
                           }   
                """)

def main():
    app=QApplication(sys.argv)
    window=MainWindow()
    window.show()
    sys.exit(app.exec_())

main()           