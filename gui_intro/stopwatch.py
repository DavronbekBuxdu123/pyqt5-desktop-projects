import sys
from PyQt5.QtWidgets import QApplication,QWidget,QVBoxLayout,QHBoxLayout,QLabel,QPushButton
from PyQt5.QtCore import QTime,QTimer,Qt

class StopWatch(QWidget):
    def __init__(self):
        super().__init__()
        self.time=QTime(0,0,0,0)
        self.time_label=QLabel("00:00:00.00")
        self.start_button=QPushButton("Start",self)    
        self.stop_button=QPushButton("Stop",self)    
        self.reset_button=QPushButton("Reset",self)    
        self.timer=QTimer(self)
        self.initUI()

    def initUI(self):
        self.setWindowTitle("StopWatch")

        vbox=QVBoxLayout()
        vbox.addWidget(self.time_label)

        self.time_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        hbox=QHBoxLayout()

        hbox.addWidget(self.start_button)
        hbox.addWidget(self.stop_button)
        hbox.addWidget(self.reset_button)

        vbox.addLayout(hbox)

        self.setLayout(vbox)

        self.setStyleSheet("""
                        QLabel{
                           font-size:150px;
                           background-color:#81f0a1;
                           border-radius:15px;
                           padding:15px;
                           }
                        QPushButton{
                           font-size:50px;
                           padding:15px;
                          
                           }
                           """)
        self.timer.timeout.connect(self.update_display)
        self.start_button.clicked.connect(self.start)
        self.stop_button.clicked.connect(self.stop)
        self.reset_button.clicked.connect(self.reset)

    def start(self):
        self.timer.start(10)  

    def stop(self):
        self.timer.stop()

    def reset(self):
        self.timer.stop()
        self.time = QTime(0, 0, 0, 0)
        self.time_label.setText("00:00:00.00")

    def update_display(self):
        self.time = self.time.addMSecs(10)
        self.time_label.setText(self.time.toString("hh:mm:ss.zz"))


def main():
    app=QApplication(sys.argv)
    stopwatch=StopWatch()
    stopwatch.show()
    sys.exit(app.exec_())

main()    
