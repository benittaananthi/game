import random
import time
import os
import json
from datetime import datetime

class SpaceColonyGame:
    def __init__(self):
        # Screen clearing for cross-platform
        self.clear = lambda: os.system('cls' if os.name == 'nt' else 'clear')
        
        # Game state
        self.running = True
        self.day = 1
        self.hour = 8  # Start at 8 AM
        
        # Colony resources
        self.resources = {
            'energy': 100,
            'food': 50,
            'water': 50,
            'minerals': 30,
            'oxygen': 100,
            'population': 5,
            'credits': 200
        }
        
        # Buildings
        self.buildings = {
            'solar_panel': 1,
            'greenhouse': 1,
            'water_extractor': 1,
            'mine': 0,
            'barracks': 0,
            'medical_bay': 0,
            'research_lab': 0,
            'shield_generator': 0,
            'radar': 0
        }
        
        # Colony stats
        self.morale = 75
        self.defense = 10
        self.research_points = 0
        self.planet_explored = 0
        
        # Events
        self.active_events = []
        self.discovered_planets = []
        
        # Alien threat level (0-100)
        self.threat_level = 10
        
        # Research unlocked
        self.unlocked_tech = ['basic_life_support']
        self.available_tech = {
            'advanced_mining': {'cost': 50, 'desc': 'Mines produce 2x minerals'},
            'hydroponics': {'cost': 40, 'desc': 'Greenhouses produce 2x food'},
            'laser_defense': {'cost': 80, 'desc': 'Defense +30, can attack aliens'},
            'warp_drive': {'cost': 150, 'desc': 'Explore distant planets'},
            'cloning': {'cost': 100, 'desc': 'Population can grow automatically'},
            'force_field': {'cost': 120, 'desc': 'Shield protects from meteor storms'},
            'alien_diplomacy': {'cost': 200, 'desc': 'Trade with peaceful aliens'}
        }
        
        # Crew members (each has skills)
        self.crew = [
            {'name': 'Commander Shepard', 'role': 'Commander', 'skill': 'leadership', 'health': 100, 'status': 'active'},
            {'name': 'Dr. Liara', 'role': 'Scientist', 'skill': 'research', 'health': 100, 'status': 'active'},
            {'name': 'Engineer Scott', 'role': 'Engineer', 'skill': 'engineering', 'health': 100, 'status': 'active'},
            {'name': 'Soldier Vega', 'role': 'Soldier', 'skill': 'combat', 'health': 100, 'status': 'active'},
            {'name': 'Medic Chakwas', 'role': 'Medic', 'skill': 'medical', 'health': 100, 'status': 'active'}
        ]
        
        # Missions
        self.active_missions = []
        self.completed_missions = []
        
        # Load save if exists
        self.load_game()
    
    def save_game(self):
        """Save game state to file"""
        save_data = {
            'day': self.day,
            'hour': self.hour,
            'resources': self.resources,
            'buildings': self.buildings,
            'morale': self.morale,
            'defense': self.defense,
            'research_points': self.research_points,
            'threat_level': self.threat_level,
            'unlocked_tech': self.unlocked_tech,
            'crew': self.crew,
            'discovered_planets': self.discovered_planets,
            'completed_missions': self.completed_missions
        }
        try:
            with open('space_colony_save.json', 'w') as f:
                json.dump(save_data, f)
            print("  💾 Game saved!")
        except:
            print("  ❌ Could not save game.")
    
    def load_game(self):
        """Load game state from file"""
        try:
            if os.path.exists('space_colony_save.json'):
                with open('space_colony_save.json', 'r') as f:
                    data = json.load(f)
                self.day = data.get('day', 1)
                self.hour = data.get('hour', 8)
                self.resources = data.get('resources', self.resources)
                self.buildings = data.get('buildings', self.buildings)
                self.morale = data.get('morale', 75)
                self.defense = data.get('defense', 10)
                self.research_points = data.get('research_points', 0)
                self.threat_level = data.get('threat_level', 10)
                self.unlocked_tech = data.get('unlocked_tech', ['basic_life_support'])
                self.crew = data.get('crew', self.crew)
                self.discovered_planets = data.get('discovered_planets', [])
                self.completed_missions = data.get('completed_missions', [])
                print("  📂 Saved game loaded!")
                time.sleep(1)
        except:
            pass
    
    def draw_header(self):
        """Draw game header"""
        print("=" * 70)
        print(f"  🚀 SPACE COLONY: NEW HORIZON  |  Day {self.day}  |  {self.hour:02d}:00")
        print("=" * 70)
    
    def draw_status(self):
        """Draw resource status bar"""
        print("\n  📊 RESOURCES:")
        print(f"  ⚡ Energy: {self.resources['energy']:3d}  🍖 Food: {self.resources['food']:3d}  💧 Water: {self.resources['water']:3d}")
        print(f"  ⛏️  Minerals: {self.resources['minerals']:3d}  🫁 Oxygen: {self.resources['oxygen']:3d}")
        print(f"  👥 Population: {self.resources['population']:2d}  💰 Credits: {self.resources['credits']:4d}")
        print(f"  😊 Morale: {self.morale}%  🛡️ Defense: {self.defense}  🔬 Research: {self.research_points}")
        print(f"  👽 Threat Level: {self.threat_level}%")
        print("-" * 70)
    
    def draw_colony(self):
        """ASCII art colony view"""
        print("\n  🏙️  COLONY VIEW:")
        
        # Generate dynamic ASCII based on buildings
        grid = [['·' for _ in range(12)] for _ in range(6)]
        
        # Place buildings
        building_chars = {
            'solar_panel': '☀',
            'greenhouse': '🌱',
            'water_extractor': '💧',
            'mine': '⛏',
            'barracks': '⚔',
            'medical_bay': '✚',
            'research_lab': '🔬',
            'shield_generator': '🛡',
            'radar': '📡'
        }
        
        positions = [(1,1), (1,4), (1,7), (1,10), (3,1), (3,4), (3,7), (3,10), (5,5)]
        pos_idx = 0
        
        for building, count in self.buildings.items():
            if count > 0 and pos_idx < len(positions):
                r, c = positions[pos_idx]
                grid[r][c] = building_chars.get(building, '?')
                pos_idx += 1
        
        # Draw grid
        for row in grid:
            print("      " + "  ".join(row))
        
        print("\n  Legend: ☀ Solar  🌱 Greenhouse  💧 Water  ⛏ Mine  ⚔ Barracks")
        print("          ✚ Medical  🔬 Lab  🛡 Shield  📡 Radar  · Empty")
        print("-" * 70)
    
    def draw_crew(self):
        """Show crew status"""
        print("\n  👨‍🚀 CREW:")
        for member in self.crew:
            status_icon = "🟢" if member['status'] == 'active' else "🔴" if member['status'] == 'injured' else "⚫"
            health_bar = "█" * (member['health'] // 10) + "░" * (10 - member['health'] // 10)
            print(f"  {status_icon} {member['name']:<20} | {member['role']:<12} | HP: [{health_bar}] {member['health']}%")
        print("-" * 70)
    
    def process_hour(self):
        """Process one hour of game time"""
        # Resource consumption
        food_consumed = self.resources['population'] * 2
        water_consumed = self.resources['population'] * 3
        oxygen_consumed = self.resources['population'] * 2
        
        self.resources['food'] -= food_consumed
        self.resources['water'] -= water_consumed
        self.resources['oxygen'] -= oxygen_consumed
        
        # Resource production from buildings
        energy_prod = self.buildings['solar_panel'] * 15
        food_prod = self.buildings['greenhouse'] * 10 * (2 if 'hydroponics' in self.unlocked_tech else 1)
        water_prod = self.buildings['water_extractor'] * 12
        mineral_prod = self.buildings['mine'] * 8 * (2 if 'advanced_mining' in self.unlocked_tech else 1)
        
        self.resources['energy'] = min(200, self.resources['energy'] + energy_prod)
        self.resources['food'] += food_prod
        self.resources['water'] += water_prod
        self.resources['minerals'] += mineral_prod
        
        # Energy consumption
        energy_used = sum(self.buildings.values()) * 3
        self.resources['energy'] -= energy_used
        
        # Check critical conditions
        if self.resources['food'] < 0:
            self.resources['food'] = 0
            self.morale -= 5
            self.resources['population'] -= 1
            print("  ⚠️  WARNING: Starvation! Population decreased!")
        
        if self.resources['water'] < 0:
            self.resources['water'] = 0
            self.morale -= 5
            self.resources['population'] -= 1
            print("  ⚠️  WARNING: Dehydration! Population decreased!")
        
        if self.resources['oxygen'] < 0:
            self.resources['oxygen'] = 0
            self.morale -= 10
            self.resources['population'] -= 2
            print("  ⚠️  CRITICAL: Oxygen depleted! Multiple casualties!")
        
        if self.resources['energy'] < 0:
            self.resources['energy'] = 0
            print("  ⚠️  WARNING: Energy depleted! Buildings offline!")
        
        # Morale effects
        if self.resources['food'] > 100 and self.resources['water'] > 100:
            self.morale = min(100, self.morale + 2)
        
        # Random events
        self.check_random_events()
        
        # Advance time
        self.hour += 1
        if self.hour >= 24:
            self.hour = 0
            self.day += 1
            self.threat_level = min(100, self.threat_level + random.randint(1, 5))
            print(f"\n  🌅 Day {self.day} begins...")
            
            # Population growth with cloning tech
            if 'cloning' in self.unlocked_tech and self.resources['food'] > 50:
                if random.random() < 0.3:
                    self.resources['population'] += 1
                    print("  🍼 New colonist born via cloning!")
    
    def check_random_events(self):
        """Check and trigger random events"""
        events = [
            {
                'name': 'Meteor Shower',
                'chance': 0.05,
                'effect': lambda: self.meteor_event()
            },
            {
                'name': 'Alien Scout',
                'chance': 0.03 + (self.threat_level / 1000),
                'effect': lambda: self.alien_event()
            },
            {
                'name': 'Solar Flare',
                'chance': 0.04,
                'effect': lambda: self.solar_flare_event()
            },
            {
                'name': 'Resource Cache',
                'chance': 0.06,
                'effect': lambda: self.cache_event()
            },
            {
                'name': 'Trade Ship',
                'chance': 0.05,
                'effect': lambda: self.trade_event()
            }
        ]
        
        for event in events:
            if random.random() < event['chance']:
                print(f"\n  🚨 EVENT: {event['name']}!")
                event['effect']()
                input("\n  Press Enter to continue...")
    
    def meteor_event(self):
        """Meteor shower event"""
        damage = random.randint(10, 30)
        if self.buildings['shield_generator'] > 0 and 'force_field' in self.unlocked_tech:
            damage = damage // 3
            print("  🛡️ Shield generator reduced damage!")
        
        self.defense -= damage
        self.resources['energy'] -= 20
        print(f"  💥 Colony took {damage} damage!")
        
        # Injure random crew
        if random.random() < 0.3:
            crew_member = random.choice(self.crew)
            crew_member['health'] -= random.randint(10, 25)
            crew_member['status'] = 'injured' if crew_member['health'] < 50 else 'active'
            print(f"  🩹 {crew_member['name']} was injured!")
    
    def alien_event(self):
        """Alien encounter"""
        print("\n  👽 Alien scout ship detected!")
        print(f"  Your defense: {self.defense}")
        
        if self.buildings['radar'] > 0:
            print("  📡 Radar gave early warning!")
        
        choice = input("\n  [A]ttack, [D]efend, or [H]ail? ").lower()
        
        if choice == 'a':
            if self.defense > 20 or 'laser_defense' in self.unlocked_tech:
                print("  💥 You repelled the aliens!")
                self.resources['credits'] += 50
                self.threat_level -= 5
            else:
                print("  ❌ Defense too weak! Colony damaged!")
                self.resources['population'] -= 1
                self.morale -= 10
        elif choice == 'd':
            damage = max(0, 15 - self.defense // 5)
            self.defense -= damage
            print(f"  🛡️ Took {damage} damage while defending.")
        elif choice == 'h':
            if 'alien_diplomacy' in self.unlocked_tech:
                print("  🤝 Peaceful contact established! Trade agreement formed!")
                self.resources['credits'] += 100
                self.threat_level -= 10
            else:
                print("  👽 Aliens ignored your hailing...")
                self.meteor_event()
    
    def solar_flare_event(self):
        """Solar flare boosts energy"""
        boost = self.buildings['solar_panel'] * 20
        self.resources['energy'] = min(200, self.resources['energy'] + boost)
        print(f"  ☀️ Solar flare! Energy +{boost}!")
        
        if self.buildings['shield_generator'] == 0:
            print("  ⚠️ Radiation warning! Crew health decreased.")
            for member in self.crew:
                member['health'] -= 5
    
    def cache_event(self):
        """Find resource cache"""
        resource = random.choice(['minerals', 'food', 'water', 'credits'])
        amount = random.randint(20, 50)
        self.resources[resource] += amount
        print(f"  📦 Found cache: +{amount} {resource}!")
    
    def trade_event(self):
        """Trade ship arrives"""
        print("\n  🚀 Trade ship arriving!")
        print("  Offers:")
        print("  1. Sell 20 minerals for 30 credits")
        print("  2. Buy 30 food for 25 credits")
        print("  3. Decline")
        
        choice = input("  Choose (1/2/3): ")
        if choice == '1' and self.resources['minerals'] >= 20:
            self.resources['minerals'] -= 20
            self.resources['credits'] += 30
            print("  ✅ Trade complete!")
        elif choice == '2' and self.resources['credits'] >= 25:
            self.resources['credits'] -= 25
            self.resources['food'] += 30
            print("  ✅ Trade complete!")
        else:
            print("  ❌ Trade cancelled.")
    
    def build_menu(self):
        """Building construction menu"""
        print("\n  🏗️  CONSTRUCTION MENU:")
        print("-" * 50)
        
        buildings = {
            'solar_panel': {'cost': {'minerals': 20, 'credits': 30}, 'desc': 'Generates energy'},
            'greenhouse': {'cost': {'minerals': 15, 'credits': 25}, 'desc': 'Produces food'},
            'water_extractor': {'cost': {'minerals': 15, 'credits': 20}, 'desc': 'Extracts water'},
            'mine': {'cost': {'minerals': 30, 'credits': 40}, 'desc': 'Mines minerals'},
            'barracks': {'cost': {'minerals': 25, 'credits': 50}, 'desc': 'Increases defense'},
            'medical_bay': {'cost': {'minerals': 20, 'credits': 45}, 'desc': 'Heals crew'},
            'research_lab': {'cost': {'minerals': 35, 'credits': 60}, 'desc': 'Generates research'},
            'shield_generator': {'cost': {'minerals': 40, 'credits': 80}, 'desc': 'Protects colony'},
            'radar': {'cost': {'minerals': 15, 'credits': 35}, 'desc': 'Early warning system'}
        }
        
        for i, (name, data) in enumerate(buildings.items(), 1):
            cost_str = ", ".join([f"{v} {k}" for k, v in data['cost'].items()])
            current = self.buildings[name]
            print(f"  {i}. {name.replace('_', ' ').title():<15} | Current: {current} | Cost: {cost_str}")
            print(f"     {data['desc']}")
        
        print("  0. Back to main menu")
        
        choice = input("\n  Build (number): ")
        if choice == '0':
            return
        
        try:
            idx = int(choice) - 1
            building_name = list(buildings.keys())[idx]
            cost = buildings[building_name]['cost']
            
            # Check resources
            can_build = all(self.resources.get(k, 0) >= v for k, v in cost.items())
            
            if can_build:
                for k, v in cost.items():
                    self.resources[k] -= v
                self.buildings[building_name] += 1
                
                # Apply immediate effects
                if building_name == 'barracks':
                    self.defense += 15
                
                print(f"  ✅ Built {building_name.replace('_', ' ').title()}!")
            else:
                print("  ❌ Not enough resources!")
        except (ValueError, IndexError):
            print("  ❌ Invalid choice.")
        
        input("\n  Press Enter to continue...")
    
    def research_menu(self):
        """Research and technology menu"""
        print("\n  🔬 RESEARCH MENU:")
        print("-" * 50)
        print(f"  Available Research Points: {self.research_points}")
        print(f"  Unlocked Tech: {', '.join(self.unlocked_tech)}")
        print("-" * 50)
        
        available = []
        for tech, data in self.available_tech.items():
            if tech not in self.unlocked_tech:
                available.append((tech, data))
                print(f"  {len(available)}. {tech.replace('_', ' ').title()}")
                print(f"     Cost: {data['cost']} RP | {data['desc']}")
        
        if not available:
            print("  🎉 All technologies researched!")
        
        print("  0. Back to main menu")
        
        choice = input("\n  Research (number): ")
        if choice == '0':
            return
        
        try:
            idx = int(choice) - 1
            tech_name, data = available[idx]
            
            if self.research_points >= data['cost']:
                self.research_points -= data['cost']
                self.unlocked_tech.append(tech_name)
                print(f"  ✅ Unlocked: {tech_name.replace('_', ' ').title()}!")
            else:
                print("  ❌ Not enough research points!")
        except (ValueError, IndexError):
            print("  ❌ Invalid choice.")
        
        input("\n  Press Enter to continue...")
    
    def explore_planet(self):
        """Explore surrounding area"""
        print("\n  🌍 PLANET EXPLORATION:")
        print("-" * 50)
        
        if self.resources['energy'] < 30:
            print("  ❌ Not enough energy for exploration!")
            input("\n  Press Enter to continue...")
            return
        
        self.resources['energy'] -= 30
        
        # Generate planet
        planet_types = ['Barren Rock', 'Ice World', 'Lush Forest', 'Desert', 'Ocean', 'Volcanic']
        planet = {
            'name': f"Planet-{random.randint(100, 999)}",
            'type': random.choice(planet_types),
            'resources': random.randint(10, 50),
            'danger': random.randint(1, 10),
            'explored': False
        }
        
        print(f"  🚀 Approaching {planet['name']}...")
        print(f"  Type: {planet['type']}")
        print(f"  Danger Level: {planet['danger']}/10")
        
        # Choose crew for mission
        print("\n  Available crew:")
        active_crew = [c for c in self.crew if c['status'] == 'active']
        for i, member in enumerate(active_crew, 1):
            print(f"  {i}. {member['name']} ({member['skill']})")
        
        crew_choice = input("\n  Send crew member (number, or 0 to cancel): ")
        if crew_choice == '0':
            self.resources['energy'] += 30  # Refund
            return
        
        try:
            crew_idx = int(crew_choice) - 1
            explorer = active_crew[crew_idx]
            
            print(f"\n  👨‍🚀 {explorer['name']} is exploring...")
            time.sleep(1)
            
            # Mission outcome
            success_chance = 0.7 + (explorer['skill'] == 'combat' and 0.1 or 0)
            success_chance -= planet['danger'] * 0.05
            
            if random.random() < success_chance:
                # Success!
                found_resources = {
                    'minerals': random.randint(10, planet['resources']),
                    'credits': random.randint(20, 60),
                    'research': random.randint(5, 15)
                }
                
                print(f"  ✅ Mission successful!")
                print(f"  Found: {found_resources['minerals']} minerals, {found_resources['credits']} credits")
                
                self.resources['minerals'] += found_resources['minerals']
                self.resources['credits'] += found_resources['credits']
                self.research_points += found_resources['research']
                
                planet['explored'] = True
                self.discovered_planets.append(planet)
                
                # Chance to find alien artifact
                if random.random() < 0.2:
                    print("  🏆 Discovered alien artifact! Research +20!")
                    self.research_points += 20
            else:
                # Failure
                damage = random.randint(10, 30)
                explorer['health'] -= damage
                if explorer['health'] <= 0:
                    explorer['health'] = 0
                    explorer['status'] = 'dead'
                    print(f"  💀 {explorer['name']} did not return...")
                else:
                    explorer['status'] = 'injured'
                    print(f"  ⚠️ {explorer['name']} was injured! (-{damage} HP)")
                    print("  Returned with minimal resources.")
        
        except (ValueError, IndexError):
            print("  ❌ Invalid choice.")
        
        input("\n  Press Enter to continue...")
    
    def heal_crew(self):
        """Use medical bay to heal crew"""
        if self.buildings['medical_bay'] == 0:
            print("\n  ❌ Build a Medical Bay first!")
            input("\n  Press Enter to continue...")
            return
        
        print("\n  🏥 MEDICAL BAY:")
        print("-" * 50)
        
        injured = [c for c in self.crew if c['health'] < 100]
        if not injured:
            print("  ✅ All crew are at full health!")
            input("\n  Press Enter to continue...")
            return
        
        for i, member in enumerate(injured, 1):
            print(f"  {i}. {member['name']} - HP: {member['health']}%")
        
        print("  0. Back")
        
        choice = input("\n  Heal (number): ")
        if choice == '0':
            return
        
        try:
            idx = int(choice) - 1
            member = injured[idx]
            
            heal_amount = 30
            member['health'] = min(100, member['health'] + heal_amount)
            member['status'] = 'active' if member['health'] > 50 else 'injured'
            
            print(f"  ✅ {member['name']} healed to {member['health']}%!")
        except (ValueError, IndexError):
            print("  ❌ Invalid choice.")
        
        input("\n  Press Enter to continue...")
    
    def show_missions(self):
        """Show and generate missions"""
        print("\n  📋 MISSIONS:")
        print("-" * 50)
        
        # Generate new mission if none active
        if not self.active_missions and random.random() < 0.5:
            missions = [
                {'desc': 'Collect 50 minerals', 'reward': 100, 'check': lambda: self.resources['minerals'] >= 50},
                {'desc': 'Reach population 10', 'reward': 150, 'check': lambda: self.resources['population'] >= 10},
                {'desc': 'Build 3 solar panels', 'reward': 80, 'check': lambda: self.buildings['solar_panel'] >= 3},
                {'desc': 'Research 3 technologies', 'reward': 200, 'check': lambda: len(self.unlocked_tech) >= 4},
                {'desc': 'Explore 2 planets', 'reward': 120, 'check': lambda: len(self.discovered_planets) >= 2}
            ]
            self.active_missions.append(random.choice(missions))
            print("  📢 New mission available!")
        
        if self.active_missions:
            for i, mission in enumerate(self.active_missions, 1):
                print(f"  {i}. {mission['desc']}")
                print(f"     Reward: {mission['reward']} credits")
                
                if mission['check']():
                    print("     ✅ COMPLETE! Claim reward?")
                    claim = input("     [Y/N]: ").lower()
                    if claim == 'y':
                        self.resources['credits'] += mission['reward']
                        self.completed_missions.append(mission)
                        self.active_missions.remove(mission)
                        print(f"     🎉 Reward claimed: {mission['reward']} credits!")
        else:
            print("  No active missions. Check back later!")
        
        input("\n  Press Enter to continue...")
    
    def main_menu(self):
        """Display main menu"""
        self.clear()
        self.draw_header()
        self.draw_status()
        self.draw_colony()
        self.draw_crew()
        
        print("\n  📋 MAIN MENU:")
        print("-" * 50)
        print("  [1] ⏭️  Advance Time (1 hour)")
        print("  [2] 🏗️  Build Structures")
        print("  [3] 🔬 Research Technology")
        print("  [4] 🌍 Explore Planet")
        print("  [5] 🏥 Heal Crew")
        print("  [6] 📋 Missions")
        print("  [7] 💾 Save Game")
        print("  [8] ℹ️  Help")
        print("  [0] 🚪 Quit")
        print("-" * 50)
        
        choice = input("  Choose action: ").strip()
        return choice
    
    def show_help(self):
        """Show game help"""
        print("""
  🎮 HOW TO PLAY:
  
  SURVIVE as long as possible managing your space colony!
  
  RESOURCES:
  • Energy powers buildings
  • Food & Water keep population alive
  • Minerals build structures
  • Credits trade with ships
  
  BUILDINGS:
  • Solar Panel - Energy production
  • Greenhouse - Food production
  • Mine - Mineral extraction
  • Barracks - Defense
  • Medical Bay - Heal crew
  • Research Lab - Unlock tech
  
  TIPS:
  • Balance resource production and consumption
  • Research technologies for bonuses
  • Explore planets for rare resources
  • Defend against alien threats
  • Keep morale high for efficiency
  
  WIN: Survive 30 days or unlock all tech!
  LOSE: All population dies!
        """)
        input("\n  Press Enter to continue...")
    
    def check_game_over(self):
        """Check win/lose conditions"""
        # Lose condition
        if self.resources['population'] <= 0:
            print("\n" + "=" * 70)
            print("  💀 GAME OVER")
            print("  Your colony has perished...")
            print(f"  You survived {self.day} days.")
            print("=" * 70)
            return True
        
        # Win condition 1: Survive 30 days
        if self.day >= 30:
            print("\n" + "=" * 70)
            print("  🎉 VICTORY!")
            print("  You've established a thriving colony!")
            print(f"  Final Score: {self.calculate_score()}")
            print("=" * 70)
            return True
        
        # Win condition 2: All tech researched
        if len(self.unlocked_tech) >= len(self.available_tech) + 1:
            print("\n" + "=" * 70)
            print("  🏆 TECHNOLOGICAL MASTERY!")
            print("  You've unlocked all technologies!")
            print(f"  Final Score: {self.calculate_score()}")
            print("=" * 70)
            return True
        
        return False
    
    def calculate_score(self):
        """Calculate final score"""
        score = (
            self.day * 100 +
            self.resources['population'] * 50 +
            self.resources['credits'] +
            len(self.unlocked_tech) * 200 +
            len(self.discovered_planets) * 100 +
            self.morale * 2
        )
        return score
    
    def run(self):
        """Main game loop"""
        while self.running:
            choice = self.main_menu()
            
            if choice == '1':
                self.process_hour()
                if self.check_game_over():
                    self.running = False
                    
            elif choice == '2':
                self.build_menu()
                
            elif choice == '3':
                self.research_menu()
                
            elif choice == '4':
                self.explore_planet()
                
            elif choice == '5':
                self.heal_crew()
                
            elif choice == '6':
                self.show_missions()
                
            elif choice == '7':
                self.save_game()
                input("\n  Press Enter to continue...")
                
            elif choice == '8':
                self.show_help()
                
            elif choice == '0':
                print("\n  👋 Thanks for playing!")
                self.save_game()
                self.running = False
                
            else:
                print("  ❌ Invalid choice!")
                time.sleep(0.5)


# Start the game
if __name__ == "__main__":
    game = SpaceColonyGame()
    game.run()