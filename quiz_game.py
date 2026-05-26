import random
import time

class QuizGame:
    def __init__(self):
        self.questions = []
        self.score = 0
        self.total_questions = 0
        self.streak = 0
        self.best_streak = 0
        self.player_name = ""
        self.difficulty = "medium"
        self.category = "all"
        
        # Pre-loaded question bank
        self.question_bank = {
            "science": [
                {"q": "What is the chemical symbol for gold?", "options": ["Au", "Ag", "Fe", "Cu"], "answer": "A", "difficulty": "easy"},
                {"q": "How many bones are in the adult human body?", "options": ["206", "250", "180", "300"], "answer": "A", "difficulty": "medium"},
                {"q": "What planet is known as the Red Planet?", "options": ["Venus", "Mars", "Jupiter", "Saturn"], "answer": "B", "difficulty": "easy"},
                {"q": "What is the speed of light (approx)?", "options": ["300,000 km/s", "150,000 km/s", "1,000,000 km/s", "100,000 km/s"], "answer": "A", "difficulty": "medium"},
                {"q": "Which gas makes up most of Earth's atmosphere?", "options": ["Oxygen", "Carbon Dioxide", "Nitrogen", "Hydrogen"], "answer": "C", "difficulty": "easy"},
                {"q": "What is the powerhouse of the cell?", "options": ["Nucleus", "Mitochondria", "Ribosome", "Chloroplast"], "answer": "B", "difficulty": "easy"},
                {"q": "What particle has a negative charge?", "options": ["Proton", "Neutron", "Electron", "Photon"], "answer": "C", "difficulty": "easy"},
                {"q": "What is the hardest natural substance on Earth?", "options": ["Gold", "Iron", "Diamond", "Quartz"], "answer": "C", "difficulty": "easy"},
                {"q": "What does DNA stand for?", "options": ["Dynamic Nucleic Acid", "Deoxyribonucleic Acid", "Double Nuclear Acid", "Dioxide Nucleic Acid"], "answer": "B", "difficulty": "medium"},
                {"q": "Which element has the atomic number 1?", "options": ["Helium", "Oxygen", "Carbon", "Hydrogen"], "answer": "D", "difficulty": "easy"},
            ],
            "geography": [
                {"q": "What is the capital of Japan?", "options": ["Seoul", "Beijing", "Tokyo", "Bangkok"], "answer": "C", "difficulty": "easy"},
                {"q": "Which is the largest ocean?", "options": ["Atlantic", "Indian", "Arctic", "Pacific"], "answer": "D", "difficulty": "easy"},
                {"q": "What is the smallest country in the world?", "options": ["Monaco", "Vatican City", "San Marino", "Liechtenstein"], "answer": "B", "difficulty": "medium"},
                {"q": "Which desert is the largest in the world?", "options": ["Sahara", "Arabian", "Gobi", "Antarctic"], "answer": "D", "difficulty": "hard"},
                {"q": "What river is the longest in the world?", "options": ["Amazon", "Nile", "Yangtze", "Mississippi"], "answer": "B", "difficulty": "medium"},
                {"q": "How many continents are there?", "options": ["5", "6", "7", "8"], "answer": "C", "difficulty": "easy"},
                {"q": "What is the tallest mountain in the world?", "options": ["K2", "Mount Everest", "Kilimanjaro", "Denali"], "answer": "B", "difficulty": "easy"},
                {"q": "Which country has the most natural lakes?", "options": ["USA", "Russia", "Canada", "Brazil"], "answer": "C", "difficulty": "hard"},
                {"q": "What is the capital of Australia?", "options": ["Sydney", "Melbourne", "Canberra", "Perth"], "answer": "C", "difficulty": "medium"},
                {"q": "Which African country has the most pyramids?", "options": ["Egypt", "Sudan", "Libya", "Ethiopia"], "answer": "B", "difficulty": "hard"},
            ],
            "history": [
                {"q": "In which year did World War II end?", "options": ["1943", "1944", "1945", "1946"], "answer": "C", "difficulty": "easy"},
                {"q": "Who was the first President of the United States?", "options": ["Thomas Jefferson", "George Washington", "John Adams", "Benjamin Franklin"], "answer": "B", "difficulty": "easy"},
                {"q": "When did the Berlin Wall fall?", "options": ["1987", "1988", "1989", "1990"], "answer": "C", "difficulty": "medium"},
                {"q": "Which empire built the Colosseum?", "options": ["Greek", "Roman", "Ottoman", "Byzantine"], "answer": "B", "difficulty": "easy"},
                {"q": "Who wrote the Declaration of Independence?", "options": ["George Washington", "John Adams", "Thomas Jefferson", "Alexander Hamilton"], "answer": "C", "difficulty": "medium"},
                {"q": "In which year did the Titanic sink?", "options": ["1910", "1911", "1912", "1913"], "answer": "C", "difficulty": "medium"},
                {"q": "Which civilization built Machu Picchu?", "options": ["Aztec", "Maya", "Inca", "Olmec"], "answer": "C", "difficulty": "medium"},
                {"q": "Who was the first human to travel into space?", "options": ["Neil Armstrong", "Buzz Aldrin", "Yuri Gagarin", "John Glenn"], "answer": "C", "difficulty": "medium"},
                {"q": "When was the Magna Carta signed?", "options": ["1215", "1315", "1415", "1515"], "answer": "A", "difficulty": "hard"},
                {"q": "Which war was fought between the North and South regions of the United States?", "options": ["Revolutionary War", "Civil War", "World War I", "War of 1812"], "answer": "B", "difficulty": "easy"},
            ],
            "technology": [
                {"q": "Who founded Microsoft?", "options": ["Steve Jobs", "Bill Gates", "Elon Musk", "Mark Zuckerberg"], "answer": "B", "difficulty": "easy"},
                {"q": "What does CPU stand for?", "options": ["Central Processing Unit", "Computer Personal Unit", "Central Program Utility", "Computer Processing Unit"], "answer": "A", "difficulty": "easy"},
                {"q": "What year was the first iPhone released?", "options": ["2005", "2006", "2007", "2008"], "answer": "C", "difficulty": "medium"},
                {"q": "What does HTML stand for?", "options": ["Hyper Text Markup Language", "High Tech Modern Language", "Hyper Transfer Markup Language", "Home Tool Markup Language"], "answer": "A", "difficulty": "easy"},
                {"q": "Which company owns Android?", "options": ["Apple", "Microsoft", "Google", "Samsung"], "answer": "C", "difficulty": "easy"},
                {"q": "What is the main function of RAM?", "options": ["Permanent storage", "Temporary storage", "Graphics processing", "Network connection"], "answer": "B", "difficulty": "medium"},
                {"q": "Who created the Python programming language?", "options": ["James Gosling", "Brendan Eich", "Guido van Rossum", "Dennis Ritchie"], "answer": "C", "difficulty": "medium"},
                {"q": "What does HTTP stand for?", "options": ["HyperText Transfer Protocol", "High Tech Transfer Process", "HyperText Transmission Protocol", "Home Tool Transfer Protocol"], "answer": "A", "difficulty": "easy"},
                {"q": "Which was the first computer virus?", "options": ["ILOVEYOU", "Melissa", "Creeper", "WannaCry"], "answer": "C", "difficulty": "hard"},
                {"q": "What is the binary representation of decimal 5?", "options": ["100", "101", "110", "111"], "answer": "B", "difficulty": "medium"},
            ],
            "sports": [
                {"q": "How many players are on a soccer team on the field?", "options": ["9", "10", "11", "12"], "answer": "C", "difficulty": "easy"},
                {"q": "Which country hosted the first modern Olympics?", "options": ["France", "USA", "Greece", "UK"], "answer": "C", "difficulty": "medium"},
                {"q": "What is the maximum score in a single frame of bowling?", "options": ["20", "30", "25", "15"], "answer": "B", "difficulty": "medium"},
                {"q": "How many Grand Slam tennis tournaments are there?", "options": ["3", "4", "5", "6"], "answer": "B", "difficulty": "easy"},
                {"q": "In which sport would you perform a slam dunk?", "options": ["Volleyball", "Tennis", "Basketball", "Football"], "answer": "C", "difficulty": "easy"},
                {"q": "What color are the goal posts in American football?", "options": ["Red", "Blue", "Yellow", "Green"], "answer": "C", "difficulty": "medium"},
                {"q": "How many Olympic rings are there?", "options": ["4", "5", "6", "7"], "answer": "B", "difficulty": "easy"},
                {"q": "Which sport uses a shuttlecock?", "options": ["Tennis", "Badminton", "Squash", "Table Tennis"], "answer": "B", "difficulty": "easy"},
                {"q": "How long is a marathon (approx)?", "options": ["21 km", "42 km", "50 km", "10 km"], "answer": "B", "difficulty": "medium"},
                {"q": "Which country won the first FIFA World Cup?", "options": ["Brazil", "Argentina", "Uruguay", "Italy"], "answer": "C", "difficulty": "hard"},
            ]
        }
        
        self.leaderboard = []
    
    def clear_screen(self):
        """Clear the terminal screen"""
        print("\n" * 50)
    
    def print_header(self, text):
        """Print a styled header"""
        print("=" * 60)
        print(f"  {text:^56}")
        print("=" * 60)
    
    def print_menu(self):
        """Display the main menu"""
        self.clear_screen()
        self.print_header("🎯 ULTIMATE QUIZ GAME 🎯")
        print("\n  1. 🎮  Start New Game")
        print("  2. 📊  View Leaderboard")
        print("  3. ⚙️   Settings")
        print("  4. ❓  How to Play")
        print("  5. 🚪  Exit")
        print("\n" + "=" * 60)
    
    def get_menu_choice(self):
        """Get and validate menu choice"""
        while True:
            choice = input("\n  Enter your choice (1-5): ").strip()
            if choice in ['1', '2', '3', '4', '5']:
                return choice
            print("  ❌ Invalid choice. Please enter 1-5.")
    
    def settings(self):
        """Configure game settings"""
        self.clear_screen()
        self.print_header("⚙️  SETTINGS")
        
        print(f"\n  Current Settings:")
        print(f"  • Player Name: {self.player_name or 'Not set'}")
        print(f"  • Difficulty: {self.difficulty.title()}")
        print(f"  • Category: {self.category.title()}")
        
        print("\n  1. Change Player Name")
        print("  2. Change Difficulty (Easy/Medium/Hard)")
        print("  3. Change Category")
        print("  4. Back to Main Menu")
        
        while True:
            choice = input("\n  Enter choice (1-4): ").strip()
            
            if choice == '1':
                self.player_name = input("  Enter your name: ").strip()
                print(f"  ✅ Name set to: {self.player_name}")
            elif choice == '2':
                diff = input("  Choose difficulty (easy/medium/hard): ").strip().lower()
                if diff in ['easy', 'medium', 'hard']:
                    self.difficulty = diff
                    print(f"  ✅ Difficulty set to: {diff.title()}")
                else:
                    print("  ❌ Invalid difficulty.")
            elif choice == '3':
                print("\n  Categories: science, geography, history, technology, sports, all")
                cat = input("  Choose category: ").strip().lower()
                if cat in ['science', 'geography', 'history', 'technology', 'sports', 'all']:
                    self.category = cat
                    print(f"  ✅ Category set to: {cat.title()}")
                else:
                    print("  ❌ Invalid category.")
            elif choice == '4':
                break
            else:
                print("  ❌ Invalid choice.")
        
        input("\n  Press Enter to continue...")
    
    def how_to_play(self):
        """Display game instructions"""
        self.clear_screen()
        self.print_header("❓ HOW TO PLAY")
        print("""
  📌 GAME RULES:
  
  • Answer multiple-choice questions by typing A, B, C, or D
  • Each correct answer gives you 10 base points
  • Answer quickly for BONUS points (time-based)
  • Build streaks for extra points!
  • Wrong answers reset your streak
  
  🏆 SCORING:
  • Base points: 10 per correct answer
  • Speed bonus: Up to 10 extra points (faster = more points)
  • Streak bonus: +5 points per streak level
  • Difficulty multiplier: Easy (1x), Medium (1.5x), Hard (2x)
  
  ⏱️  TIME LIMITS:
  • Easy: 20 seconds per question
  • Medium: 15 seconds per question
  • Hard: 10 seconds per question
  
  💡 TIPS:
  • Read carefully before answering
  • Trust your instincts for speed bonus
  • Build streaks for massive scores!
        """)
        input("\n  Press Enter to continue...")
    
    def select_questions(self):
        """Select questions based on category and difficulty"""
        all_questions = []
        
        # Get questions from selected category
        if self.category == "all":
            for cat_questions in self.question_bank.values():
                all_questions.extend(cat_questions)
        else:
            all_questions = self.question_bank.get(self.category, [])
        
        # Filter by difficulty (or include easier ones for variety)
        if self.difficulty == "easy":
            filtered = [q for q in all_questions if q['difficulty'] in ['easy']]
        elif self.difficulty == "medium":
            filtered = [q for q in all_questions if q['difficulty'] in ['easy', 'medium']]
        else:  # hard
            filtered = [q for q in all_questions if q['difficulty'] in ['medium', 'hard']]
        
        # Shuffle and select 10 questions
        random.shuffle(filtered)
        return filtered[:10]
    
    def get_time_limit(self):
        """Return time limit based on difficulty"""
        limits = {"easy": 20, "medium": 15, "hard": 10}
        return limits.get(self.difficulty, 15)
    
    def get_difficulty_multiplier(self):
        """Return score multiplier based on difficulty"""
        multipliers = {"easy": 1.0, "medium": 1.5, "hard": 2.0}
        return multipliers.get(self.difficulty, 1.0)
    
    def ask_question(self, question, question_num, total):
        """Present a single question and handle answer"""
        self.clear_screen()
        self.print_header(f"QUESTION {question_num} OF {total}")
        
        # Display stats
        print(f"  Score: {self.score}  |  Streak: {self.streak}  |  Best Streak: {self.best_streak}")
        print(f"  Difficulty: {question['difficulty'].title()}")
        print("-" * 60)
        
        # Display question
        print(f"\n  {question['q']}\n")
        
        # Display options
        options = ['A', 'B', 'C', 'D']
        for i, option in enumerate(question['options']):
            print(f"  {options[i]}. {option}")
        
        # Timer
        time_limit = self.get_time_limit()
        print(f"\n  ⏱️  Time limit: {time_limit} seconds")
        
        # Get answer with timer
        start_time = time.time()
        answer = input("\n  Your answer (A/B/C/D): ").strip().upper()
        elapsed = time.time() - start_time
        
        # Check time
        if elapsed > time_limit:
            print(f"\n  ⏰ TIME'S UP! You took {elapsed:.1f} seconds.")
            self.streak = 0
            return False
        
        # Validate answer
        if answer not in options:
            print(f"\n  ❌ Invalid answer '{answer}'. Correct answer was {question['answer']}.")
            self.streak = 0
            return False
        
        # Check correctness
        if answer == question['answer']:
            # Calculate points
            base_points = 10
            speed_bonus = max(0, int((1 - (elapsed / time_limit)) * 10))
            streak_bonus = self.streak * 5
            total_points = (base_points + speed_bonus + streak_bonus) * self.get_difficulty_multiplier()
            
            self.score += int(total_points)
            self.streak += 1
            if self.streak > self.best_streak:
                self.best_streak = self.streak
            
            print(f"\n  ✅ CORRECT! +{int(total_points)} points")
            print(f"     Base: {base_points} | Speed Bonus: {speed_bonus} | Streak Bonus: {streak_bonus}")
            print(f"     Time: {elapsed:.1f}s | Difficulty Multiplier: {self.get_difficulty_multiplier()}x")
            
            if self.streak >= 3:
                print(f"  🔥 STREAK x{self.streak}!")
            
            time.sleep(2)
            return True
        else:
            print(f"\n  ❌ WRONG! Correct answer was {question['answer']}.")
            self.streak = 0
            time.sleep(2)
            return False
    
    def show_results(self):
        """Display final results"""
        self.clear_screen()
        self.print_header("🎉 GAME OVER - RESULTS 🎉")
        
        accuracy = (self.score / (self.total_questions * 20)) * 100 if self.total_questions > 0 else 0
        
        print(f"""
  Player: {self.player_name or 'Anonymous'}
  ─────────────────────────────────────────
  Final Score: {self.score}
  Questions Answered: {self.total_questions}
  Best Streak: {self.best_streak}
  Difficulty: {self.difficulty.title()}
  Category: {self.category.title()}
  ─────────────────────────────────────────
        """)
        
        # Performance rating
        if self.score >= 200:
            print("  🏆 RATING: LEGENDARY! You're a quiz master!")
        elif self.score >= 150:
            print("  ⭐ RATING: Excellent! Great knowledge!")
        elif self.score >= 100:
            print("  👍 RATING: Good job! Keep learning!")
        elif self.score >= 50:
            print("  📚 RATING: Not bad! Room for improvement.")
        else:
            print("  💪 RATING: Keep practicing! You'll get better!")
        
        # Save to leaderboard
        self.leaderboard.append({
            'name': self.player_name or 'Anonymous',
            'score': self.score,
            'difficulty': self.difficulty,
            'category': self.category,
            'streak': self.best_streak
        })
        
        # Sort leaderboard by score
        self.leaderboard.sort(key=lambda x: x['score'], reverse=True)
        
        input("\n  Press Enter to continue...")
    
    def show_leaderboard(self):
        """Display top scores"""
        self.clear_screen()
        self.print_header("🏆 LEADERBOARD 🏆")
        
        if not self.leaderboard:
            print("\n  No games played yet!")
        else:
            print(f"\n  {'Rank':<<6}{'Player':<<20}{'Score':<<10}{'Difficulty':<<12}{'Streak':<<8}")
            print("  " + "-" * 56)
            
            for i, entry in enumerate(self.leaderboard[:10], 1):
                medal = "🥇" if i == 1 else "🥈" if i == 2 else "🥉" if i == 3 else "  "
                print(f"  {medal} {i:<4}{entry['name']:<20}{entry['score']:<10}{entry['difficulty'].title():<<12}{entry['streak']:<8}")
        
        input("\n  Press Enter to continue...")
    
    def play_game(self):
        """Main game loop"""
        # Setup player
        if not self.player_name:
            self.player_name = input("\n  Enter your name: ").strip()
        
        self.clear_screen()
        self.print_header("🎮 GAME SETUP")
        
        print(f"\n  Welcome, {self.player_name}!")
        print(f"  Difficulty: {self.difficulty.title()}")
        print(f"  Category: {self.category.title()}")
        
        # Quick setup or use settings
        change = input("\n  Change settings before starting? (y/n): ").strip().lower()
        if change == 'y':
            self.settings()
        
        # Select questions
        self.questions = self.select_questions()
        self.total_questions = len(self.questions)
        
        if self.total_questions == 0:
            print("\n  ❌ No questions available for this combination!")
            input("  Press Enter to continue...")
            return
        
        # Reset score
        self.score = 0
        self.streak = 0
        self.best_streak = 0
        
        print(f"\n  📋 {self.total_questions} questions loaded!")
        print("  Get ready...")
        time.sleep(2)
        
        # Ask questions
        correct_count = 0
        for i, question in enumerate(self.questions, 1):
            if self.ask_question(question, i, self.total_questions):
                correct_count += 1
        
        # Show results
        self.show_results()
    
    def run(self):
        """Main application loop"""
        while True:
            self.print_menu()
            choice = self.get_menu_choice()
            
            if choice == '1':
                self.play_game()
            elif choice == '2':
                self.show_leaderboard()
            elif choice == '3':
                self.settings()
            elif choice == '4':
                self.how_to_play()
            elif choice == '5':
                self.clear_screen()
                print("\n" * 10)
                self.print_header("THANKS FOR PLAYING! 👋")
                print(f"\n  Goodbye, {self.player_name or 'Player'}!")
                print("  Come back soon to test your knowledge!\n")
                break


# Start the game
if __name__ == "__main__":
    game = QuizGame()
    game.run()