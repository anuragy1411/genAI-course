from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI()

text = "My name is anurag"

response = client.embeddings.create(
    model="text-embedding-3-small",
    input=text
)

embedding = response.data[0].embedding

print("Embedding vectors:", embedding)

print("Number of dimensions:", len(embedding))