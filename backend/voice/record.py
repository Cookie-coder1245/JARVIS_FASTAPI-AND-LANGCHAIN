import time
import numpy as np
import sounddevice as sd
from scipy.io.wavfile import write



SAMPLE_RATE = 48000
CHUNK_DURATION = 0.1
SILENCE_THRESHOLD = 0.01
SILENCE_DURATION = 1.5
MAX_RECORDING_TIME = 15

MICROPHONE = 12


def record_voice():

    chunk_size = int(SAMPLE_RATE * CHUNK_DURATION)

    recorded_chunks = []

    speaking = False
    silence_time = 0

    start_time = time.time()

    print("Listening...")

    while True:

        audio_chunk = sd.rec(
            chunk_size,
            samplerate=SAMPLE_RATE,
            channels=1,
            dtype="float32",
            device=MICROPHONE
        )

        sd.wait()

        volume = np.sqrt(np.mean(audio_chunk ** 2))

        print("Volume:", volume)

        if volume > SILENCE_THRESHOLD:

            if not speaking:
                print("Speech detected...")
                speaking = True

            silence_time = 0

            recorded_chunks.append(audio_chunk)

        else:

            if speaking:

                recorded_chunks.append(audio_chunk)

                silence_time += CHUNK_DURATION

                if silence_time >= SILENCE_DURATION:
                    print("Silence detected. Recording finished.")
                    break

        if time.time() - start_time >= MAX_RECORDING_TIME:
            print("Maximum recording time reached.")
            break

    if not recorded_chunks:
        print("No speech detected.")
        return None

    audio = np.concatenate(recorded_chunks, axis=0)

    audio = (audio * 32767).astype(np.int16)

    write("voice.wav", SAMPLE_RATE, audio)

    print("Audio saved.")

    return "voice.wav"
