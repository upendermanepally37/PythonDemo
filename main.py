import os

import json

import requests

from dotenv import load_dotenv
 
# ─── Load environment variables from .env file ────────────────────────────────

load_dotenv(override=True)
 
# ─── Configuration ────────────────────────────────────────────────────────────

API_KEY = os.getenv("ANTHROPIC_API_KEY")
 
# Replace localhost:4000 with your actual LiteLLM proxy URL if it's hosted elsewhere

ENDPOINT = "https://llmgwext-wp.tekstac.com/v1/chat/completions"
 
# ─── Headers ──────────────────────────────────────────────────────────────────

headers = {

    "Authorization": f"Bearer {API_KEY}",

    "Content-Type": "application/json"

}
 
# ─── Request Body (Standard OpenAI format used by LiteLLM) ───────────────────

payload = {

    # Use the exact model name/alias defined in your LiteLLM config.yaml

    "model": "global.anthropic.claude-haiku-4-5-20251001-v1:0", 

    "max_tokens": 512,

    "temperature": 0.5,

    "messages": [

        {

            "role": "system",

            "content": "You are a GenAI faculty."

        },

        {

            "role": "user",

            "content": "Explain about GenAI"

        }

    ]

}
 
# ─── Send POST Request ─────────────────────────────────────────────────────────

response = requests.post(ENDPOINT, headers=headers, json=payload)
 
# ─── Display Response ──────────────────────────────────────────────────────────

print(f"Status Code : {response.status_code}")
 
try:

    response_json = response.json()

    print(f"Response    :\n{json.dumps(response_json, indent=2)}")

    # ─── Extract just the assistant's reply (OpenAI standard format parsing) ──

    if response.status_code == 200:

        reply = response_json["choices"][0]["message"]["content"]

        print(f"\nClaude says: {reply}")

except Exception as e:

    print(f"Failed to parse JSON response. Raw text: {response.text}")
 