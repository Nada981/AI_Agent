import os
from google import genai
from google.genai import types
from dotenv import load_dotenv

# Load environment variables securely
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Missing GEMINI_API_KEY in .env file.")

# Initialize the Gemini client
client = genai.Client(api_key=api_key)

# Tool 1: Calculate Rectangle Area
def calculate_rectangle_area(length: float, width: float) -> float:
    """Calculates the area of a rectangle given its length and width."""
    if length < 0 or width < 0:
        raise ValueError("Length and width must be non-negative.")
    return length * width

# Tool 2: Convert Kilometers to Meters
def kilometers_to_meters(kilometers: float) -> float:
    """Converts a distance from kilometers to meters."""
    return kilometers * 1000

# Tool 3: Read Local Knowledge File (Simple RAG step)
def read_knowledge_base(filename: str) -> str:
    """Reads a local text file to answer questions based on project documentation."""
    allowed_files = {"notes.txt"}
    if filename not in allowed_files:
        return f"Access denied or file not found. Allowed files: {', '.join(allowed_files)}"
    try:
        with open(filename, "r", encoding="utf-8") as file:
            return file.read()
    except FileNotFoundError:
        return f"Error: {filename} does not exist."

# Create a Chat session with system_instruction and all tools
chat = client.chats.create(
    model='gemini-3.8-flash',
    config=types.GenerateContentConfig(
        system_instruction=(
            "You are a helpful, precise technical assistant. "
            "Always use the provided tools for math, unit conversions, and reading project notes. "
            "Keep your answers clear and concise."
        ),
        tools=[calculate_rectangle_area, kilometers_to_meters, read_knowledge_base],
        temperature=0.0,
    )
)

# Test multi-turn conversation
prompts = [
    "What is the tech stack mentioned in notes.txt?",
    "How many meters are in 3.2 kilometers?"
]

for prompt in prompts:
    print(f"User Prompt: {prompt}\n")
    try:
        response = chat.send_message(prompt)
        print(f"Agent Response:\n{response.text}\n")
    except Exception as e:
        print(f"Error while processing request: {e}\n")
    print("-" * 40)