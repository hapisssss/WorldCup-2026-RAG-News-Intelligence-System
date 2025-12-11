from .retriver import retriver_pipeline
from .prompt_builder import build_rag_prompt
from .generator import generator_pipeline


def rag_pipeline(user_prompt):
    
    # retrive similar document by input user
    document_news = retriver_pipeline(user_prompt)

    # build prompt format
    prompt = build_rag_prompt(user_prompt, document_news)

    # text generator (The Answer)
    answer =  generator_pipeline(prompt)

    return answer



    
