from openai import OpenAI
from azure.identity import DefaultAzureCredential, get_bearer_token_provider
import os, tiktoken

# Azure AD token provider for Cognitive Services scope
token_provider = get_bearer_token_provider(
    DefaultAzureCredential(), "https://cognitiveservices.azure.com/.default"
)

# Azure OpenAI endpoint (with /openai/v1/ base)
endpoint = os.getenv("AZURE_OPENAI_ENDPOINT")  # e.g., https://YOUR-RESOURCE.openai.azure.com

client = OpenAI(
    base_url=f"{endpoint}/openai/v1/",
    api_key=token_provider,
)

system_message = {"role": "system", "content": "You are a helpful assistant."}
max_response_tokens = 250
token_limit = 4096
conversation = [system_message]

def num_tokens_from_messages(messages, model="gpt-3.5-turbo-0613"):
    try:
        encoding = tiktoken.encoding_for_model(model)
    except KeyError:
        print("Warning: model not found. Using cl100k_base encoding.")
        encoding = tiktoken.get_encoding("cl100k_base")
    if model in {
        "gpt-3.5-turbo-0613",
        "gpt-3.5-turbo-16k-0613",
        "gpt-4-0314",
        "gpt-4-32k-0314",
        "gpt-4-0613",
        "gpt-4-32k-0613",
    }:
        tokens_per_message = 3
        tokens_per_name = 1
    elif model == "gpt-3.5-turbo-0301":
        tokens_per_message = 4
        tokens_per_name = -1
    elif "gpt-3.5-turbo" in model:
        print("Warning: gpt-3.5-turbo may update over time. Assuming -0613 rules.")
        return num_tokens_from_messages(messages, model="gpt-3.5-turbo-0613")
    elif "gpt-4" in model:
        print("Warning: gpt-4 may update over time. Assuming -0613 rules.")
        return num_tokens_from_messages(messages, model="gpt-4-0613")
    else:
        raise NotImplementedError(f"num_tokens_from_messages() not implemented for model {model}.")
    num_tokens = 0
    for message in messages:
        num_tokens += tokens_per_message
        for key, value in message.items():
            num_tokens += len(encoding.encode(value))
            if key == "name":
                num_tokens += tokens_per_name
    num_tokens += 3
    return num_tokens

deployment = os.getenv("AZURE_OPENAI_DEPLOYMENT", "gpt-35-turbo")  # <- your deployment name

while True:
    user_input = input("Q: ")
    conversation.append({"role": "user", "content": user_input})
    conv_history_tokens = num_tokens_from_messages(conversation)

    while conv_history_tokens + max_response_tokens >= token_limit:
        del conversation[1]  # drop oldest user message (keep system)
        conv_history_tokens = num_tokens_from_messages(conversation)

    response = client.chat.completions.create(
        model=deployment,  # deployment name, not raw model
        messages=conversation,
        temperature=0.7,
        max_tokens=max_response_tokens
    )

    answer = response.choices[0].message.content
    conversation.append({"role": "assistant", "content": answer})
    print("\n" + answer + "\n")
