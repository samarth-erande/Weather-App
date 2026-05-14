#Weather API App

# Importing required libraries
import sys
import requests
import os
from dotenv import load_dotenv
from PyQt5.QtWidgets import QApplication,QWidget,QLabel,QLineEdit,QPushButton,QVBoxLayout
from PyQt5.QtGui import QIcon                      
from PyQt5.QtCore import Qt

# Defining the class
class WeatherApp(QWidget):
    # Creating constructor
    def __init__(self):
        super().__init__()
        self.city_label=QLabel("Enter city name: ",self)
        self.city_input=QLineEdit(self)
        self.get_weather_button=QPushButton("Get weather",self)
        self.temperature_label=QLabel(self)
        self.emoji_label=QLabel(self)
        self.description_label=QLabel(self)
        self.initUI()
    
    ## Defining the user interface
    def initUI(self):
        self.setWindowTitle("Weather App")
        #self.setWindowIcon(QIcon("weather_app_icon.png"))
        self.setWindowIcon(QIcon(os.path.join(os.path.dirname(__file__), "weather_app_icon.png")))

        vbox=QVBoxLayout()
        # Adding widgets to layout
        vbox.addWidget(self.city_label)
        vbox.addWidget(self.city_input)
        vbox.addWidget(self.get_weather_button)
        vbox.addWidget(self.temperature_label)
        vbox.addWidget(self.emoji_label)
        vbox.addWidget(self.description_label)

        self.setLayout(vbox)
        
        #Center Align
        self.city_label.setAlignment(Qt.AlignCenter)
        self.city_input.setAlignment(Qt.AlignCenter)
        self.temperature_label.setAlignment(Qt.AlignCenter)
        self.emoji_label.setAlignment(Qt.AlignCenter)
        self.description_label.setAlignment(Qt.AlignCenter)

        # Setting object names
        self.city_label.setObjectName("city_label")
        self.city_input.setObjectName("city_input")
        self.get_weather_button.setObjectName("get_weather_button")
        self.temperature_label.setObjectName("temperature_label")
        self.emoji_label.setObjectName("emoji_label")
        self.description_label.setObjectName("description_label")

        #Style
        self.setStyleSheet(""" 
         QLabel,QPushButton{
                           font-family:calibri;
                           }
         QLabel#city_label{
                           font-size:40px;
                           font-style: italic;
                           }
         QLineEdit#city_input{
                           font-size:40px;
                           }
         QPushButton#get_weather_button{
                           font-size:30px;
                           font-weight:bold;
                           }
         QLabel#temperature_label{
                           font-size:75px;
                           }
         QLabel#emoji_label{
                           font-size:100px;
                           font-family:Segoe UI emoji;
                           }
         QLabel#description_label{
                           font-size:50px;
                           }

""")
        
        #Connecting Signal to slot
        self.get_weather_button.clicked.connect(self.get_weather)
    
    # Functionality
    def get_weather(self):
        load_dotenv()
        api_key = os.getenv("WEATHER_API_KEY")
        city= self.city_input.text()
        url= f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}"
        
        try:
         response=requests.get(url)
         response.raise_for_status()
         data=response.json()# to convert response into json format
        
         if data["cod"]== 200:
            self.display_weather(data)

        
        except requests.exceptions.HTTPError as http_error: # it will response if request module encounter error between 400-500
            match response.status_code:
                case 400:
                    self.display_error("Bad request:\nPlease check your input")
                case 401:
                    self.display_error("Unauthorized:\nInvalid API key")
                case 403:
                    self.display_error("Forbidden:\nAccess Denied")
                case 404:
                    self.display_error("Not Found:\nCity not found")

                case 500:
                    self.display_error("Internal Server Error:\nPlease try again later")
                case 502:
                    self.display_error("Bad Gateway:\nInvalid response for server")
                case 503:
                    self.display_error("Service Unavailable:\nServer Down")
                case 504:
                    self.display_error("Gateway Timeout:\nNo response from server")
                case _:
                    self.display_error(f"HTTP error occured:\n{http_error}")
        
        except requests.exceptions.ConnectionError:
            self.display_error("Connection Error:\nCheck your internet connection")

        except requests.exceptions.Timeout:
            self.display_error("Timeout Error:\nThe request timed out")

        except requests.exceptions.TooManyRedirects:
            self.display_error("Too many Redirects:\nCheck the URL")

       
        except requests.exceptions.RequestException as req_error: # it will response to network problems , invaild url etc
            self.display_error(f"Request Error:\n{req_error}")


    def display_error(self,message):
        self.temperature_label.setStyleSheet("font-size:30px;")
        self.temperature_label.setText(message)
        self.emoji_label.clear()
        self.description_label.clear()

    def display_weather(self,data):
        self.temperature_label.setStyleSheet("font-size:75px;")
        
        #data is dictionary with main as a key having value as another dictionary having key temp
        temperature_k = data["main"]["temp"]
        temperature_c = temperature_k - 273.15
       
        #data is dictionary with weather as a key which has value a list with only one element as a dictionary having key description
        weather_id = data["weather"][0]["id"]
        
        #data is dictionary with weather as a key which has value a list with only one element as a dictionary having key description
        weather_description=data["weather"][0]["description"]



        self.temperature_label.setText(f"{temperature_c:.2f}°C")
        self.emoji_label.setText(self.get_weather_emoji(weather_id))
        self.description_label.setText(weather_description.capitalize())

    @staticmethod
    def get_weather_emoji(weather_id):
        
        if 200<= weather_id <=232:
            return "⛈️"
        elif 300<= weather_id <=321:
            return "🌦️"
        elif 500<= weather_id <=531:
            return "🌧️"
        elif 600<= weather_id <=622:
            return "❄️"
        elif 701<= weather_id <=741:
            return "🌫️"
        elif weather_id ==762:
            return "🌋"
        elif weather_id ==771:
            return "💨"
        elif weather_id ==781:
            return "🌪️"
        elif weather_id ==800:
            return "☀️"
        elif 801<= weather_id <=804:
            return "☁️"
        else:
            return ""
        

if __name__ == "__main__":
    app=QApplication(sys.argv)
    weather_app=WeatherApp()
    weather_app.show()
    sys.exit(app.exec_())