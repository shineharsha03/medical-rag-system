while True:
    user_query = input("\n👨‍⚕️ Your Question: ")
    if user_query.lower() == 'exit':
        break
    
    # NEW: Get the raw context chunks first
    nodes = index.as_retriever(similarity_top_k=2).retrieve(user_query)
    
    print("\n--- DEBUG: WHAT THE AI SEES ---")
    for i, node in enumerate(nodes):
        print(f"CHUNK {i+1}:")
        print(node.get_content()) # This will show you if the text is garbled
        print("-" * 20)

    response = chat_engine.chat(user_query)
    print(f"\n🤖 AI: {response}")