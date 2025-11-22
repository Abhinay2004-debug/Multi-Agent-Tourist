from agents.parent_agent import TourismAgent

def run_tests():
    agent = TourismAgent()
    
    test_cases = [
        ("Example 1 (Places)", "I’m going to go to Bangalore, let’s plan my trip."),
        ("Example 2 (Weather)", "I’m going to go to Bangalore, what is the temperature there"),
        ("Example 3 (Both)", "I’m going to go to Bangalore, what is the temperature there? And what are the places I can visit?"),
        ("Error Case", "I'm going to go to NonExistentPlace12345")
    ]
    
    print("Running Verification Tests...\n")
    
    for name, input_text in test_cases:
        print(f"--- {name} ---")
        print(f"Input: {input_text}")
        try:
            response = agent.process_request(input_text)
            print(f"Output:\n{response}\n")
        except Exception as e:
            print(f"Error: {e}\n")

if __name__ == "__main__":
    run_tests()
