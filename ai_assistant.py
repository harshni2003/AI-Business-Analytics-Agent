from groq import Groq
import os
from dotenv import load_dotenv

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)


def ask_business_question(question, business_data):

    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[
            {
                "role": "system",
                "content": (
                    "You are an AI business analytics assistant. "
                    "Answer business questions using the provided "
                    "business data. Give simple and useful insights."
                )
            },
            {
                "role": "user",
                "content": f"""
                Business Data:
                {business_data}

                Question:
                {question}
                """
            }
        ],
        temperature=0.3
    )

    return response.choices[0].message.content