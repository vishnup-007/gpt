from ollama import chat

MODEL_NAME = "tinyllama:latest"


def generate_response(messages):

    """ messages = [
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "Hello!"},
        {"role": "assistant", "content": "Hi there! How can I assist you today?"},
        {"role": "user", "content": "Can you tell me a joke?"}
    ] """
    

    response = chat(model=MODEL_NAME, messages=messages)
    return response.message.content