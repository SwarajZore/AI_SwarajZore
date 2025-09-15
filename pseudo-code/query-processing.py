def handle_query(user_input):
    # 1. Clean and normalize input
    processed_query = preprocess(user_input)
    
    # 2. Retrieve concept node from KG
    concept_node = kg.lookup(processed_query)
    
    # 3. Expand with related/prerequisite nodes
    context_nodes = kg.get_neighbors(concept_node)
    
    # 4. Perform vector search for relevant content chunks
    relevant_chunks = vector_db.search(processed_query, top_k=5)
    
    # 5. Combine results for AI content generation
    return combine(concept_node, context_nodes, relevant_chunks)
