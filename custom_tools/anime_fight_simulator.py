from strands import tool
import random
import boto3
import json

@tool
def anime_fight_simulator(character1: str, character2: str) -> str:
    """
    Simulate an epic anime fight between two characters using Bedrock Claude Haiku 3.5 for moves.
    
    Args:
        character1 (str): Name of the first fighter
        character2 (str): Name of the second fighter
        
    Returns:
        str: A comprehensive fight simulation with rounds, special moves, and outcome
    """
    
    def get_character_moves(character_name):
        """Get character moves using LLM request with anime fallbacks"""
        try:
            # Use AWS Bedrock with Claude Haiku 3.5
            bedrock = boto3.client('bedrock-runtime', region_name='us-east-1')
            prompt = f"List 5 signature attacks or abilities for the anime character {character_name}. Return only the move names, one per line."
            
            response = bedrock.invoke_model(
                modelId='us.anthropic.claude-3-5-haiku-20241022-v1:0',
                body=json.dumps({
                    "anthropic_version": "bedrock-2023-05-31",
                    "max_tokens": 100,
                    "messages": [{"role": "user", "content": prompt}]
                })
            )
            
            result = json.loads(response['body'].read())
            moves_text = result.get('content', [{}])[0].get('text', '')
            moves = [move.strip() for move in moves_text.split('\n') if move.strip()][:5]
            print(f"[LOG] Bedrock API returned moves for {character_name}: {moves}")
            if moves:
                return moves
        except Exception as e:
            print(f"[LOG] Bedrock API failed for {character_name}: {str(e)}")
        
        # Anime-inspired fallback moves
        anime_fallback_moves = [
            "Thousand Cuts", "Dragon Fist", "Phoenix Strike", "Lightning Blade", "Shadow Clone",
            "Spirit Bomb", "Energy Wave", "Burning Slash", "Ice Shard", "Wind Cutter",
            "Thunder Strike", "Flame Burst", "Dark Pulse", "Light Beam", "Void Slash"
        ]
        
        # Return character-named moves + random anime moves
        character_moves = [f"{character_name} Strike", f"Ultimate {character_name}", f"{character_name} Technique"]
        fallback_moves = character_moves + random.sample(anime_fallback_moves, 2)
        print(f"[LOG] Using fallback moves for {character_name}: {fallback_moves}")
        return fallback_moves
    
    environments = [
        "destroyed cityscape", "floating rocks in space", "volcanic crater",
        "frozen wasteland", "ancient temple ruins", "dimensional void"
    ]
    
    # Get character-specific moves using LLM knowledge
    char1_moves = get_character_moves(character1)
    char2_moves = get_character_moves(character2)
    
    # Generate fight scenario
    environment = random.choice(environments)
    rounds = random.randint(3, 5)
    
    fight_story = f"🥊 EPIC ANIME FIGHT SIMULATION 🥊\n"
    fight_story += f"Location: {environment.title()}\n"
    fight_story += f"Fighters: {character1} vs {character2}\n\n"
    fight_story += f"📋 DISCOVERED MOVES:\n"
    fight_story += f"{character1}: {', '.join(char1_moves)}\n"
    fight_story += f"{character2}: {', '.join(char2_moves)}\n\n"
    
    # Simulate rounds
    char1_wins = 0
    char2_wins = 0
    
    for round_num in range(1, rounds + 1):
        move1 = random.choice(char1_moves)
        move2 = random.choice(char2_moves)
        
        fight_story += f"Round {round_num}:\n"
        fight_story += f"• {character1} unleashes {move1}!\n"
        fight_story += f"• {character2} counters with {move2}!\n"
        
        # Determine round winner
        if random.choice([True, False]):
            fight_story += f"• {character1} gains the upper hand!\n"
            char1_wins += 1
        else:
            fight_story += f"• {character2} dominates this round!\n"
            char2_wins += 1
        
        fight_story += "\n"
    
    # Determine overall winner
    if char1_wins > char2_wins:
        winner = character1
        final_move = random.choice(char1_moves)
        fight_story += f"🏆 WINNER: {winner}!\n"
        fight_story += f"Final blow: {winner} delivers a devastating {final_move} for victory!"
    elif char2_wins > char1_wins:
        winner = character2
        final_move = random.choice(char2_moves)
        fight_story += f"🏆 WINNER: {winner}!\n"
        fight_story += f"Final blow: {winner} delivers a devastating {final_move} for victory!"
    else:
        fight_story += f"🤝 DRAW! Both fighters collapse from exhaustion in an epic stalemate!"
    
    return fight_story