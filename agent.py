from google import genai
from dotenv import load_dotenv
import os

from tools import weather, save_note, show_notes, clear_notes

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)


class Agent:

    def run(self, user_input):

        text = user_input.lower()

        if "weather" in text:
            return weather()

        elif text.startswith("save note:"):

            note = user_input[10:].strip()

            return save_note(note)

        elif text == "show notes":

            return show_notes()

        elif text == "clear notes":

            return clear_notes()

        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=user_input
        )

        return response.text