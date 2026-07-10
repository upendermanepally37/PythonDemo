import os
from dotenv import load_dotenv

from langchain_anthropic import ChatAnthropic
from langchain_core.prompts import PromptTemplate
from langchain_core.prompts.chat import ChatPromptTemplate
from langchain_core.prompts.few_shot import FewShotPromptTemplate

load_dotenv(override=True)

 
llmgw_api_key = os.getenv("LLMGW_API_KEY")
llmgw_base_url = os.getenv("LLMGW_BASE_URL", "https://llmgwext-wp.tekstac.com/")


template = PromptTemplate(
    input_variables=["topic", "style"],
    template="Explain {topic} in {style} style."
)

#template = PromptTemplate.from_template("Explain {topic} in {style} style.")

# Inspect what the prompt looks like BEFORE sending to LLM
filled = template.invoke({"topic": "AI", "style": "simple"})
print("Type :", type(filled).__name__)   # StringPromptValue
print("Value:", filled.text)             # the final string

# Create LLM
llm = ChatAnthropic(
    model="global.anthropic.claude-haiku-4-5-20251001-v1:0",
    temperature=0.3,
    anthropic_api_key=llmgw_api_key,
    base_url=llmgw_base_url,
)
 

# Chain prompt template with LLM and get response
chain = template | llm
response = chain.invoke({"topic": "AI", "style": "simple"})
print(response.content)


# Create ChatPromptTemplate

prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a {role}. Answer in {language}."),
    ("human",  "{question}"),
])

# Inspect what ChatPromptTemplate produces BEFORE sending to LLM
filled = prompt.invoke({
    "role": "helpful Python tutor",
    "language": "English",
    "question": "What is a list comprehension?"
})

print("Type:", type(filled).__name__)   # ChatPromptValue
print()
for msg in filled.messages:            # list of BaseMessage objects
    print(f"[{msg.type.upper()}] {msg.content}")


    # Chain with LLM
chain = prompt | llm
response = chain.invoke({
    "role": "Senior Architect",
    "language": "Spanish",
    "question": "Explain Prompt Template Types in Python"
})
print(response.content)


# Format for each example
example_fmt = PromptTemplate.from_template("Word: {word} Antonym: {antonym}")

examples = [
    {"word": "happy",  "antonym": "sad"},
    {"word": "fast",   "antonym": "slow"},
    {"word": "bright", "antonym": "dark"},
]

few_shot = FewShotPromptTemplate(
    examples=examples,
    example_prompt=example_fmt,
    suffix="""Word: {word}
Antonym:",   # actual question appended at the end
    input_variables=["word"]""",
)

# Inspect the full prompt BEFORE sending to LLM
filled = few_shot.invoke({"word": "cold"})
print("--- Full Prompt Sent to LLM ---")
print(filled.text)


chain = few_shot | llm
response = chain.invoke({'word':'cold'})
print(response.content)

