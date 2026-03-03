import os
from llama_index.core import SimpleDirectoryReader

# 1. Get the absolute path to the folder where THIS script is saved
current_folder = os.path.dirname(os.path.abspath(__file__))

# 2. Join it with your 'data' folder name (NO DOT before data)
data_path = os.path.join(current_folder, "data")

print(f"📂 System is looking in: {data_path}")

# 3. Double-check if the folder actually exists before trying to load
if not os.path.exists(data_path):
    print(f"❌ ERROR: The folder '{data_path}' does not exist.")
    print("Please manually create a folder named 'data' in your project directory.")
else:
    # 4. Check if the folder is empty
    if not os.listdir(data_path):
        print(f"⚠️ The folder '{data_path}' is EMPTY. Move your PDF inside it!")
    else:
        print("🔍 Loading clinical documents...")
        reader = SimpleDirectoryReader(input_dir=data_path)
        documents = reader.load_data()
        print(f"✅ SUCCESS! Loaded {len(documents)} pages from your medical PDF.")