import os
from google import genai
from google.genai import types
from dotenv import load_dotenv

# Load environment variables securely
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

# Initialize the Gemini client
client = genai.Client(api_key=api_key)

# 1. Define the first Tool: Calculate Rectangle Area
def calculate_rectangle_area(length: float, width: float) -> float:
    """Calculates the area of a rectangle given its length and width."""
    return length * width

# 2. Define the second Tool: Convert Kilometers to Meters
def kilometers_to_meters(kilometers: float) -> float:
    """Converts a distance from kilometers to meters."""
    return kilometers * 1000

# 3. Create a Chat session with system_instruction and tools
chat = client.chats.create(
    model='gemini-3.8-flash',
    config=types.GenerateContentConfig(
        system_instruction=(
            "You are a helpful, precise technical assistant. "
            "Always use the provided tools for math and unit conversions. "
            "Keep your answers clear and concise."
        ),
        tools=[calculate_rectangle_area, kilometers_to_meters],
        temperature=0.0,
    )
)

# 4. Test multi-turn conversation (one tool-based query, one general query)
prompts = [
    "How many meters are in 12.5 kilometers?",
    "Who are you and what can you do?"
]

for prompt in prompts:
    print(f"User Prompt: {prompt}\n")
    response = chat.send_message(prompt)
    print(f"Agent Response:\n{response.text}\n")
    print("-" * 40)