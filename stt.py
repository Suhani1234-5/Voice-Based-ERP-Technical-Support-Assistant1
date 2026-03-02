from groq import Groq
import tempfile
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def transcribe_audio(audio_bytes):
    try:
        with tempfile.NamedTemporaryFile(
            delete=False,
            suffix=".wav"
        ) as tmp:
            tmp.write(audio_bytes)
            tmp_path = tmp.name

        with open(tmp_path, "rb") as audio_file:
            transcription = client.audio.transcriptions.create(
                model="whisper-large-v3-turbo",  # Groq ka fast whisper
                file=("audio.wav", audio_file),
                response_format="text"
            )

        os.unlink(tmp_path)
        return transcription

    except Exception as e:
        return f"Error in transcription: {str(e)}"