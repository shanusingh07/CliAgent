# AI Chatbot - Gemini Powered

## Yeh Kya Hai? (What is this?)
Ye ek simple command-line AI chatbot hai jo Google Gemini ke gemini-1.5-flash model se powered hai. Aap isse baat kar sakte ho jaise real assistant!

## Kya Kar Sakta Hai? (Capabilities)
- Continuous conversation with memory (history yaad rakhta hai).
- Koi bhi question poochho - math, code, jokes, etc.
- 'bye' type karo to exit.
- Secure: API key .env mein hidden.

## Logic Kaise Hai? (How Logic Works)
1. Start: System message set "You are a helpful assistant."
2. Loop chalta hai (with Memory Management & Safety):
   - User input le.
   - If 'bye' == exit.
   - User message history mein add.
   - Gemini API call: All history + new message bhejta hai.
   - Response mile to print + history mein save.
3. History maintain: Messages list mein user/model roles ke saath conversation track hoti hai.

**Detailed Step-by-Step Logic (Bina Code Ke):**
1. Shuruaat mein conversation history ek list (messages) ke roop mein initialize hoti hai jisme pehla system prompt hota hai: "You are a helpful assistant."
2. Phir ek infinite loop shuru hota hai:
   * User input liya jaata hai screen se ("You: " prompt ke saath).
   * Agar input.lower() == "bye", to "Goodbye 👋" print karke exit.
   * User ka message history mein `{"role": "user", "content": user_input}` ke roop mein append.
   * Gemini model.generate_content(contents, generation_config=...) call kiya jaata hai.
   * Response mila to reply = response.text, print("Bot:", reply).
   * Bot reply history mein `{"role": "model", "content": reply}` append.
3. History management: Sirf last 10 messages save hote hain taaki long chats mein error na aaye.

Yeh simple lekin powerful design hai conversation memory ke liye!

## Setup (Kaise Run Kare)
1. Dependencies install:
   ```
   pip install google-generativeai python-dotenv
   ```
2. `.env` banao (Aichatbot folder mein):
   ```
   GEMINI_API_KEY=your_gemini_key (your Gemini key)
   ```
3. Run:
   ```
   cd Aichatbot
   python chatbot.py
   ```

## Output Example (Kya Dikhega)
```
🤖 AI Chatbot (type 'bye' to exit)

You: Hello, what is 2+2?
Bot: 2+2 is 4. Anything else?

You: Tell a joke
Bot: Why did the scarecrow win an award? He was outstanding in his field!

You: bye
Bot: Goodbye 👋
```

## Customize
- Model change: `model="gpt-4o"` for better.
- System prompt edit.

## Dependencies
- google-generativeai
- python-dotenv (dotenv)

Happy Chatting! 🚀
