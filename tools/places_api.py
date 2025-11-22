import requests
from typing import Optional, List, Dict, Any

class PlacesAPI:
    BASE_URL = "https://overpass-api.de/api/interpreter"

    def get_places(self, lat: float, lon: float, radius: int = 5000) -> List[str]:
        """
        Fetches tourist attractions near the given coordinates using Overpass API.
        
        Args:
            lat: Latitude.
            lon: Longitude.
            radius: Search radius in meters.
            
        Returns:
            A list of place names.
        """
        # Overpass QL query to find tourism=attraction nodes/ways/relations around the point
        query = f"""
        [out:json];
        (
          node["tourism"="attraction"](around:{radius},{lat},{lon});
          way["tourism"="attraction"](around:{radius},{lat},{lon});
          relation["tourism"="attraction"](around:{radius},{lat},{lon});
          node["leisure"="park"](around:{radius},{lat},{lon});
        );
        out center;
        """
        
        try:
            response = requests.get(self.BASE_URL, params={"data": query})
            response.raise_for_status()
            data = response.json()
            
            places = []
            for element in data.get("elements", []):
                name = element.get("tags", {}).get("name")
                if name:
                    places.append(name)
            
            # Deduplicate and limit to 5
            unique_places = list(set(places))
            return unique_places[:5]
            
        except requests.RequestException as e:
            print(f"Error fetching places: {e}")
            return []

if __name__ == "__main__":
    # Simple test
    tool = PlacesAPI()
    # Bangalore coordinates
    places = tool.get_places(12.9716, 77.5946)
    print(f"Places: {places}")
