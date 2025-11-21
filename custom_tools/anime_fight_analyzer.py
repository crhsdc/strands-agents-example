from strands import tool
import boto3
import json

@tool
def anime_fight_analyzer(fight_result: str) -> str:
    """
    Analyze an anime fight result for accuracy against manga/anime facts.
    
    Args:
        fight_result (str): The fight simulation result to analyze
        
    Returns:
        str: Analysis of the fight's accuracy and corrections
    """
    try:
        bedrock = boto3.client('bedrock-runtime', region_name='us-east-1')
        prompt = f"""Analyze this anime fight simulation for accuracy against manga and anime facts:

{fight_result}

Please evaluate:
1. Are the character abilities authentic to their source material?
2. Is the fight outcome realistic based on character power levels?
3. What corrections would make this more accurate?

Provide a brief analysis."""
        
        response = bedrock.invoke_model(
            modelId='us.anthropic.claude-3-5-haiku-20241022-v1:0',
            body=json.dumps({
                "anthropic_version": "bedrock-2023-05-31",
                "max_tokens": 300,
                "messages": [{"role": "user", "content": prompt}]
            })
        )
        
        result = json.loads(response['body'].read())
        analysis = result.get('content', [{}])[0].get('text', '')
        print(f"[LOG] Fight analysis completed successfully")
        return f"📊 ANIME FIGHT ACCURACY ANALYSIS 📊\n\n{analysis}"
        
    except Exception as e:
        print(f"[LOG] Fight analysis failed: {str(e)}")
        return f"❌ Analysis failed: Unable to connect to Bedrock for fight analysis. Error: {str(e)}"