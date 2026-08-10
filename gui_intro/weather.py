import os
import sys
from dotenv import load_dotenv
from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import (
    QApplication,
    QLabel,
    QLineEdit,
    QPushButton,
    QVBoxLayout,
    QWidget,
)
import requests

load_dotenv()


class WeatherApp(QWidget):

    def __init__(self):
        super().__init__()
        self.label = QLabel("Enter the city name: ")
        self.line_edit = QLineEdit()
        self.button = QPushButton("Get Weather")
        self.emoji = QLabel()
        self.temp = QLabel()
        self.desc = QLabel()
        self.initUI()

    def initUI(self):
        self.setWindowTitle("Weather App")
        self.setGeometry(600, 300, 400, 500)

        vbox = QVBoxLayout()
        vbox.addWidget(self.label)
        vbox.addWidget(self.line_edit)
        vbox.addWidget(self.button)
        vbox.addWidget(self.emoji)
        vbox.addWidget(self.temp)
        vbox.addWidget(self.desc)

        self.setLayout(vbox)


        self.label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.line_edit.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.emoji.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.temp.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.desc.setAlignment(Qt.AlignmentFlag.AlignCenter)


        self.label.setObjectName("label")
        self.line_edit.setObjectName("line_edit")
        self.emoji.setObjectName("emoji")
        self.temp.setObjectName("temp")
        self.desc.setObjectName("desc")
        self.button.setObjectName("button")

        self.setStyleSheet("""
            QLabel, QPushButton, QLineEdit {
                font-family: calibri;
            }
            QLabel#label {
                font-size: 35px;
                font-style: italic;
            }   
            QLineEdit#line_edit {
                font-size: 30px;
                padding: 5px;
            }
            QPushButton#button {
                font-size: 25px;
                font-weight: bold;
                padding: 8px;
            }
            QLabel#temp {
                font-size: 70px;
                font-weight: bold;
            }
            QLabel#emoji {
                font-size: 90px;
                font-family: "Segoe UI Emoji", "Apple Color Emoji";
            }
            QLabel#desc {
                font-size: 30px;
                text-transform: capitalize;
            }   
        """)

        self.button.clicked.connect(self.get_weather)
        self.line_edit.returnPressed.connect(
            self.get_weather
        ) 

    def get_weather(self):
        api_key = os.getenv("API_KEY")

        if not api_key:
            self.display_error(".env faylida API_KEY topilmadi!")
            return

        city = self.line_edit.text().strip()

        if not city:
            self.display_error("Iltimos, shahar nomini kiriting!")
            return

        url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"

        try:
            response = requests.get(url, timeout=5)
            data = response.json()

            if response.status_code == 200:
                self.display_weather(data)
            elif response.status_code == 404:
                self.display_error("Shahar topilmadi! (404)")
            elif response.status_code == 401:
                self.display_error("API kalit xato! (401)")
            else:
                self.display_error(
                    f"Xatolik: {data.get('message', 'Nomaʼlum xato')}"
                )

        except requests.exceptions.ConnectionError:
            self.display_error("Internet aloqasini tekshiring!")
        except requests.exceptions.Timeout:
            self.display_error("Server javob bermadi (Timeout)!")
        except requests.exceptions.RequestException as e:
            self.display_error(f"So'rovda xatolik: {e}")

    def display_weather(self, data):

        temperature = data["main"]["temp"]
        weather_id = data["weather"][0]["id"]
        description = data["weather"][0]["description"]

        self.temp.setText(f"{round(temperature)}°C")
        self.desc.setText(description.capitalize())
        self.emoji.setText(self.get_weather_emoji(weather_id))

    def display_error(self, message):
        self.temp.setStyleSheet("font-size: 20px; color: red;")
        self.temp.setText(message)
        self.emoji.setText("")
        self.desc.setText("")

    @staticmethod
    def get_weather_emoji(weather_id):
        if 200 <= weather_id <= 232:
            return "⛈️"  
        elif 300 <= weather_id <= 321:
            return "🌧️"  
        elif 500 <= weather_id <= 531:
            return "🌧️"  
        elif 600 <= weather_id <= 622:
            return "❄️"  
        elif 701 <= weather_id <= 781:
            return "🌫️" 
        elif weather_id == 800:
            return "☀️"  
        elif 801 <= weather_id <= 804:
            return "☁️"  
        else:
            return "🌡️"


def main():
    app = QApplication(sys.argv)
    weatherapp = WeatherApp()
    weatherapp.show()
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()