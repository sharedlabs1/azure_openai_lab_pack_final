from openai import OpenAI
from azure.identity import DefaultAzureCredential, get_bearer_token_provider
import os

token_provider = get_bearer_token_provider(
    DefaultAzureCredential(), "https://cognitiveservices.azure.com/.default"
)
endpoint = os.getenv("AZURE_OPENAI_ENDPOINT")
deployment = os.getenv("AZURE_OPENAI_DEPLOYMENT", "gpt-35-turbo")

client = OpenAI(base_url=f"{endpoint}/openai/v1/", api_key=token_provider)

r1 = client.responses.create(
    model=deployment,
    input="Explain what the Azure OpenAI Responses API is, in 2 sentences."
)
print("R1:", r1.output_text)

r2 = client.responses.create(
    model=deployment,
    input="Now, explain when I'd choose Responses API over Chat Completions."
)
print("R2:", r2.output_text)
