from langchain_qdrant import QdrantVectorStore
from langchain_openai import OpenAIEmbeddings
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client=OpenAI()

#vector embeddings
embedding_model = OpenAIEmbeddings(
    model="text-embedding-3-large"
)

vector_db = QdrantVectorStore.from_existing_collection(
    url="http://vector-db:6333",
    collection_name="learning_vectors",
    embedding=embedding_model
)

#take user query
query = input("> ")


#Vector similarity search in db
search_results = vector_db.similarity_search(
    query=query,
    k=4
)

context = "\n\n".join([
    f"Page Content:\n{result.page_content}\n"
    f"Page Number: {result.metadata['page_label']}\n"
    f"File Location: {result.metadata['source']}"
    for result in search_results
])

# print("\n========== CONTEXT ==========\n")
# print(context)

SYSTEM_PROMPT = f"""
You are a helpful AI assistant who answers the user's query based on the
available context retrieved from a PDF file.

Answer only using the provided context.

Also mention the relevant page number so that the user can open that page
to learn more.

Context:

{context}
"""

# print("\n========== SYSTEM PROMPT ==========\n")
# print(SYSTEM_PROMPT)

chat_completions=client.chat.completions.create(
    model="gpt-4.1",
    messages=[
        {"role":"system","content":SYSTEM_PROMPT},
        {"role":"user","content":query},
    ]

)

print(f"🤖:{chat_completions.choices[0].message.content}")