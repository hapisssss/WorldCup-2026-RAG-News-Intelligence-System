def build_rag_prompt(user_prompt, retrieved_df):

    context = "\n\n".join(retrieved_df['text'].tolist())

    rag_prompt = f"""
    CONTEXT:
    {context}

    QUESTION:
    {user_prompt}

    ANSWER:"""
    
    return rag_prompt
