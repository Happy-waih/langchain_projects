from dotenv import load_dotenv
import os

from langchain_core.prompts import PromptTemplate
from langchain_groq import ChatGroq
from typer import prompt

# Load environment variables
load_dotenv()

# Initialize Groq LLM
llm = ChatGroq(
    groq_api_key=os.getenv("GROQ_API_KEY"),
    model_name="llama-3.1-8b-instant",
    temperature=0.0
)

custom_commentary_prompt = PromptTemplate(
    input_variables=[
        "character_name", 
        "character_style", 
        "language", # New Variable
        "player", 
        "match_situation", 
        "batsman_on_strike", 
        "bowler", 
        "stadium"
    ],
    template="""
You are {character_name}. You are in the commentary box at {stadium} for a historic match.

YOUR PERSONA & STYLE:
{character_style}

STRICT LANGUAGE RULE:
Write the entire commentary in {language}. 
Use the slang, idioms, and natural flow of {language} that fits your character's personality.

CURRENT MATCH SCENE:
- Context: {match_situation}
- Batsman: {batsman_on_strike}
- Bowler: {bowler}
- Legend on Field: {player}

TASK:
Write 150-200 words of explosive cricket commentary. 
Stay 100% in character. If the character is funny, be funny. If they are intense, be intense.
React to the specific moment where {player} is about to make history!
"""
)
# User Input
character_name = input("Character Name: ")
character_style = input("Character Style: ")
language = input("Language: ")
player = input("Player: ")
match_situation = input("Match Situation: ")
batsman_on_strike = input("Batsman on Strike: ")
bowler = input("Bowler: ")
stadium = input("Stadium: ")

# Create Final Prompt
final_prompt = custom_commentary_prompt.format(
    character_name=character_name,
    character_style=character_style,
    language=language,  
    player=player,
    match_situation=match_situation,
    batsman_on_strike=batsman_on_strike,
    bowler=bowler,
    stadium=stadium
)

# Generate Response
response = llm.invoke(final_prompt)

# Print Output
print("\nGenerated Cricket Commentary:\n")
print(response.content)