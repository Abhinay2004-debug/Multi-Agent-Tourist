from tools.geocoding import GeocodingTool
from agents.weather_agent import WeatherAgent
from agents.places_agent import PlacesAgent
import re

class TourismAgent:
    def __init__(self):
        self.geocoding_tool = GeocodingTool()
        self.weather_agent = WeatherAgent()
        self.places_agent = PlacesAgent()

    def process_request(self, user_input: str) -> str:
        """
        Orchestrates the request processing.
        """
        place_name = self._extract_place_name(user_input)
        
        if not place_name:
            return "I'm sorry, I couldn't identify the place you want to visit. Please try saying 'I'm going to go to [Place]' or 'Weather in [Place]'."

        coords = self.geocoding_tool.get_coordinates(place_name)
        if not coords:
            return f"I'm sorry, I don't know this place '{place_name}' exists."
            
        lat, lon = coords
        
        intent_weather = self._check_weather_intent(user_input)
        intent_places = self._check_places_intent(user_input)
        
        # Default logic:
        # If "plan my trip" -> Places
        # If "weather", "temperature" -> Weather
        # If both -> Both
        # If neither but we have a place -> Default to Places (as it's a Tourism agent)
        
        if not intent_weather and not intent_places:
             intent_places = True

        response_parts = []
        
        if intent_weather:
            weather_info = self.weather_agent.get_weather_info(place_name, lat, lon)
            response_parts.append(weather_info)
            
        if intent_places:
            places_info = self.places_agent.get_places_suggestions(place_name, lat, lon)
            response_parts.append(places_info)
            
        if not response_parts:
             return f"I found {place_name}, but I'm not sure what you want to know. You can ask about the weather or places to visit."

        # Join with " And " if multiple parts
        if len(response_parts) > 1:
             # Combined: "In Bangalore, it's currently... Here are some nice places to visit in Bangalore:\n- Place 1..."
             
             weather_text = response_parts[0]
             places_list = self.places_agent.get_places_list(lat, lon)
             
             combined = f"{weather_text}\n\nHere are some nice places to visit in {place_name}:\n"
             for place in places_list:
                 combined += f"- {place}\n"
                 
             return combined

        return "\n".join(response_parts)

    def _extract_place_name(self, text: str) -> str:
        # Improved extraction to handle multiple patterns
        # 1. "go to [Place]"
        # 2. "weather in [Place]"
        # 3. "trip to [Place]"
        # 4. "about [Place]"
        
        patterns = [
            r"go to\s+([a-zA-Z0-9\s]+?)(?:,|;|\.|!|\?|$| and | but )",
            r"weather in\s+([a-zA-Z0-9\s]+?)(?:,|;|\.|!|\?|$| and | but )",
            r"trip to\s+([a-zA-Z0-9\s]+?)(?:,|;|\.|!|\?|$| and | but )",
            r"about\s+([a-zA-Z0-9\s]+?)(?:,|;|\.|!|\?|$| and | but )",
            r"in\s+([a-zA-Z0-9\s]+?)(?:,|;|\.|!|\?|$| and | but )" # Fallback for "places in X"
        ]
        
        for pattern in patterns:
            match = re.search(pattern, text, re.IGNORECASE)
            if match:
                candidate = match.group(1).strip()
                # Filter out common keywords if they got caught
                if candidate.lower() not in ["the", "a", "an"]:
                    return candidate
        return ""

    def _check_weather_intent(self, text: str) -> bool:
        keywords = ["weather", "temperature", "rain", "forecast", "hot", "cold", "climate"]
        return any(k in text.lower() for k in keywords)

    def _check_places_intent(self, text: str) -> bool:
        keywords = ["places", "visit", "attractions", "sightseeing", "plan my trip", "do", "see", "tourism"]
        return any(k in text.lower() for k in keywords)
