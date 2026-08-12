import whisper
def transcribe_audio(audio_file):
    print("Loading Whisper model...")
    model = whisper.load_model("base")
    print("Transcribing...")
    result = model.transcribe(audio_file)
    text = result["text"]
    return text
