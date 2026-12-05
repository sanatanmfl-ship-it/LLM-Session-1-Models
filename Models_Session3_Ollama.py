
# Import the Ollama integration for LangChain
from langchain_ollama import ChatOllama

# Step 1: Connect to the local model
model = ChatOllama(
    model="qwen2.5:3b",
    temperature=0.3
)

# Step 2: Ask a question
prompt = "Explain Data Science in simple terms with 3 real-world examples." 
## Static Prompting 

result = model.invoke(prompt)

# Step 3: Display the response
print(result.content)
