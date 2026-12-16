import requests
from datetime import datetime
import json

api_key="1abd97df0a25aeae3b13a67ddc71fc0c"
city=input("enter ur city :")
url= f"https://api.openweathermap.org/data/2.5/weather?q={city}&APPID={api_key}"
try:

    dataa=requests.get(url)
   

    print(dataa.status_code)
    da=dataa.json()
    print(da)

    date= datetime.now().strftime("%Y-%m-%d")
    time = datetime.now().strftime("%H:%M:%S")

    weather=da["main"]["temp"]
    hum=da["main"]["humidity"]
    win=da["wind"]["speed"]

    dis=da["weather"][0]["description"]

    cel = weather - 273.15
    f = (cel * 9/5) + 32 


    r = round(cel)
    e=round(f)
    print(f"Temperature in Farenheiht :{e}°F")
    print(f"temp is :{r}°C" )
    print(f"weather condition  : {dis}")
    print(f"Humidity  : {hum} %")
    print(f"Wind speed : {win}m/s")
    print(f" Todays date: {date}... today's time: {time}")


    # NEW: save file
    with open("weather_log.txt", "a") as f:
       f.write(f"[{date} {time}] City: {city} | Temp: {r}°C ({e}°F) | Condition: {dis} | Humidity: {hum}% | Wind: {win}m/s\n")

    print("Saved to weather_log.txt")


except KeyError:
    print("Unexpected response — check the city name or API key.") 
except json.JSONDecodeError:
    print("Couldn't understand the server's response (not valid JSON).")    
except requests.exceptions.ConnectionError:
    print("No internet connection. Please check your network.")    
  












