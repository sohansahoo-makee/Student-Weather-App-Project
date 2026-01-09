import sys   #Gives access to system-level features
import requests   #External library for HTTP Requests
from PyQt5.QtWidgets import (
    QApplication, QWidget, QLabel, QLineEdit, QPushButton, QVBoxLayout  #UI building blocks defining basic classes
)
from PyQt5.QtCore import Qt    #Used for creating GUI interfaces
  

class WeatherApp(QWidget):   #Creates a custom window inherited from QWidget
    def __init__(self):
        super().__init__()   #initializes the parent custom window otherwise won't work

        self.city_label = QLabel("Enter city name:")   #text and label shown on screen
        self.city_input = QLineEdit()                   #text and label shown on screen
        self.get_weather_button = QPushButton("Get Weather")   #text and label shown on screen
        self.temperature_label = QLabel("--°C")             #text and label shown on screen
        self.emoji_label = QLabel("🌤️")                     #text and label shown on screen
        self.description_label = QLabel("")                  #text and label shown on screen

        self.initUI()                            #Calls a separate method to build layout and styling

    def initUI(self):                            #Responsible for Layout,Styling
        self.setWindowTitle("Weather App")        #Sets window title

        vbox = QVBoxLayout()                     #Vertical layout-> Widgets stack top to bottom
        vbox.addWidget(self.city_label)          #Adds widgets in order
        vbox.addWidget(self.city_input)           #Adds widgets in order
        vbox.addWidget(self.get_weather_button)    #Adds widgets in order
        vbox.addWidget(self.temperature_label)     #Adds widgets in order
        vbox.addWidget(self.emoji_label)           #Adds widgets in order
        vbox.addWidget(self.description_label)      #Adds widgets in order

        self.setLayout(vbox)               # Applies layout to the window

        # Center alignment
        for widget in [
            self.city_label,
            self.city_input,
            self.temperature_label,
            self.emoji_label,
            self.description_label
        ]:
            widget.setAlignment(Qt.AlignCenter)     #Aligns to the center

        # Object names (for styling)
        self.city_label.setObjectName("city_label")  #Assigns a CSS Selector ID and sets the Object Name
        self.city_input.setObjectName("city_input")  #Assigns a CSS Selector ID and sets the Object Name
        self.get_weather_button.setObjectName("get_weather_button") #Assigns a CSS Selector ID and sets the Object Name
        self.temperature_label.setObjectName("temperature_label")   #Assigns a CSS Selector ID and sets the Object Name
        self.emoji_label.setObjectName("emoji_label")               #Assigns a CSS Selector ID and sets the Object Name
        self.description_label.setObjectName("description_label")    #Assigns a CSS Selector ID and sets the Object Name
        # Styling
        self.setStyleSheet("""
            QLabel, QPushButton {
                font-family: Calibri;
            }

            QLabel#city_label {
                font-size: 40px;
                font-style: italic;
            }

            QLineEdit#city_input {
                font-size: 40px;
            }

            QPushButton#get_weather_button {
                font-size: 30px;
                font-weight: bold;
            }

            QLabel#temperature_label {
                font-size: 75px;
            }

            QLabel#emoji_label {
                font-size: 100px;
                font-family: "Segoe UI Emoji";
            }

            QLabel#description_label {
                font-size: 50px;
            }
        """)                       #putting the CSS Sizes

        self.get_weather_button.clicked.connect(self.get_weather)   #signal->slot, get weather() is automatically called

    def get_weather(self):    #Runs when button is clicked
        api_key = "9c6753eb83ecf1016c356dcd6599fde3"   # 🔑 replace this   #Open WeatherAPIkey
        city = self.city_input.text().strip()  #Removes extra spaces

        if not city:
            self.display_error("Please enter a city name")   #This helps in preventing empty requests
            return

        url = (
            "https://api.openweathermap.org/data/2.5/weather"
            f"?q={city}&appid={api_key}&units=metric"           #API key
        )

        try:
            response = requests.get(url, timeout=10) #Use timout = 10 for the requests
            response.raise_for_status()
            data = response.json()

            self.display_weather(data)

        except requests.exceptions.HTTPError:
            match response.status_code:
                case 400:
                    self.display_error("Bad request")    #Incase of exceptions print out these statements
                case 401:
                    self.display_error("Invalid API key")
                case 403:
                    self.display_error("Access forbidden")
                case 404:
                    self.display_error("City not found")
                case 500 | 502 | 503 | 504:
                    self.display_error("Server error, try again later")
                case _:
                    self.display_error("HTTP error occurred")

        except requests.exceptions.ConnectionError:
            self.display_error("No internet connection")

        except requests.exceptions.Timeout:
            self.display_error("Request timed out")

        except requests.exceptions.RequestException as e:
            self.display_error(f"Request error: {e}")

    def display_weather(self, data):
        temp = round(data["main"]["temp"])
        description = data["weather"][0]["description"].title()
        condition = data["weather"][0]["main"]

        emoji_map = {
            "Clear": "☀️",
            "Clouds": "☁️",
            "Rain": "🌧️",
            "Snow": "❄️",
            "Thunderstorm": "⛈️",
            "Drizzle": "🌦️",
            "Mist": "🌫️"
        }

        self.temperature_label.setText(f"{temp}°C")
        self.description_label.setText(description)
        self.emoji_label.setText(emoji_map.get(condition, "🌤️"))

    def display_error(self, message):
        self.temperature_label.setStyleSheet("font-size: 30px")
        self.temperature_label.setText(message)
        self.temperature_label.setText("--°C")
        self.emoji_label.setText("❌")
        self.description_label.setText(message)
        
    def display_weather(self,data):
        temperature_k = data["main"]["temp"]
        temperature_c = temperature_k - 273.15
        temperature_f = (temperature_k * 9/5) - 459.67
        print(data)
        self.temperature_label.setText(f"{temperature_f: .0f}F")
        self.description_label.setText(weather_description)
        print(temperature_f)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    weather_app = WeatherApp()
    weather_app.show()
    sys.exit(app.exec_())
