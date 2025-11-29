import requests

def getWeather(city: str) -> str:
    api_key = "9702d797b08045f187b73705252911" 
    url = f"http://api.weatherapi.com/v1/current.json?key={api_key}&q={city}&aqi=no"
    
    try:
        response = requests.get(url)
        response.raise_for_status()
        data = response.json()
        
        location = data['location']['name']
        temp_c = data['current']['temp_c']
        condition = data['current']['condition']['text']
        humidity = data['current']['humidity']
        wind_kph = data['current']['wind_kph']
        
        return (f"1. City name: {location}\n"
                f"2. Temperature: {temp_c} C\n"
                f"3. Condition: {condition}\n"
                f"4. Humidity: {humidity}\n"
                f"5. Wind speed: {wind_kph} kph")
                
    except Exception as e:
        return f"Error fetching weather data: {str(e)}"
