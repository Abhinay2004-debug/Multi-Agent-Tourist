from tools.places_api import PlacesAPI
from typing import List

class PlacesAgent:
    def __init__(self):
        self.api = PlacesAPI()

    def get_places_suggestions(self, place_name: str, lat: float, lon: float) -> str:
        """
        Gets place suggestions and formats the output.
        
        Args:
            place_name: Name of the place.
            lat: Latitude.
            lon: Longitude.
            
        Returns:
            Formatted string of places.
        """
        places = self.api.get_places(lat, lon)
        
        if not places:
            return f"Sorry, I couldn't find any specific tourist attractions in {place_name}."
            
        # Example output:
        # Here are some nice places to visit in Bangalore:
        # - Lalbagh
        # - Sri Chamarajendra Park
        # ...
        
        output = [f"Here are some nice places to visit in {place_name}:"]
        for place in places:
            output.append(f"- {place}")
        
        return "\n".join(output)

    def get_places_list(self, lat: float, lon: float) -> List[str]:
        """Returns just the list of places, useful for combining outputs."""
        return self.api.get_places(lat, lon)
