from langchain_google_genai import GoogleGenerativeAIEmbeddings
from dotenv import load_dotenv

load_dotenv()

embedding = GoogleGenerativeAIEmbeddings(model = "gemini-embedding-001", dimensions=32)

documents = [
    "Delhi is the capital of India",
    "Paris is the capital of France",
    "Kolkata is the capital of West Bengal"
]

result = embedding.embed_documents(documents)

print(str(result))