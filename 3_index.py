import os
from llama_index.core import (
    SimpleDirectoryReader,
    VectorStoreIndex,
    StorageContext,
    load_index_from_storage,
)
from llama_index.core.node_parser import SemanticSplitterNodeParser
from llama_index.embeddings.openai import OpenAIEmbedding

# Paths
data_path = r"C:\Users\DELL\Desktop\medical-rag-system\data"
persist_dir = r"C:\Users\DELL\Desktop\medical-rag-system\storage"
if not os.getenv("OPENAI_API_KEY"):`n    raise EnvironmentError("Set OPENAI_API_KEY before running this script.")

# Load documents
documents = SimpleDirectoryReader(data_path).load_data()

# Build embedding + semantic splitter
embed_model = OpenAIEmbedding()
splitter = SemanticSplitterNodeParser(buffer_size=1, embed_model=embed_model)
nodes = splitter.get_nodes_from_documents(documents)

# Create/load index
if not os.path.exists(persist_dir):
    print("🧠 Creating NEW index from documents...")
    index = VectorStoreIndex(nodes)  # build from semantic nodes
    index.storage_context.persist(persist_dir=persist_dir)
    print(f"✅ SUCCESS! Index created and saved to {persist_dir}")
else:
    print("📂 Loading EXISTING Index from storage (Fast & Free)...")
    storage_context = StorageContext.from_defaults(persist_dir=persist_dir)
    index = load_index_from_storage(storage_context)
    print("✅ SUCCESS! Index loaded.")

# Retrieval test
retriever = index.as_retriever(similarity_top_k=2)
results = retriever.retrieve("What are the dental recommendations for diabetes?")

print("\n--- AI Retrieval Test ---")
for i, node in enumerate(results):
    score = node.score if node.score is not None else 0.0
    print(f"Result {i + 1} (Score: {score:.4f}):")
    print(node.get_content()[:200] + "...\n")
