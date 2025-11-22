import requests
from typing import Optional, Dict, Any

class WeatherAPI:
    BASE_URL = "https://api.open-meteo.com/v1/forecast"

    def get_weather(self, lat: float, lon: float) -> Optional[Dict[str, Any]]:
        """
        Fetches current weather forecast for the given coordinates.
        
        Args:
            lat: Latitude.
            lon: Longitude.
            
        Returns:
            A dictionary containing weather data if successful, else None.
        """
        params = {
            "latitude": lat,
            "longitude": lon,
            "current": ["temperature_2m", "precipitation_probability"],
            "timezone": "auto"
        }
        
        try:
            response = requests.get(self.BASE_URL, params=params)
            response.raise_for_status()
            return response.json()
        except requests.RequestException as e:
            print(f"Error fetching weather: {e}")
            return None

if __name__ == "__main__":
    # Simple test
    tool = WeatherAPI()
    # Bangalore coordinates
    weather = tool.get_weather(12.9716, 77.5946)
    print(f"Weather: {weather}")
