import panel as pn
from ollama import chat

from src.chatbot.config import MODEL_NAME


def get_completion(messages):
    response = chat(
        model=MODEL_NAME,
        messages=messages,  # this is the degree of randomness of the model's output
    )
    resp = response["message"]["content"]

    print("resp - ", resp)
    return resp
