from openai import OpenAI
from azure.identity import DefaultAzureCredential, get_bearer_token_provider
import os, sys

token_provider = get_bearer_token_provider(
    DefaultAzureCredential(), "https://cognitiveservices.azure.com/.default"
)
endpoint = os.getenv("AZURE_OPENAI_ENDPOINT")
deployment = os.getenv("AZURE_OPENAI_DEPLOYMENT", "gpt-35-turbo")

client = OpenAI(base_url=f"{endpoint}/openai/v1/", api_key=token_provider)

stream = client.chat.completions.create(
    model=deployment,
    messages=[{"role":"user","content":"Explain streaming vs non‑streaming in 4 bullets."}],
    stream=True,
)

for chunk in stream:
    try:
        delta = chunk.choices[0].delta.content
        if delta:
            sys.stdout.write(delta)
            sys.stdout.flush()
    except Exception:
        pass
