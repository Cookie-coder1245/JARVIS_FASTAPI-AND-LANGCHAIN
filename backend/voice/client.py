import requests


FASTAPI_URL = "http://127.0.0.1:8000/chat"


def send_to_jarvis(text, session_id):

    response = requests.post(
        FASTAPI_URL,
        json={
            "session_id": session_id,
            "message": text
        }
    )

    response.raise_for_status()

    return response.json()["response"]