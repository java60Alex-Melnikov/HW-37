import tools

def test_weather_integration():
    print("Testing with valid city 'London':")
    print(tools.getWeather("London"))
    print("-" * 20)
    
    print("Testing with invalid city 'InvalidCityName':")
    print(tools.getWeather("InvalidCityName"))

if __name__ == "__main__":
    test_weather_integration()
