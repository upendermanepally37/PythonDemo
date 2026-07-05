import os
from langchain_anthropic import ChatAnthropic
from dotenv import load_dotenv
load_dotenv(override=True)
llmgw_api_key = os.getenv("LLMGW_API_KEY")
llmgw_base_url = os.getenv("LLMGW_BASE_URL", "https://llmgwext-wp.tekstac.com/")
if not llmgw_api_key:
    raise ValueError("LLMGW_API_KEY not found. Add it to your .env file.") 
chat_model = ChatAnthropic(
    model="global.anthropic.claude-haiku-4-5-20251001-v1:0",
    temperature=0.3,
    anthropic_api_key=llmgw_api_key,
    base_url=llmgw_base_url,
)
print("=" * 55)
print("ENVIRONMENT STATUS")
print("=" * 55)
print(f"LLMGW_API_KEY  : {'✅ set' if llmgw_api_key else '❌ missing'}")
print(f"LLMGW_BASE_URL : {llmgw_base_url}")
print("✅ All imports ready")
print("=" * 55)
# Quick sanity check — confirm Claude responds
_test = chat_model.invoke("What is langchain?")
print(f"   Test call       : {_test.content.strip()}")



questions = [

    "What is LangChain?",

    "What is a Runnable in LangChain?",

    "What is Claude AI?",

]
 
responses =chat_model.batch(questions)
 
for q, r in zip(questions, responses):

    print(f"Q: {q}")

    print(f"A: {r.content[:200]}")

    print("-" * 60)
 