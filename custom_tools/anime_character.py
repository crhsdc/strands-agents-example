from strands import tool
import requests

@tool
def anime_character_search(character_name: str) -> str:
    """
    Search for anime characters using the Jikan API.
    
    Args:
        character_name (str): Name of the anime character to search for
        
    Returns:
        str: Character information including name, anime appearances, and details
    """
    try:
        response = requests.get(f"https://api.jikan.moe/v4/characters?q={character_name}&limit=1")
        if response.status_code == 200:
            data = response.json()
            if data.get('data') and len(data['data']) > 0:
                char = data['data'][0]
                info = f"Name: {char.get('name', 'N/A')}\n"
                info += f"Name (Japanese): {char.get('name_kanji', 'N/A')}\n"
                info += f"About: {char.get('about', 'N/A')[:200]}...\n" if char.get('about') else "About: N/A\n"
                info += f"Favorites: {char.get('favorites', 'N/A')}\n"
                info += f"MyAnimeList URL: {char.get('url', 'N/A')}"
                return info
            return f"No character found with name: {character_name}"
        return f"API request failed with status: {response.status_code}"
    except Exception as e:
        return f"Error fetching character info: {str(e)}"