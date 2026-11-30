
from dotenv import load_dotenv
from groq import Groq

# Load the API key from the .env file
load_dotenv()

# Connect to Groq
client = Groq()

# Send a simple question to the AI model
response = client.chat.completions.create(
    model="openai/gpt-oss-120b",
    messages=[
        {
            "role": "user",
            "content": "Explain business analytics in simple words."
        }
    ],
)

# Display the AI response
print(response.choices[0].message.content)
