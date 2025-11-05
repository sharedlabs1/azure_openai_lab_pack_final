from openai import OpenAI
from azure.identity import DefaultAzureCredential, get_bearer_token_provider
import os, argparse, base64

token_provider = get_bearer_token_provider(
    DefaultAzureCredential(), "https://cognitiveservices.azure.com/.default"
)
endpoint = os.getenv("AZURE_OPENAI_ENDPOINT")
image_deploy = os.getenv("AZURE_OPENAI_IMAGE_DEPLOYMENT", "dall-e-3")

client = OpenAI(base_url=f"{endpoint}/openai/v1/", api_key=token_provider)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--prompt", required=True)
    parser.add_argument("--out", default="generated.png")
    args = parser.parse_args()

    resp = client.images.generate(model=image_deploy, prompt=args.prompt)

    if hasattr(resp.data[0], "b64_json") and resp.data[0].b64_json:
        data = base64.b64decode(resp.data[0].b64_json)
        with open(args.out, "wb") as f:
            f.write(data)
        print("Saved:", args.out)
    elif hasattr(resp.data[0], "url") and resp.data[0].url:
        print("Image URL:", resp.data[0].url)
    else:
        print("Response:", resp)

if __name__ == "__main__":
    main()
