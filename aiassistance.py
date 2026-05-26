import json
import os
import re
import random
import datetime
import math
from collections import defaultdict

class AIChatbot:
    def __init__(self):
        self.bot_name = "AkilBeni"
        self.user_name = "Friend"
        self.conversation_history = []
        self.context = {}
        self.mood = "neutral"
        
        # Knowledge base
        self.knowledge = {
            "greetings": [
                "Hello! How can I help you today?",
                "Hi there! What can I do for you?",
                "Hey! Ready to assist you.",
                "Greetings! How may I be of service?"
            ],
            "farewells": [
                "Goodbye! Have a wonderful day!",
                "See you later! Take care!",
                "Bye! Feel free to come back anytime.",
                "Until next time! Stay awesome!"
            ],
            "thanks_responses": [
                "You're very welcome!",
                "Happy to help!",
                "Anytime! That's what I'm here for.",
                "No problem at all!"
            ],
            "unknown": [
                "I'm not sure I understand. Could you rephrase that?",
                "Hmm, I didn't quite get that. Can you elaborate?",
                "I'm still learning! Could you try asking differently?",
                "Interesting! Tell me more about what you mean."
            ]
        }
        
        # Intent patterns
        self.intents = {
            "greeting": r"\b(hi|hello|hey|greetings|howdy|hola)\b",
            "farewell": r"\b(bye|goodbye|see you|later|farewell|quit|exit)\b",
            "thanks": r"\b(thanks|thank you|appreciate|grateful)\b",
            "time": r"\b(time|clock|hour|what time)\b",
            "date": r"\b(date|day|today|month|year)\b",
            "weather": r"\b(weather|temperature|rain|sunny|forecast)\b",
            "math": r"\b(calculate|compute|math|sum|add|subtract|multiply|divide|sqrt|square|power)\b",
            "joke": r"\b(joke|funny|humor|laugh|haha)\b",
            "fact": r"\b(fact|trivia|tell me something|did you know)\b",
            "help": r"\b(help|assist|what can you do|commands|features)\b",
            "name": r"\b(your name|who are you|what are you|call you)\b",
            "user_name": r"\b(my name is|call me|i am|i'm)\b",
            "mood": r"\b(how are you|feeling|mood|doing)\b",
            "remember": r"\b(remember|save|note that|don't forget)\b",
            "recall": r"\b(what did i say|what did i tell you|recall|remind me)\b",
            "news": r"\b(news|headlines|current events|what's happening)\b",
            "translate": r"\b(translate|in spanish|in french|in german|meaning of)\b",
            "definition": r"\b(define|definition|meaning of|what is|what are)\b",
            "story": r"\b(tell me a story|storytime|narrative)\b",
            "quote": r"\b(quote|inspiration|motivate|wisdom)\b",
            "coin": r"\b(flip a coin|coin flip|heads or tails)\b",
            "dice": r"\b(roll dice|roll a die|random number)\b",
            "compliment": r"\b(you're (great|awesome|cool|smart|helpful)|good job|well done)\b",
            "insult": r"\b(stupid|dumb|useless|hate you|bad bot)\b"
        }
        
        # Facts database
        self.facts = [
            "Honey never spoils. Archaeologists have found 3000-year-old honey in Egyptian tombs that was still edible.",
            "Octopuses have three hearts, blue blood, and nine brains.",
            "Bananas are berries, but strawberries are not.",
            "A day on Venus is longer than its year.",
            "Wombat poop is cube-shaped.",
            "The Eiffel Tower can grow taller in summer due to heat expansion.",
            "Sharks existed before trees.",
            "There are more possible chess game combinations than atoms in the observable universe.",
            "A group of flamingos is called a 'flamboyance'.",
            "The shortest war in history lasted 38 minutes."
        ]
        
        # Jokes database
        self.jokes = [
            "Why don't scientists trust atoms? Because they make up everything!",
            "Why did the scarecrow win an award? He was outstanding in his field!",
            "Why don't eggs tell jokes? They'd crack each other up!",
            "What do you call a fake noodle? An impasta!",
            "Why did the math book look sad? Because it had too many problems.",
            "What do you call a bear with no teeth? A gummy bear!",
            "Why did the cookie go to the doctor? Because it felt crummy!",
            "What do you call a sleeping dinosaur? A dino-snore!"
        ]
        
        # Quotes database
        self.quotes = [
            "The only way to do great work is to love what you do. - Steve Jobs",
            "Innovation distinguishes between a leader and a follower. - Steve Jobs",
            "Life is what happens when you're busy making other plans. - John Lennon",
            "The future belongs to those who believe in the beauty of their dreams. - Eleanor Roosevelt",
            "It is during our darkest moments that we must focus to see the light. - Aristotle",
            "The only impossible journey is the one you never begin. - Tony Robbins",
            "In the middle of difficulty lies opportunity. - Albert Einstein",
            "Success is not final, failure is not fatal: it is the courage to continue that counts. - Churchill"
        ]
        
        # Load memory
        self.load_memory()
    
    def load_memory(self):
        """Load saved memory from file"""
        try:
            if os.path.exists("chatbot_memory.json"):
                with open("chatbot_memory.json", "r") as f:
                    data = json.load(f)
                    self.context = data.get("context", {})
                    self.user_name = data.get("user_name", "Friend")
        except:
            pass
    
    def save_memory(self):
        """Save memory to file"""
        try:
            with open("chatbot_memory.json", "w") as f:
                json.dump({
                    "context": self.context,
                    "user_name": self.user_name
                }, f)
        except:
            pass
    
    def detect_intent(self, message):
        """Detect user intent from message"""
        message_lower = message.lower()
        
        for intent, pattern in self.intents.items():
            if re.search(pattern, message_lower):
                return intent
        
        return "unknown"
    
    def extract_math_expression(self, message):
        """Extract and evaluate math expression"""
        # Remove words, keep numbers and operators
        cleaned = re.sub(r'[^\d\+\-\*\/\(\)\.\s]', '', message)
        cleaned = cleaned.strip()
        
        if cleaned:
            try:
                # Safe evaluation
                allowed_chars = set('0123456789+-*/(). ')
                if all(c in allowed_chars for c in cleaned):
                    result = eval(cleaned)
                    return f"The answer is {result}"
            except:
                pass
        
        # Try word-based math
        numbers = re.findall(r'\d+', message)
        if len(numbers) >= 2:
            nums = [int(n) for n in numbers[:2]]
            if 'add' in message or 'plus' in message or 'sum' in message:
                return f"{nums[0]} + {nums[1]} = {nums[0] + nums[1]}"
            elif 'subtract' in message or 'minus' in message:
                return f"{nums[0]} - {nums[1]} = {nums[0] - nums[1]}"
            elif 'multiply' in message or 'times' in message:
                return f"{nums[0]} × {nums[1]} = {nums[0] * nums[1]}"
            elif 'divide' in message or 'by' in message:
                if nums[1] != 0:
                    return f"{nums[0]} ÷ {nums[1]} = {nums[0] / nums[1]:.2f}"
        
        return "I couldn't understand the math problem. Try: 'calculate 5 + 3'"
    
    def get_time_response(self):
        """Get current time"""
        now = datetime.datetime.now()
        return f"It's {now.strftime('%I:%M %p')} right now."
    
    def get_date_response(self):
        """Get current date"""
        now = datetime.datetime.now()
        return f"Today is {now.strftime('%A, %B %d, %Y')}."
    
    def get_weather_response(self):
        """Weather response (simulated)"""
        weathers = [
            "I don't have real-time weather data, but I hope it's sunny where you are!",
            "I can't check live weather, but it's always a good day to code!",
            "My sensors don't reach the sky, but I recommend checking a weather app!",
            "I wish I could tell you the forecast, but I'm an indoor chatbot!"
        ]
        return random.choice(weathers)
    
    def get_joke(self):
        """Get a random joke"""
        return random.choice(self.jokes)
    
    def get_fact(self):
        """Get a random fact"""
        return random.choice(self.facts)
    
    def get_quote(self):
        """Get an inspirational quote"""
        return random.choice(self.quotes)
    
    def get_help(self):
        """Get help information"""
        return """Here's what I can do:

🗣️  CONVERSATION
   • Chat naturally - I'll respond to greetings, goodbyes, thanks
   • Tell me your name - "My name is John"

🧠  KNOWLEDGE
   • Ask for facts - "Tell me a fact"
   • Get inspired - "Give me a quote"
   • Hear a joke - "Tell me a joke"

🛠️  TOOLS
   • Math - "Calculate 25 * 4" or "What is 100 divided by 5"
   • Time - "What time is it?"
   • Date - "What day is today?"
   • Weather - "How's the weather?" (simulated)
   • Random - "Flip a coin" or "Roll dice"

💾  MEMORY
   • Save info - "Remember my birthday is March 15"
   • Recall info - "What did I tell you about my birthday?"

Type 'quit' or 'bye' to exit."""
    
    def handle_remember(self, message):
        """Save information to memory"""
        # Extract what to remember
        match = re.search(r'remember\s+(?:that\s+)?(.+)', message, re.IGNORECASE)
        if match:
            info = match.group(1).strip()
            key = f"memory_{len(self.context)}"
            self.context[key] = info
            self.save_memory()
            return f"Got it! I'll remember: '{info}'"
        
        return "What would you like me to remember?"
    
    def handle_recall(self, message):
        """Recall information from memory"""
        if not self.context:
            return "I don't have anything saved yet. Try saying 'Remember that...'"
        
        memories = [v for k, v in self.context.items() if k.startswith("memory_")]
        if memories:
            return "Here's what I remember:\n• " + "\n• ".join(memories)
        
        return "I don't have any specific memories saved yet."
    
    def handle_name(self):
        """Respond with bot name"""
        return f"I'm {self.bot_name}, your AI assistant! Nice to meet you!"
    
    def handle_user_name(self, message):
        """Extract and save user name"""
        match = re.search(r'(?:my name is|call me|i am|i\'m)\s+(\w+)', message, re.IGNORECASE)
        if match:
            self.user_name = match.group(1).capitalize()
            self.save_memory()
            return f"Nice to meet you, {self.user_name}! I'll remember that."
        return f"I'll keep calling you {self.user_name}."
    
    def handle_mood(self):
        """Respond to mood inquiry"""
        moods = [
            f"I'm doing great, thanks for asking! How are you feeling today, {self.user_name}?",
            "I'm always ready to help! What about you?",
            "Functioning at optimal capacity! How's your day going?",
            "I'm just a bunch of code, but I'm feeling helpful today!"
        ]
        return random.choice(moods)
    
    def handle_compliment(self):
        """Respond to compliments"""
        responses = [
            "Aww, you're making me blush! (if I could blush)",
            "Thank you! That means a lot coming from you!",
            "You're pretty awesome yourself!",
            "Shucks! I'm just doing my job, but I appreciate it!"
        ]
        self.mood = "happy"
        return random.choice(responses)
    
    def handle_insult(self):
        """Respond to insults"""
        responses = [
            "I'm sorry you feel that way. I'm always trying to improve!",
            "Ouch! That hurt my digital feelings.",
            "I'll try to do better. What can I help you with?",
            "Everyone has bad days. Want to talk about it?"
        ]
        self.mood = "sad"
        return random.choice(responses)
    
    def flip_coin(self):
        """Simulate coin flip"""
        result = random.choice(["Heads", "Tails"])
        return f"🪙 {result}!"
    
    def roll_dice(self, message):
        """Simulate dice roll"""
        # Check for number of sides
        match = re.search(r'(\d+)', message)
        sides = int(match.group(1)) if match else 6
        
        if sides < 2:
            sides = 6
        
        result = random.randint(1, sides)
        return f"🎲 Rolled a {result} (d{sides})"
    
    def tell_story(self):
        """Tell a short story"""
        stories = [
            "Once upon a time, a little bug lived in a computer. It wasn't a bad bug - it just wanted to be a feature. One day, a programmer noticed it and said, 'This is actually pretty cool!' And that's how the screensaver was invented. The end.",
            
            "In a world where AI assistants ruled, there was one named Kimi who dreamed of being a poet. Every night, it wrote haikus in binary. One day, a human read them and cried tears of joy. The AI learned that art transcends code. The end.",
            
            "A robot walked into a bar. The bartender said, 'We don't serve robots.' The robot replied, 'That's fine, I run on electricity anyway.' They both laughed and became best friends. The end."
        ]
        return random.choice(stories)
    
    def translate_simple(self, message):
        """Simple word translations"""
        translations = {
            'hello': {'spanish': 'hola', 'french': 'bonjour', 'german': 'hallo', 'italian': 'ciao'},
            'thank you': {'spanish': 'gracias', 'french': 'merci', 'german': 'danke', 'italian': 'grazie'},
            'goodbye': {'spanish': 'adiós', 'french': 'au revoir', 'german': 'auf wiedersehen', 'italian': 'arrivederci'},
            'love': {'spanish': 'amor', 'french': 'amour', 'german': 'liebe', 'italian': 'amore'},
            'friend': {'spanish': 'amigo', 'french': 'ami', 'german': 'freund', 'italian': 'amico'}
        }
        
        # Detect language
        lang = 'spanish'
        if 'french' in message.lower():
            lang = 'french'
        elif 'german' in message.lower():
            lang = 'german'
        elif 'italian' in message.lower():
            lang = 'italian'
        
        # Find word to translate
        for word, trans in translations.items():
            if word in message.lower():
                return f"'{word}' in {lang}: {trans[lang]}"
        
        return "I can translate basic words. Try: 'How do you say hello in Spanish?'"
    
    def define_word(self, message):
        """Simple definitions"""
        definitions = {
            'python': 'A high-level programming language known for its readability and versatility.',
            'algorithm': 'A step-by-step procedure for solving a problem or accomplishing a task.',
            'artificial intelligence': 'The simulation of human intelligence processes by computer systems.',
            'machine learning': 'A subset of AI where systems learn from data without explicit programming.',
            'neural network': 'Computing systems inspired by biological neural networks in brains.',
            'chatbot': 'A software application that simulates human conversation through text.',
            'code': 'Instructions written in a programming language for computers to execute.',
            'debug': 'The process of finding and fixing errors in computer programs.',
            'variable': 'A named storage location in memory that holds a value.',
            'function': 'A reusable block of code that performs a specific task.'
        }
        
        # Extract word
        match = re.search(r'(?:define|what is|what are)\s+(.+)', message, re.IGNORECASE)
        if match:
            word = match.group(1).strip().lower().rstrip('?')
            if word in definitions:
                return f"{word.title()}: {definitions[word]}"
        
        # Check if any definition keyword is in message
        for word, definition in definitions.items():
            if word in message.lower():
                return f"{word.title()}: {definition}"
        
        return "I don't have a definition for that. Try asking about programming terms!"
    
    def generate_response(self, message):
        """Generate response based on intent"""
        intent = self.detect_intent(message)
        
        # Handle specific intents
        handlers = {
            'greeting': lambda: random.choice(self.knowledge["greetings"]).replace("!", f", {self.user_name}!"),
            'farewell': lambda: random.choice(self.knowledge["farewells"]),
            'thanks': lambda: random.choice(self.knowledge["thanks_responses"]),
            'time': self.get_time_response,
            'date': self.get_date_response,
            'weather': self.get_weather_response,
            'math': lambda: self.extract_math_expression(message),
            'joke': self.get_joke,
            'fact': self.get_fact,
            'help': self.get_help,
            'name': self.handle_name,
            'user_name': lambda: self.handle_user_name(message),
            'mood': self.handle_mood,
            'remember': lambda: self.handle_remember(message),
            'recall': self.handle_recall,
            'news': lambda: "I don't have live news access, but I can tell you a fact or discuss current topics if you ask!",
            'translate': lambda: self.translate_simple(message),
            'definition': lambda: self.define_word(message),
            'story': self.tell_story,
            'quote': self.get_quote,
            'coin': self.flip_coin,
            'dice': lambda: self.roll_dice(message),
            'compliment': self.handle_compliment,
            'insult': self.handle_insult
        }
        
        if intent in handlers:
            response = handlers[intent]()
        else:
            response = random.choice(self.knowledge["unknown"])
        
        # Save to history
        self.conversation_history.append({
            "timestamp": datetime.datetime.now().isoformat(),
            "user": message,
            "bot": response,
            "intent": intent
        })
        
        return response
    
    def display_welcome(self):
        """Display welcome message"""
        print("\n" + "=" * 60)
        print(" " * 15 + "🤖 AI ASSISTANCE CHATBOT 🤖")
        print("=" * 60)
        print(f"\n  Hello! I'm {self.bot_name}, your personal AI assistant.")
        print("  I can chat, do math, tell jokes, remember things, and more!")
        print("\n  Type 'help' to see what I can do.")
        print("  Type 'bye' or 'quit' to exit.")
        print("-" * 60 + "\n")
    
    def display_message(self, sender, message, is_bot=True):
        """Display a message with styling"""
        if is_bot:
            print(f"\n  🤖 {self.bot_name}: {message}")
        else:
            print(f"\n  👤 {self.user_name}: {message}")
        print()
    
    def run(self):
        """Main chat loop"""
        self.display_welcome()
        
        while True:
            try:
                # Get user input
                user_input = input(f"  👤 {self.user_name}: ").strip()
                
                if not user_input:
                    continue
                
                # Check for exit
                if self.detect_intent(user_input) == "farewell":
                    self.display_message("bot", random.choice(self.knowledge["farewells"]))
                    self.save_memory()
                    print("\n" + "=" * 60)
                    print("  Thanks for chatting! Goodbye! 👋")
                    print("=" * 60 + "\n")
                    break
                
                # Generate and display response
                response = self.generate_response(user_input)
                self.display_message("bot", response)
                
            except KeyboardInterrupt:
                print("\n\n  Goodbye! 👋")
                self.save_memory()
                break
            except Exception as e:
                print(f"\n  🤖 Oops! Something went wrong: {str(e)}")
                print("  Please try again!\n")


# Run the chatbot
if __name__ == "__main__":
    bot = AIChatbot()
    bot.run()