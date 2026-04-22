import os
import numpy as np
import openai
from openai.embeddings_utils import get_embedding
from database_utils import read_data, create_connection
import ast
from sklearn.metrics.pairwise import cosine_similarity
from dotenv import load_dotenv
load_dotenv()


def calculate_cosine_sim(prompt_embeddings, embeddings):
    similarity_scores = []
    for embedding in embeddings:
        vector1 = np.array(embedding).reshape(1, -1)
        vector2 = np.array(prompt_embeddings).reshape(1, -1)
        
        # Compute the cosine similarity.
        # This function returns a similarity matrix (2D array), but since we only compare 2 vectors, we can take the single value from it
        similarity = cosine_similarity(vector1, vector2)
        
        similarity_scores.append(similarity[0][0])
    return similarity_scores


def _fetch_context(prompt:str, api_key:str, user_id:str, threshold:int=0.9) -> str:
      
    openai.api_key = api_key
    prompt_embeddings = get_embedding(prompt, engine="text-embedding-ada-002")
    db_path = "users.db"
    db_conn, con_cur = create_connection(db_path)
    db_rows = read_data(db_conn, 'SELECT embeddings,content from users WHERE user_id = ? and accessible = TRUE', (user_id,))
    embeddings = []
    for row in db_rows:
        embeddings.append(ast.literal_eval(row[0]))

    sim_scores = calculate_cosine_sim(prompt_embeddings, embeddings)
    context = []
    for score, row in zip(sim_scores, db_rows):
        if score >= 0.7:
            context.append(row[1])
            print("{content} has similiarity score of greater than {threshold}, so using for context\n\n\n".format(content=row[1].replace('\n', ''), threshold=threshold))

        else:
            print("{content} has similiarity score of less than {threshold}, so skipping\n\n\n".format(content=row[1].replace('\n', ''), threshold=threshold))

    return context
    
# fetch_context("The Bat and the Weasels","USER_0")
  
