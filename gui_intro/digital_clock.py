import sys
from PyQt5.QtWidgets import QApplication,QMainWindow,QLabel,QVBoxLayout,QWidget
from PyQt5.QtCore import QTime,QTimer,Qt
from PyQt5.QtGui import QFont,QFontDatabase
class DigitalClock(QMainWindow):
    def __init__(self):
        super().__init__()
        self.time_label=QLabel("12:00:00",self)
        self.timer=QTimer(self)
        self.initUI()

    def initUI(self):
        central_widget=QWidget(self)
        self.setCentralWidget(central_widget)
        self.setWindowTitle("Digital Clock")
        self.setGeometry(600,400,700,200)

        font_id=QFontDatabase.addApplicationFont("D:\\Backend\\pyqt5\\gui_intro\\DS-DIGIT.TTF")
        font_family=QFontDatabase.applicationFontFamilies(font_id)[0]
        my_font=QFont(font_family,150)
        self.time_label.setFont(my_font)

        vbox=QVBoxLayout()
        vbox.addWidget(self.time_label)
        central_widget.setLayout(vbox)

        self.time_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.setStyleSheet("font-size:150px;background-color:black;color:#07f049;")
 
        self.timer.timeout.connect(self.update_time)
        self.timer.start(1000)
        self.update_time()
  
    def update_time(self):
        current_time=QTime.currentTime().toString("hh:mm:ss")
        self.time_label.setText(current_time)
        

class main():
    app=QApplication(sys.argv)
    clock=DigitalClock()
    clock.show()
    sys.exit(app.exec_())

main()