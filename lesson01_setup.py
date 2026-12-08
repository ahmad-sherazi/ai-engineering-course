import os
from dotenv import load_dotenv

def say_hello(name: str) -> str:
    return f"Salam {name}! AI Engineer ka safar shuru." 

def load_api_key() -> str| None:
 load_dotenv()
 return os.getenv("GEMINI_API_KEY")

def load_model_name() -> str| None:
 load_dotenv()
 return os.getenv("MODEL_NAME")


def mask_key(key: str) -> str:
    return key[:4] + "*" * 6

def main():
    print(say_hello("Ahmad"))
    key = load_api_key()
    model = load_model_name()
    if key is None:
        print("API key nahi mili! .env file check karo.")
    else:
        print("API key mil gayi:", mask_key(key))
    if model is None:
        print("Model name nahi mili! .env file check karo.")
    else:
        print("Model name mil gayi:", model)

if __name__ == "__main__":
    main()