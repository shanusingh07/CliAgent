import google.generativeai as genai
from google.api_core.exceptions import GoogleAPIError, ResourceExhausted, InvalidArgument

class AIService:
    def __init__(self, api_key, model_name='gemini-flash-latest'):
        genai.configure(api_key=api_key)
        self.model = genai.GenerativeModel(
            model_name=model_name,
            system_instruction="You are a helpful AI assistant."
        )

    def generate_response(self, gemini_contents):
        """
        Calls the Gemini API to generate a response based on the provided conversation history.
        """
        try:
            response = self.model.generate_content(
                gemini_contents,
                generation_config={
                    "max_output_tokens": 500,
                    "temperature": 0.7,
                }
            )
            
            try:
                return response.text
            except ValueError:
                # If the response was blocked by safety filters
                return "I'm sorry, my safety filters blocked this response."
                
        except (GoogleAPIError, ResourceExhausted, InvalidArgument) as e:
            raise Exception(f"Gemini API Error: {e}")
        except genai.types.BlockedPromptException as e:
            raise Exception(f"Gemini API Error: Your prompt was blocked due to safety concerns. {e}")
        except Exception as e:
            raise Exception(f"An unexpected error occurred in AIService: {str(e)}")
