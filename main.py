from agents.parent_agent import TourismAgent
import sys

def main():
    agent = TourismAgent()
    
    print("Welcome to the Tourism AI Agent! (Type 'exit' to quit)")
    print("Example: I'm going to go to Bangalore, let's plan my trip.")
    
    while True:
        try:
            user_input = input("\nYou: ")
            if user_input.lower() in ['exit', 'quit']:
                print("Goodbye!")
                break
                
            if not user_input.strip():
                continue
                
            response = agent.process_request(user_input)
            print(f"AI: {response}")
            
        except KeyboardInterrupt:
            print("\nGoodbye!")
            break
        except Exception as e:
            print(f"An error occurred: {e}")

if __name__ == "__main__":
    main()
