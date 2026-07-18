from langchain_ollama import ChatOllama

llm = ChatOllama(
    model="qwen3:4b",
    temperature=0,
    num_predict=100,
)

response = llm.invoke("Say hello in one sentence.")

print("CONTENT:")
print(repr(response.content))