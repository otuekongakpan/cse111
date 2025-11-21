#Weather Data Retrieval System

from datetime import datetime
import requests
import json

API_URL = "http://api.weatherapi.com/v1/current.json"
key =  "21ddf7cc271f4b36b9b103624251210"

def get_data_from_api(key, q):
    params = {
        "key": key,
        "q": q
    }

    response = requests.get(API_URL, params=params)
    
    if response.status_code == 200:
        return response.json()
    else:
        return None
    
def parse_weather_data(data):
    parsed_data = {}
    if data:
        parsed_data["location"] = data.get("location", {}).get("name", "")
        parsed_data["temperature"] = data.get("current", {}).get("temp_c", "")
        parsed_data["condition"] = data.get("current", {}).get("condition", {}).get("text", "")
    return parsed_data

def format_weather_output(parsed_data):
    if not parsed_data:
        return "No data available"
    
    location = parsed_data.get("location", "Unknown location")
    temperature = parsed_data.get("temperature", "N/A")
    condition = parsed_data.get("condition", "N/A")
    
    return f"Weather in {location}: {temperature}°C, {condition}"
    

def save_data_to_file(filename, data):
    try:
        with open(filename, 'w') as file:
            json.dump(data, file, indent=4)
        print(f"Data saved to {filename}")
    except Exception as e:
        print(f"Error saving data: {e}")


def main():
    city = input("Enter a city: ")
    data = get_data_from_api(key, city)
    parsed_weather = parse_weather_data(data)
    formatted_weather = format_weather_output(parsed_weather)

    if formatted_weather:
        print(formatted_weather)
    else:
        print("Invalid city, Could not fetch data")
    
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"weather_{city}_{timestamp}.json"
    save_data_to_file(filename, parsed_weather)

if __name__ == "__main__":
    main()

    


