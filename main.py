import os
import sys
from dotenv import load_dotenv
from services.ai_service import AIService
from services.history_service import HistoryService

def main():
    # Load configuration
    load_dotenv()
    api_key = os.getenv("GEMINI_API_KEY")
    
    if not api_key:
        print("Error: GEMINI_API_KEY not found in .env file")
        sys.exit(1)

    # Initialize Services
    try:
        ai_service = AIService(api_key=api_key)
        history_service = HistoryService(max_history=10)
    except Exception as e:
        print(f"Error: Initialization Error: {e}")
        sys.exit(1)

    print("Gemini Modular Chatbot Ready (type 'bye' to exit)\n")

    while True:
        try:
            user_input = input("You: ")
            
            # Ignore empty inputs
            if not user_input.strip():
                continue
            
            if user_input.lower() == "bye":
                print("Bot: Goodbye")
                break

            print("Thinking...")
            
            # 1. Update history with user message
            history_service.add_message("user", user_input)

            # 2. Get formatted contents for Gemini
            gemini_contents = history_service.get_gemini_contents()

            # 3. Generate response via AI service
            try:
                reply = ai_service.generate_response(gemini_contents)
            except Exception as e:
                print(f"Error: {e}")
                # Remove the last user message if API call failed
                history_service.pop_last_user_message()
                continue
            
            # 4. Update history with bot response
            history_service.add_message("assistant", reply)
            
            print(f"Bot: {reply}\n")

        except KeyboardInterrupt:
            print("\n\nBot: Goodbye 👋")
            break
        except Exception as e:
            print(f"Error: An unexpected error occurred: {str(e)}\n")

if __name__ == "__main__":
    main()
