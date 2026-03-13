from classifier import classify_intent
from router import route_and_respond
from logger import log_route

def main():
    print("--- LLM Prompt Router Active (Type 'exit' to quit) ---")
    
    while True:
        try:
            message = input("\nUser: ").strip()

            # Handle empty input
            if not message:
                continue

            # Exit condition
            if message.lower() in ["exit", "quit"]:
                print("Exiting application...")
                break

            # Step 1: Classify intent
            intent = classify_intent(message)
            print(f"Detected Intent: {intent}")

            # Step 2: Route to expert persona
            response = route_and_respond(message, intent)

            # Step 3: Show response
            print(f"\nAssistant: {response}")

            # Step 4: Log request
            log_route(intent, message, response)

        except (EOFError, KeyboardInterrupt):
            print("\nSession interrupted. Exiting...")
            break

if __name__ == "__main__":
    main()