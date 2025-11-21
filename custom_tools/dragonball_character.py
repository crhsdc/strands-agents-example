from strands import tool
import requests

@tool
def dragonball_character_info(character_name: str) -> str:
    """
    Get information about a Dragon Ball character.
    
    Args:
        character_name (str): Name of the Dragon Ball character to search for
        
    Returns:
        str: Character information including name, race, gender, ki, and affiliation
    """
    try:
        response = requests.get(f"https://dragonball-api.com/api/characters?name={character_name}")
        if response.status_code == 200:
            data = response.json()
            if data and len(data) > 0:
                char = data[0]
                info = f"Name: {char.get('name', 'N/A')}\n"
                info += f"Race: {char.get('race', 'N/A')}\n"
                info += f"Gender: {char.get('gender', 'N/A')}\n"
                info += f"Ki: {char.get('ki', 'N/A')}\n"
                info += f"Max Ki: {char.get('maxKi', 'N/A')}\n"
                info += f"Affiliation: {char.get('affiliation', 'N/A')}"
                return info
            return f"No character found with name: {character_name}"
        return f"API request failed with status: {response.status_code}"
    except Exception as e:
        return f"Error fetching character info: {str(e)}"