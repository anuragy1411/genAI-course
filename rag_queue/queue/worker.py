from dotenv import load_dotenv
from langchain_qdrant import QdrantVectorStore
from langchain_openai import OpenAIEmbeddings
from openai import OpenAI

load_dotenv()

client = OpenAI()

# Embedding model
embedding_model = OpenAIEmbeddings(
    model="text-embedding-3-large"
)

# Connect to existing Qdrant collection
vector_db = QdrantVectorStore.from_existing_collection(
    url="http://vector-db:6333",
    collection_name="learning_vectors",
    embedding=embedding_model
)


def process_query(query: str):

    print("Searching chunks:", query)

    # Step 1: Retrieve relevant chunks
    search_results = vector_db.similarity_search(
        query=query,
        k=4
    )

    # Step 2: Prepare context
    context = "\n\n".join([
        f"Page Content:\n{result.page_content}\n"
        f"Page Number: {result.metadata.get('page_label', 'Unknown')}\n"
        f"File Location: {result.metadata.get('source', 'Unknown')}"
        for result in search_results
    ])

    # Step 3: Create system prompt
    SYSTEM_PROMPT = f"""
You are a helpful AI assistant who answers the user's query
based on the available context retrieved from a PDF file.

Answer only using the provided context.

Also mention the relevant page number.

Context:
{context}
"""

    # Step 4: Generate answer
    chat_completions = client.chat.completions.create(
        model="gpt-4.1",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": query},
        ]
    )

    # Step 5: Extract answer
    answer = chat_completions.choices[0].message.content

    print("AI Answer:", answer)

    # Step 6: Return answer to RQ
    return answer