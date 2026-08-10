import sys
from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import QApplication,QMainWindow,QCheckBox, QWidget
from PyQt5.QtCore import Qt
class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setGeometry(700,300,500,500)
        self.checkbox=QCheckBox("Do you like food?",self)
        self.initUI()

    def initUI(self):
        self.checkbox.setGeometry(10,0,300,100)
        self.checkbox.setStyleSheet('font-size:30px;font-family:Arial;')
        self.checkbox.setChecked(False)
        self.checkbox.stateChanged.connect(self.state_changed)

    def state_changed(self,state):
        if state==Qt.Checked:
            print("Yoou like the food")
        else:
            print("You don't like the food")    

def main():
    app=QApplication(sys.argv)
    window=MainWindow()
    window.show()
    sys.exit(app.exec_())

main()            