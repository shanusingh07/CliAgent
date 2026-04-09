class HistoryService:
    def __init__(self, max_history=10):
        self.messages = []
        self.max_history = max_history

    def add_message(self, role, content):
        """Adds a message to the history and maintains the limit."""
        self.messages.append({"role": role, "content": content})
        
        # Keep history within limits
        if len(self.messages) > self.max_history:
            self.messages = self.messages[-self.max_history:]
        
        # Ensure conversation starts with user (requirement for Gemini)
        while self.messages and self.messages[0]["role"] == "assistant":
            self.messages.pop(0)

    def pop_last_user_message(self):
        """Removes the last message if it was from the user (useful for retries)."""
        if self.messages and self.messages[-1]["role"] == "user":
            self.messages.pop()

    def get_gemini_contents(self):
        """Formats the history for the Gemini API."""
        gemini_contents = []
        for msg in self.messages:
            role = "model" if msg["role"] == "assistant" else "user"
            gemini_contents.append({"role": role, "parts": [msg["content"]]})
        return gemini_contents

    def clear_history(self):
        """Clears all messages."""
        self.messages = []
