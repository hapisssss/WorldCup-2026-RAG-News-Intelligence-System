import pandas as pd
from transformers import AutoTokenizer, AutoModel
import torch
import ast
from sklearn.metrics.pairwise import cosine_similarity



def retriver_pipeline(prompt):
    
    # Load news Embeddings Dataset
    news_embeddings = torch.load("Data/news_embeddings.pt")

    # Embedding the prompt
    tokenizer = AutoTokenizer.from_pretrained('BAAI/bge-large-zh-v1.5')
    model = AutoModel.from_pretrained('BAAI/bge-large-zh-v1.5')
    model.eval()
    # Tokenize sentences
    encoded_input = tokenizer(prompt, padding=True, truncation=True, return_tensors='pt')
    # Compute token embeddings
    with torch.no_grad():
        model_output = model(**encoded_input)
        # Perform pooling. In this case, cls pooling.
        prompt_embedding = model_output[0][:, 0]
    # normalize embeddings
    prompt_embedding = torch.nn.functional.normalize(prompt_embedding, p=2, dim=1)

    # calculate the cosine similarity scores
    similarity_scores = cosine_similarity(prompt_embedding, news_embeddings["embeddings"])
    similarity_scores_series = pd.Series(similarity_scores.flatten(), name='similarity_score')
    similarity_scores_series.head()

    # Retrive Top 3 news Document
    df_results = pd.DataFrame({
    "text": news_embeddings['texts'],
    "similarity": similarity_scores_series.values
    })

    df_results = df_results.sort_values(by="similarity", ascending=False).head(2)
    return df_results


# prompt = "When the World Cup 2026 start ?"
# retrive_document = retriver_pipeline(prompt)
# print(retrive_document)