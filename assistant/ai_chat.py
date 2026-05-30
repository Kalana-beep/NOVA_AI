import openai
import os

# Set your OpenAI API key as environment variable OPENAI_API_KEY
openai.api_key = os.getenv("OPENAI_API_KEY")

def ask_ai(prompt):
    if not openai.api_key:
        return "OpenAI API key not set. Please set the OPENAI_API_KEY environment variable."
    try:
        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "user", "content": prompt}],
            max_tokens=150,
            temperature=0.7
        )
        return response.choices[0].message.content.strip()
    except Exception as e:
        return f"AI error: {str(e)}"