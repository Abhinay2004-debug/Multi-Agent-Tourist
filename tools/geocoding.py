import requests
from typing import Optional, Tuple

class GeocodingTool:
    BASE_URL = "https://nominatim.openstreetmap.org/search"

    def get_coordinates(self, place_name: str) -> Optional[Tuple[float, float]]:
        """
        Fetches the latitude and longitude for a given place name.
        
        Args:
            place_name: The name of the place to search for.
            
        Returns:
            A tuple of (latitude, longitude) if found, else None.
        """
        params = {
            "q": place_name,
            "format": "json",
            "limit": 1
        }
        headers = {
            "User-Agent": "TourismAIAgent/1.0" # Nominatim requires a User-Agent
        }
        
        try:
            response = requests.get(self.BASE_URL, params=params, headers=headers)
            response.raise_for_status()
            data = response.json()
            
            if data:
                lat = float(data[0]["lat"])
                lon = float(data[0]["lon"])
                return lat, lon
            else:
                return None
        except requests.RequestException as e:
            print(f"Error fetching coordinates: {e}")
            return None

if __name__ == "__main__":
    # Simple test
    tool = GeocodingTool()
    coords = tool.get_coordinates("Bangalore")
    print(f"Bangalore: {coords}")
