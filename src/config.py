import os
from dotenv import load_dotenv


# Load environment variables from the project's .env file.
load_dotenv()


OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

if not OPENAI_API_KEY:
    raise RuntimeError(
        "OPENAI_API_KEY is not set. Add it to your .env file."
    )


TWILIO_VOICE = os.getenv("TWILIO_VOICE", "alice")
PORT = int(os.getenv("PORT", "5001"))
DEBUG = os.getenv("DEBUG", "true").lower() == "true"