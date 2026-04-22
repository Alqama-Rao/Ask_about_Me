import os
import sqlite3
# from typing import Tuple, List
from database_utils import create_connection, insert_data, create_user_table
import openai
from openai.embeddings_utils import get_embedding
from dotenv import load_dotenv
import streamlit as st

load_dotenv()
openai.api_key = st.secrets["OPENAI_API_KEY"]


# Define the function to read all files from the ''People folder
def process_People_folder(conn: sqlite3.Connection, People_dir: str):
    for root, dirs, files in os.walk(People_dir):
        # Assume the folder structure has 'ACCESSIBLE' or 'RESTRICTED' at the end of the path
        accessible = os.path.basename(root) == 'ACCESSIBLE'
        for file in files:
            file_path = os.path.join(root, file)
            # Assuming the need to get embeddings for contents of each file
            with open(file_path, 'r', encoding='utf-8') as f:
                file_content = f.read()
            # Get the embedding from OpenAI's service (pseudo code, replace with actual API calls)
            embedding = get_embedding(file_content, engine="text-embedding-ada-002")
            # Define the user_data tuple (user_id assumed to be the parent directory name)
            # save list as string
            user_data = (os.path.basename(os.path.dirname(root)), str(embedding), file_content, accessible)
            # Insert the user data into the database
            insert_data(conn, user_data)


def main(db_path:str, People_directory: str):
# Main execution logic
    # Database connection
    db_conn, con_cur = create_connection(db_path)

    # Ensure the environment variable OPENAI_API_KEY is set
    if openai.api_key is None:
        raise ValueError("OpenAI API key is not set. Please set the 'OPENAI_API_KEY' environment variable.")

    # Process and insert data from People folder
    process_People_folder(db_conn, People_directory)
      
      
if __name__ == "__main__":
    create_user_table(db_file="users.db")
    main(db_path="users.db", People_directory="People")
