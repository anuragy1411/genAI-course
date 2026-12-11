from dotenv import load_dotenv  
from langchain_community.document_loaders import PyPDFLoader 
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings

from langchain_qdrant import QdrantVectorStore

from pathlib import Path 

load_dotenv()

pdf_path=Path(__file__).parent / "nodejs.pdf"

# Loading
loader = PyPDFLoader(file_path=pdf_path)
docs = loader.load() #Read pdf file

#Chunking
#docs[0].split("\n\n")
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000, chunk_overlap=400)

split_docs = text_splitter.split_documents(docs)  


# Vector Embeddings
embedding_model=OpenAIEmbeddings(
    model="text-embedding-3-large"
)

# cdUsing {embedding_models} create embeddings of {split-docs} and strore in DB

vector_store =QdrantVectorStore.from_documents(
    documents=split_docs,
    url="http://vector-db:6333",
    collection_name="learning_vectors",
    embedding=embedding_model
)

print("Indexing of document done...")