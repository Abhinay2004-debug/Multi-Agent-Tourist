from tools.weather_api import WeatherAPI

class WeatherAgent:
    def __init__(self):
        self.api = WeatherAPI()

    def get_weather_info(self, place_name: str, lat: float, lon: float) -> str:
        """
        Gets weather information for a place and formats the output.
        
        Args:
            place_name: Name of the place.
            lat: Latitude.
            lon: Longitude.
            
        Returns:
            Formatted weather string.
        """
        weather_data = self.api.get_weather(lat, lon)
        
        if not weather_data:
            return f"Sorry, I couldn't fetch the weather for {place_name}."
            
        current = weather_data.get("current", {})
        temp = current.get("temperature_2m")
        precip_prob = current.get("precipitation_probability", 0) # Default to 0 if not present
        
        # Example output: In Bangalore it’s currently 24°C with a 35% chance of rain.
        return f"In {place_name}, it's currently {temp}°C with a {precip_prob}% chance of rain."
