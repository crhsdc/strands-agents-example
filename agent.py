from strands import Agent
from strands_tools import calculator, current_time
from custom_tools.letter_counter import letter_counter
from custom_tools.dragonball_character import dragonball_character_info
from custom_tools.anime_character import anime_character_search
from custom_tools.anime_fight_simulator import anime_fight_simulator
from custom_tools.anime_fight_analyzer import anime_fight_analyzer

# Create an agent with all available tools
agent = Agent(tools=[calculator, current_time, letter_counter, dragonball_character_info, anime_character_search, anime_fight_simulator, anime_fight_analyzer])

# Ask the agent a question that uses the available tools
message = """
I have 4 requests:

1. What is the time right now?
2. Calculate 3111696 / 74088
3. Tell me how many letter R's are in the word "strawberry" 🍓
4. Get information about Goku
"""
agent(message)

# Conversational experience with anime tools
print("\n" + "="*50)
print("🎌 ANIME BATTLE ARENA - Interactive Mode 🎌")
print("="*50)

while True:
    user_input = input("\n> Enter your anime request (or 'quit' to exit): ")
    
    if user_input.lower() in ['quit', 'exit', 'q']:
        print("👋 Sayonara! Thanks for using the Anime Battle Arena!")
        break
    
    if user_input.strip():
        try:
            agent(user_input)
        except KeyboardInterrupt:
            print("\n👋 Interrupted! Goodbye!")
            break
        except Exception as e:
            print(f"❌ Error: {e}")