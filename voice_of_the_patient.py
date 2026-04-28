import logging
import speech_recognition as sr
from pydub import AudioSegment
from io import BytesIO

logging.basicConfig(level=logging.INFO, format='%(asctime)s-%(levelname)s-%(message)s')

def record_audio(filepath, timeout=20, phrase_time_limit=None):
    recognizer = sr.Recognizer()

    try:
        with sr.Microphone() as source:
            logging.info("Adjusting for ambient noise...")
            recognizer.adjust_for_ambient_noise(source, duration=1)
            logging.info("Start speaking now...")
            audio_data = recognizer.listen(source, timeout=timeout, phrase_time_limit=phrase_time_limit)
            logging.info("Recording complete.")

            wav_data = audio_data.get_wav_data()
            audio_segment = AudioSegment.from_wav(BytesIO(wav_data))
            audio_segment.export(filepath, format="mp3", bitrate="128k")
            logging.info(f"Audio saved to {filepath}")

    except Exception as e:
        logging.error(f"An error occurred: {e}")

audio_path = "patient_voice_test.mp3"
# record_audio(filepath=audio_path)

import os
from dotenv import load_dotenv
from openai import OpenAI
from groq import Groq
load_dotenv() 

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

model = "whisper-large-v3"

def transcribe_with_groq(model, audio_path, GROQ_API_KEY):

    # audio_path = "patient_voice_test.mp3"

    client = Groq(
    api_key=GROQ_API_KEY,
    )

    read_file = open(audio_path, "rb")
    transcription = client.audio.transcriptions.create(
        model=model,
        file=read_file,
        language="en"
    )

    return transcription.text



