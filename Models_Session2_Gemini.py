from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv


# Load API() key 
load_dotenv()

# Following is a Chat model not a embedding Model 
# Connect to Gemini

model=ChatGoogleGenerativeAI(
    model="gemini-3.8-flash",
    temperature=0.3
)

# Ask a question
prompt="Explain me about Java in 100 words."
## Static Prompting 

result=model.invoke(prompt)

## Print the answer

print(result.content)