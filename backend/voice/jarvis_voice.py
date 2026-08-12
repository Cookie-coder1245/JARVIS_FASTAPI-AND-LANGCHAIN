
from voice.record import record_voice
from voice.whisper_stt import transcribe_audio
from voice.client import send_to_jarvis
from voice.tts import speak


SESSION_ID = "voice_user"


def run_jarvis():

    while True:

        # 1. Record voice
        audio_file = record_voice()

        if audio_file is None:
            continue

        # 2. Speech → Text
        text = transcribe_audio(audio_file)

        print("You:", text)

        if not text.strip():
            continue

        # 3. Exit command
        if text.lower().strip() in [
            "exit",
            "quit",
            "goodbye",
            "shutdown"
        ]:
            speak("Goodbye, sir.")
            break

        # 4. Send text to JARVIS
        response = send_to_jarvis(
            text,
            SESSION_ID
        )

        # 5. Display JARVIS response
        print("JARVIS:", response)

        # 6. Speak JARVIS response
        speak(response)


if __name__ == "__main__":
    run_jarvis()

