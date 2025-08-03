import openai
import os
from dotenv import load_dotenv

load_dotenv()

openai.api_key = os.getenv("OPENAI_API_KEY")

def rewrite_resume_lines(lines: list[str], tone: str = "formal") -> list[str]:
    """
    Uses OpenAI to rewrite resume lines to sound more professional or friendly
    """
    rewritten = []
    for line in lines:
        if not line.strip():
            rewritten.append("")
            continue

        prompt = (
            f"Rewrite the following resume bullet point in a {tone} tone:\n\n"
            f"Original: {line.strip()}\n"
            f"Improved:"
        )

        try:
            response = openai.ChatCompletion.create(
                model="gpt-3.5-turbo",
                messages=[{"role": "user", "content": prompt}],
                temperature=0.7,
                max_tokens=100
            )
            improved = response['choices'][0]['message']['content'].strip()
            rewritten.append(improved)
        except Exception as e:
            rewritten.append(f"Error rewriting: {line.strip()} → {str(e)}")

    return rewritten
