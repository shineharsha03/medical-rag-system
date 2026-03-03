import os
from llama_index.core import SimpleDirectoryReader
from llama_index.core.node_parser import SemanticSplitterNodeParser
from llama_index.embeddings.openai import OpenAIEmbedding

# Make sure your API key is set in environment variables
if not os.getenv("OPENAI_API_KEY"):`n    raise EnvironmentError("Set OPENAI_API_KEY before running this script.")


data_dir = r"C:\Users\DELL\Desktop\medical-rag-system\data"

# Load data
reader = SimpleDirectoryReader(input_dir=data_dir)
documents = reader.load_data()

# Create embedding model instance (not class reference)
embed_model = OpenAIEmbedding()

# Semantic splitter
splitter = SemanticSplitterNodeParser(
    buffer_size=1,
    breakpoint_percentile_threshold=95,
    embed_model=embed_model,
)

print("Analyzing medical context...")
nodes = splitter.get_nodes_from_documents(documents)
print(f"Success. Created {len(nodes)} nodes.")
