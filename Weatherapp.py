

import requests 

api_key = '8ef098f0d074563fcdd80f5893d6e8d7'

user_input = input("Enter city: ")

url = f"http://api.openweathermap.org/data/2.5/weather?q={user_input}&appid={api_key}&units=metric"

weather_data = response = requests.get(url)

if weather_data.json()['cod'] == '404':
    print("No city found")
else:
    weather = weather_data.json()['weather'][0]['main']
    temp = round(weather_data.json()['main']['temp'], 0)
    print(f"The weather in {user_input} is {weather} ")
    print(f"The Temperature in {user_input}:  {temp}F")





