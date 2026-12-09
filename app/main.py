import gradio as gr
import requests
import os
from fastapi import FastAPI
from ollama import Client
from dotenv import load_dotenv
load_dotenv()
LOCAL_OLLAMA_ENDPOINT = "http://localhost:11434/api/generate"
MODEL_NAME = "qwen2.5-coder:7b" 

SYSTEM_PROMPT = "You are a helpful coding assistant. Give clear, correct code with short explanations."

def generate_text(prompt: str, model_name: str):
    if not prompt: return "Please enter a prompt."

    data = { "model": model_name,
            "system": SYSTEM_PROMPT,
            "prompt": prompt, 
            "stream": False, 
            "think": False,
            "options": {
                        "num_ctx":8192,
                        "num_predict":2048,
                        "temperature":0.1,
                        }} #This constructs the JSON payload
    response = requests.post(LOCAL_OLLAMA_ENDPOINT, json=data)
    response.raise_for_status()
    return response.json().get("response", "No response found.")


gui = gr.Interface(
    fn=generate_text,
    inputs=gr.Textbox(lines=5, label="Your Prompt", placeholder="Enter a starting phrase..."),
    outputs=gr.Textbox(label="Generated Text"),
    title="Ollama Universal LLM Client",
)
app = FastAPI(title="Ollama Universal API")
app = gr.mount_gradio_app(app, gui, path="/")




# uvicorn main:app --port 8000