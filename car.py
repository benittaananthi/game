import turtle
import random
import time
import os

# Screen Setup - Nokia 3310 Resolution (84x48 scaled up)
SCALE = 8
SCREEN_WIDTH = 84 * SCALE
SCREEN_HEIGHT = 48 * SCALE
LANE_WIDTH = 14 * SCALE
NUM_LANES = 4
ROAD_LEFT = 8 * SCALE
ROAD_RIGHT = 64 * SCALE

# Colors - Nokia 3310 LCD Green Palette
BG_COLOR = "#c7d6c4"      # Light green background
DARK = "#1a1a1a"          # Dark pixels
LIGHT = "#4a6741"         # Light green
MID = "#2d5016"           # Medium green
ROAD = "#555555"          # Road gray
ROAD_LINE = "#888888"     # Lane markings
PLAYER_CAR = "#2d5016"    # Player car
ENEMY_CAR = "#8b0000"     # Enemy car (dark red)
COIN_COLOR = "#b8860b"    # Gold coin
TREE_COLOR = "#1a472a"    # Trees

class NokiaCarRace:
    def __init__(self):
        # Setup screen
        self.screen = turtle.Screen()
        self.screen.title("NOKIA 3310 - CAR RACE")
        self.screen.setup(SCREEN_WIDTH + 100, SCREEN_HEIGHT + 150)
        self.screen.bgcolor("#2d2d2d")  # Phone body color
        self.screen.tracer(0)
        
        # LCD Screen area
        self.lcd = turtle.Turtle()
        self.lcd.hideturtle()
        self.lcd.penup()
        self.lcd.speed(0)
        
        # Game state
        self.game_running = False
        self.game_paused = False
        self.score = 0
        self.coins = 0
        self.high_score = self.load_high_score()
        self.speed = 1.0
        self.frame_count = 0
        self.road_offset = 0
        
        # Player
        self.player_lane = 1
        self.player_x = SCREEN_WIDTH // 2
        self.player_y = SCREEN_HEIGHT - (12 * SCALE)
        
        # Objects
        self.enemy_cars = []
        self.coin_items = []
        self.road_lines = []
        self.trees = []
        self.particles = []
        
        # Initialize road lines
        for i in range(6):
            self.road_lines.append({"y": i * 10 * SCALE})
        
        # Initialize trees
        for i in range(8):
            self.trees.append({
                "x": random.choice([random.randint(0, 6*SCALE), 
                                   random.randint(68*SCALE, 82*SCALE)]),
                "y": i * 8 * SCALE,
                "type": random.randint(0, 2)
            })
        
        # UI turtles
        self.ui_turtle = turtle.Turtle()
        self.ui_turtle.hideturtle()
        self.ui_turtle.penup()
        
        # Score display
        self.score_turtle = turtle.Turtle()
        self.score_turtle.hideturtle()
        self.score_turtle.penup()
        
        # Menu overlay
        self.menu_turtle = turtle.Turtle()
        self.menu_turtle.hideturtle()
        self.menu_turtle.penup()
        
        # Bind keys
        self.screen.listen()
        self.screen.onkeypress(self.move_left, "Left")
        self.screen.onkeypress(self.move_right, "Right")
        self.screen.onkeypress(self.speed_up, "Up")
        self.screen.onkeypress(self.speed_down, "Down")
        self.screen.onkeypress(self.toggle_pause, "space")
        self.screen.onkeypress(self.start_game, "Return")
        
        # Draw phone frame
        self.draw_phone_frame()
        
        # Show main menu
        self.show_main_menu()
    
    def load_high_score(self):
        try:
            if os.path.exists("car_race_highscore.txt"):
                with open("car_race_highscore.txt", "r") as f:
                    return int(f.read().strip())
        except:
            pass
        return 0
    
    def save_high_score(self):
        with open("car_race_highscore.txt", "w") as f:
            f.write(str(self.high_score))
    
    def draw_phone_frame(self):
        frame = turtle.Turtle()
        frame.hideturtle()
        frame.penup()
        frame.speed(0)
        
        # Outer phone body
        frame.goto(-SCREEN_WIDTH//2 - 50, -SCREEN_HEIGHT//2 - 75)
        frame.pendown()
        frame.color("#3a3a3a")
        frame.begin_fill()
        for _ in range(2):
            frame.forward(SCREEN_WIDTH + 100)
            frame.left(90)
            frame.forward(SCREEN_HEIGHT + 150)
            frame.left(90)
        frame.end_fill()
        
        # LCD screen bezel
        frame.penup()
        frame.goto(-SCREEN_WIDTH//2 - 10, -SCREEN_HEIGHT//2 - 10)
        frame.pendown()
        frame.color("#1a1a1a")
        frame.begin_fill()
        for _ in range(2):
            frame.forward(SCREEN_WIDTH + 20)
            frame.left(90)
            frame.forward(SCREEN_HEIGHT + 20)
            frame.left(90)
        frame.end_fill()
        
        # Brand text
        frame.penup()
        frame.goto(0, SCREEN_HEIGHT//2 + 35)
        frame.color("#888")
        frame.write("NOKIA 3310", align="center", font=("Courier", 12, "bold"))
    
    def draw_pixel_rect(self, x, y, w, h, color):
        """Draw a pixelated rectangle"""
        self.lcd.goto(x - SCREEN_WIDTH//2, SCREEN_HEIGHT//2 - y)
        self.lcd.pendown()
        self.lcd.color(color)
        self.lcd.begin_fill()
        for _ in range(2):
            self.lcd.forward(w)
            self.lcd.right(90)
            self.lcd.forward(h)
            self.lcd.right(90)
        self.lcd.end_fill()
        self.lcd.penup()
    
    def draw_car(self, x, y, color, is_player=False):
        """Draw pixel car"""
        # Car body
        self.draw_pixel_rect(x, y + 2*SCALE, 6*SCALE, 4*SCALE, color)
        # Car top
        top_color = LIGHT if is_player else MID
        self.draw_pixel_rect(x + 1*SCALE, y, 4*SCALE, 2*SCALE, top_color)
        # Windows
        self.draw_pixel_rect(x + 2*SCALE, y + 1*SCALE, 2*SCALE, 1*SCALE, BG_COLOR)
        # Wheels
        self.draw_pixel_rect(x - 1*SCALE, y + 3*SCALE, 1*SCALE, 2*SCALE, DARK)
        self.draw_pixel_rect(x + 6*SCALE, y + 3*SCALE, 1*SCALE, 2*SCALE, DARK)
        
        if is_player:
            # Taillights
            self.draw_pixel_rect(x, y + 6*SCALE, 1*SCALE, 1*SCALE, "#ff6b6b")
            self.draw_pixel_rect(x + 5*SCALE, y + 6*SCALE, 1*SCALE, 1*SCALE, "#ff6b6b")
        else:
            # Headlights
            self.draw_pixel_rect(x + 1*SCALE, y + 1*SCALE, 1*SCALE, 1*SCALE, "#ffeb3b")
            self.draw_pixel_rect(x + 4*SCALE, y + 1*SCALE, 1*SCALE, 1*SCALE, "#ffeb3b")
    
    def draw_tree(self, x, y, tree_type):
        """Draw pixel tree"""
        colors = [TREE_COLOR, "#2d5016", "#1a472a"]
        c = colors[tree_type % 3]
        
        # Trunk
        self.draw_pixel_rect(x + 2*SCALE, y + 4*SCALE, 2*SCALE, 4*SCALE, "#4a3728")
        # Leaves
        self.draw_pixel_rect(x, y, 6*SCALE, 5*SCALE, c)
        self.draw_pixel_rect(x + 1*SCALE, y - 2*SCALE, 4*SCALE, 2*SCALE, c)
    
    def draw_coin(self, x, y):
        """Draw pixel coin"""
        self.draw_pixel_rect(x, y, 4*SCALE, 4*SCALE, COIN_COLOR)
        self.draw_pixel_rect(x + 1*SCALE, y + 1*SCALE, 2*SCALE, 2*SCALE, "#ffd700")
        # Shine
        self.draw_pixel_rect(x + 1*SCALE, y, 1*SCALE, 1*SCALE, "#fff")
    
    def draw_road(self):
        """Draw the road and surroundings"""
        # Grass/sides
        self.draw_pixel_rect(0, 0, ROAD_LEFT, SCREEN_HEIGHT, LIGHT)
        self.draw_pixel_rect(ROAD_RIGHT, 0, SCREEN_WIDTH - ROAD_RIGHT, SCREEN_HEIGHT, LIGHT)
        
        # Road
        self.draw_pixel_rect(ROAD_LEFT, 0, ROAD_RIGHT - ROAD_LEFT, SCREEN_HEIGHT, ROAD)
        
        # Road edges
        self.draw_pixel_rect(ROAD_LEFT - SCALE, 0, SCALE, SCREEN_HEIGHT, "#fff")
        self.draw_pixel_rect(ROAD_RIGHT, 0, SCALE, SCREEN_HEIGHT, "#fff")
        
        # Lane markings
        for line in self.road_lines:
            lane_width = (ROAD_RIGHT - ROAD_LEFT) / NUM_LANES
            for i in range(1, NUM_LANES):
                x = ROAD_LEFT + (i * lane_width)
                self.draw_pixel_rect(x - SCALE, line["y"], 2*SCALE, 4*SCALE, ROAD_LINE)
    
    def draw_particles(self):
        """Draw explosion/collection particles"""
        for p in self.particles[:]:
            self.draw_pixel_rect(p["x"], p["y"], SCALE, SCALE, p["color"])
            p["x"] += p["vx"]
            p["y"] += p["vy"]
            p["life"] -= 1
            if p["life"] <= 0:
                self.particles.remove(p)
    
    def create_particles(self, x, y, color):
        """Create particle effect"""
        for _ in range(6):
            self.particles.append({
                "x": x,
                "y": y,
                "vx": random.uniform(-2, 2),
                "vy": random.uniform(-2, 2),
                "life": 20,
                "color": color
            })
    
    def show_main_menu(self):
        """Display main menu"""
        self.lcd.clear()
        self.menu_turtle.clear()
        
        # Title
        self.menu_turtle.goto(0, 50)
        self.menu_turtle.color(DARK)
        self.menu_turtle.write("🏎️ CAR RACE", align="center", font=("Courier", 24, "bold"))
        
        self.menu_turtle.goto(0, 20)
        self.menu_turtle.color(LIGHT)
        self.menu_turtle.write("RETRO EDITION", align="center", font=("Courier", 12, "normal"))
        
        # Car icon
        self.menu_turtle.goto(0, -20)
        self.menu_turtle.write("🚗", align="center", font=("Arial", 40, "normal"))
        
        # Instructions
        self.menu_turtle.goto(0, -80)
        self.menu_turtle.color(DARK)
        self.menu_turtle.write("Press ENTER to Start", align="center", font=("Courier", 14, "bold"))
        
        self.menu_turtle.goto(0, -110)
        self.menu_turtle.write(f"High Score: {self.high_score}", align="center", font=("Courier", 12, "normal"))
        
        self.menu_turtle.goto(0, -150)
        self.menu_turtle.color("#555")
        self.menu_turtle.write("← → : Change Lanes", align="center", font=("Courier", 10, "normal"))
        self.menu_turtle.goto(0, -170)
        self.menu_turtle.write("↑ ↓ : Speed Control", align="center", font=("Courier", 10, "normal"))
        self.menu_turtle.goto(0, -190)
        self.menu_turtle.write("SPACE : Pause", align="center", font=("Courier", 10, "normal"))
    
    def show_game_over(self):
        """Display game over screen"""
        self.menu_turtle.clear()
        
        self.menu_turtle.goto(0, 50)
        self.menu_turtle.color("#8b0000")
        self.menu_turtle.write("💥 CRASHED!", align="center", font=("Courier", 24, "bold"))
        
        self.menu_turtle.goto(0, 0)
        self.menu_turtle.color(DARK)
        self.menu_turtle.write(f"{self.score}", align="center", font=("Courier", 36, "bold"))
        
        self.menu_turtle.goto(0, -40)
        self.menu_turtle.color("#555")
        self.menu_turtle.write("POINTS", align="center", font=("Courier", 12, "normal"))
        
        self.menu_turtle.goto(0, -80)
        self.menu_turtle.color(DARK)
        self.menu_turtle.write("Press ENTER to Retry", align="center", font=("Courier", 14, "bold"))
        
        self.menu_turtle.goto(0, -110)
        self.menu_turtle.write(f"High Score: {self.high_score}", align="center", font=("Courier", 12, "normal"))
    
    def show_pause_menu(self):
        """Display pause overlay"""
        self.menu_turtle.clear()
        self.menu_turtle.goto(0, 0)
        self.menu_turtle.color(DARK)
        self.menu_turtle.write("⏸️ PAUSED", align="center", font=("Courier", 24, "bold"))
        self.menu_turtle.goto(0, -40)
        self.menu_turtle.write("SPACE to Resume", align="center", font=("Courier", 12, "normal"))
    
    def hide_menu(self):
        """Hide menu overlay"""
        self.menu_turtle.clear()
    
    def start_game(self):
        """Start or restart the game"""
        if self.game_running and not self.game_paused:
            return
        
        # Reset game state
        self.score = 0
        self.coins = 0
        self.speed = 1.0
        self.frame_count = 0
        self.player_lane = 1
        self.player_x = ROAD_LEFT + (ROAD_RIGHT - ROAD_LEFT) / NUM_LANES * 1.5 - 3*SCALE
        self.player_y = SCREEN_HEIGHT - (12 * SCALE)
        
        self.enemy_cars = []
        self.coin_items = []
        self.particles = []
        
        self.game_running = True
        self.game_paused = False
        
        self.hide_menu()
        self.game_loop()
    
    def move_left(self):
        """Move player left"""
        if not self.game_running or self.game_paused:
            return
        if self.player_lane > 0:
            self.player_lane -= 1
            self.update_player_position()
    
    def move_right(self):
        """Move player right"""
        if not self.game_running or self.game_paused:
            return
        if self.player_lane < NUM_LANES - 1:
            self.player_lane += 1
            self.update_player_position()
    
    def update_player_position(self):
        """Update player X based on lane"""
        lane_width = (ROAD_RIGHT - ROAD_LEFT) / NUM_LANES
        self.player_x = ROAD_LEFT + (self.player_lane * lane_width) + (lane_width / 2) - 3*SCALE
    
    def speed_up(self):
        """Increase speed"""
        if not self.game_running or self.game_paused:
            return
        if self.speed < 3:
            self.speed += 0.5
    
    def speed_down(self):
        """Decrease speed"""
        if not self.game_running or self.game_paused:
            return
        if self.speed > 0.5:
            self.speed -= 0.5
    
    def toggle_pause(self):
        """Toggle pause state"""
        if not self.game_running:
            return
        self.game_paused = not self.game_paused
        if self.game_paused:
            self.show_pause_menu()
        else:
            self.hide_menu()
            self.game_loop()
    
    def spawn_enemy(self):
        """Spawn enemy car"""
        lane_width = (ROAD_RIGHT - ROAD_LEFT) / NUM_LANES
        lane = random.randint(0, NUM_LANES - 1)
        
        self.enemy_cars.append({
            "x": ROAD_LEFT + (lane * lane_width) + (lane_width / 2) - 3*SCALE,
            "y": -10*SCALE,
            "width": 6*SCALE,
            "height": 8*SCALE,
            "speed": 0.5 + random.random() * 0.5 + (self.speed * 0.3),
            "lane": lane
        })
    
    def spawn_coin(self):
        """Spawn collectible coin"""
        lane_width = (ROAD_RIGHT - ROAD_LEFT) / NUM_LANES
        lane = random.randint(0, NUM_LANES - 1)
        
        self.coin_items.append({
            "x": ROAD_LEFT + (lane * lane_width) + (lane_width / 2) - 2*SCALE,
            "y": -5*SCALE,
            "width": 4*SCALE,
            "height": 4*SCALE,
            "collected": False
        })
    
    def check_collision(self, rect1, rect2):
        """Check rectangle collision"""
        return (rect1["x"] < rect2["x"] + rect2["width"] and
                rect1["x"] + rect1["width"] > rect2["x"] and
                rect1["y"] < rect2["y"] + rect2["height"] and
                rect1["y"] + rect1["height"] > rect2["y"])
    
    def update_score_display(self):
        """Update score UI"""
        self.score_turtle.clear()
        self.score_turtle.goto(-SCREEN_WIDTH//2 + 20, -SCREEN_HEIGHT//2 - 45)
        self.score_turtle.color("#c7d6c4")
        self.score_turtle.write(f"🏁 {self.score}  💰 {self.coins}  🏆 {self.high_score}", 
                               font=("Courier", 12, "bold"))
    
    def game_over(self):
        """Handle game over"""
        self.game_running = False
        
        if self.score > self.high_score:
            self.high_score = self.score
            self.save_high_score()
        
        self.show_game_over()
    
    def update(self):
        """Update game logic"""
        self.frame_count += 1
        
        # Increase score based on speed
        if self.frame_count % 10 == 0:
            self.score += int(self.speed)
        
        # Increase speed gradually
        if self.frame_count % 600 == 0 and self.speed < 3:
            self.speed += 0.2
        
        # Move road lines
        for line in self.road_lines:
            line["y"] += self.speed * 2
            if line["y"] > SCREEN_HEIGHT:
                line["y"] = -5*SCALE
        
        # Move trees
        for tree in self.trees:
            tree["y"] += self.speed * 2
            if tree["y"] > SCREEN_HEIGHT + 10*SCALE:
                tree["y"] = -10*SCALE
                tree["x"] = random.choice([random.randint(0, 6*SCALE), 
                                          random.randint(68*SCALE, 82*SCALE)])
                tree["type"] = random.randint(0, 2)
        
        # Spawn enemies
        spawn_rate = max(30, 80 - int(self.speed * 10))
        if self.frame_count % spawn_rate == 0:
            self.spawn_enemy()
        
        # Spawn coins
        if self.frame_count % 150 == 0:
            self.spawn_coin()
        
        # Update enemies
        for enemy in self.enemy_cars[:]:
            enemy["y"] += enemy["speed"] + self.speed
            
            # Remove off-screen
            if enemy["y"] > SCREEN_HEIGHT + 10*SCALE:
                self.enemy_cars.remove(enemy)
                self.score += 5
            
            # Check collision with player
            player_rect = {"x": self.player_x, "y": self.player_y, 
                          "width": 6*SCALE, "height": 8*SCALE}
            if self.check_collision(player_rect, enemy):
                self.create_particles(self.player_x + 3*SCALE, self.player_y + 4*SCALE, ENEMY_CAR)
                self.game_over()
                return
        
        # Update coins
        for coin in self.coin_items[:]:
            coin["y"] += self.speed * 2
            
            # Remove off-screen
            if coin["y"] > SCREEN_HEIGHT + 5*SCALE:
                self.coin_items.remove(coin)
                continue
            
            # Check collection
            player_rect = {"x": self.player_x, "y": self.player_y, 
                          "width": 6*SCALE, "height": 8*SCALE}
            if not coin["collected"] and self.check_collision(player_rect, coin):
                coin["collected"] = True
                self.coins += 1
                self.score += 10
                self.create_particles(coin["x"] + 2*SCALE, coin["y"] + 2*SCALE, COIN_COLOR)
                self.coin_items.remove(coin)
        
        self.update_score_display()
    
    def draw(self):
        """Draw everything"""
        self.lcd.clear()
        
        # Draw trees (background)
        for tree in self.trees:
            self.draw_tree(tree["x"], tree["y"], tree["type"])
        
        # Draw road
        self.draw_road()
        
        # Draw coins
        for coin in self.coin_items:
            self.draw_coin(coin["x"], coin["y"])
        
        # Draw enemies
        for enemy in self.enemy_cars:
            self.draw_car(enemy["x"], enemy["y"], ENEMY_CAR, False)
        
        # Draw player
        if self.game_running:
            self.draw_car(self.player_x, self.player_y, PLAYER_CAR, True)
        
        # Draw particles
        self.draw_particles()
        
        # Draw speed indicator
        self.lcd.goto(-SCREEN_WIDTH//2 + 10, SCREEN_HEIGHT//2 - 20)
        self.lcd.color(DARK)
        self.lcd.write(f"SPD:{self.speed:.1f}", font=("Courier", 8, "normal"))
    
    def game_loop(self):
        """Main game loop"""
        if not self.game_running or self.game_paused:
            return
        
        self.update()
        self.draw()
        
        self.screen.update()
        self.screen.ontimer(self.game_loop, 50)  # 20 FPS for retro feel
    
    def run(self):
        """Start the game"""
        self.screen.mainloop()


# Start the game
if __name__ == "__main__":
    game = NokiaCarRace()
    game.run()