
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

# Load API key from .env
load_dotenv()

# Connect to Gemini
model = ChatGoogleGenerativeAI(
    model="gemini-3.8-flash",
    temperature=0
)
## Static Prompting 

# Ask a question
result = model.invoke("What is the capital of Antartica?")

# Print the answer
print(result.content)
