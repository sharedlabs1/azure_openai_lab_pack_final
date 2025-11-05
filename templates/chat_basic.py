from openai import OpenAI
from azure.identity import DefaultAzureCredential, get_bearer_token_provider
import os
import sys

# Import our cost tracker (optional but recommended for learning)
try:
    from cost_tracker import AzureOpenAICostTracker
    cost_tracker = AzureOpenAICostTracker()
    track_costs = True
    print("💰 Cost tracking enabled - monitoring your free credit usage")
except ImportError:
    track_costs = False
    print("ℹ️ Cost tracking not available - run from main directory to enable")

token_provider = get_bearer_token_provider(
    DefaultAzureCredential(), "https://cognitiveservices.azure.com/.default"
)
endpoint = os.getenv("AZURE_OPENAI_ENDPOINT")
deployment = os.getenv("AZURE_OPENAI_DEPLOYMENT", "chat-gpt4o-mini")

client = OpenAI(base_url=f"{endpoint}/openai/v1/", api_key=token_provider)

print(f"🤖 Using model: {deployment}")
print(f"🔗 Endpoint: {endpoint}")

resp = client.chat.completions.create(
    model=deployment,
    messages=[
        {"role": "system", "content": "You are concise."},
        {"role": "user", "content": "List 3 benefits of Azure OpenAI."}
    ],
    max_tokens=150  # Limit response length for cost control
)

# Track costs if available
if track_costs and hasattr(resp, 'usage'):
    cost = cost_tracker.log_chat_usage(
        model=deployment,
        prompt_tokens=resp.usage.prompt_tokens,
        completion_tokens=resp.usage.completion_tokens,
        description="Basic chat example"
    )
    remaining = cost_tracker.get_remaining_credit()
    print(f"\n💰 Cost: ${cost:.4f} | Remaining credit: ${remaining:.2f}")

print(f"\n🤖 Response:\n{resp.choices[0].message.content}")

if hasattr(resp, 'usage'):
    print(f"\n📊 Token usage: {resp.usage.total_tokens} tokens")
    print(f"   - Input: {resp.usage.prompt_tokens}")
    print(f"   - Output: {resp.usage.completion_tokens}")

print("\n✅ Basic chat example completed!")
