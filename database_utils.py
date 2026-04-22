import sqlite3
from typing import Tuple, Optional, List, Any

def create_connection(db_file: str) -> Tuple[Optional[sqlite3.Connection], Optional[sqlite3.Cursor]]:
    """
    Create a database connection to the SQLite database specified by db_file.
    If the database does not exist, it will be created.
    :param db_file: database file
    :return: tuple containing Connection object and Cursor object
    """
    try:
        conn = sqlite3.connect(db_file)
        cur = conn.cursor()        
        return conn, cur
    except sqlite3.Error as e:
        print(f"Error connecting to database: {e}")
        return None, None

def insert_data(conn: sqlite3.Connection, user_data: Tuple[str, str,str, bool]) -> None:
    """
    Insert a new user into the users table.
    :param conn: Connection object
    :param user_data: Tuple containing user_id, embeddings as string, and accessible flag
    """
    sql = ''' INSERT INTO users(user_id, embeddings,content, accessible)
              VALUES(?,?,?,?) '''
    try:
        cur = conn.cursor()
        cur.execute(sql, user_data)
        conn.commit()
    except sqlite3.Error as e:
        print(f"Error inserting data into the database: {e}")

def read_data(conn: sqlite3.Connection, sql:str='SELECT * FROM users',params:tuple=()) -> List[Tuple[Any, ...]]:
    """
    Query all rows in the users table.
    :param conn: Connection object
    :return: a list of tuples containing user records
    """
    if sql is None:
      print("No sql provided")
      return []
    try:
        cur = conn.cursor()
        cur.execute(sql,params)
        records = cur.fetchall()
        return records
    except sqlite3.Error as e:
        print(f"Error reading data from database: {e}")
        return []
      
def create_table(cur: sqlite3.Cursor, create_table_sql: str) -> None:
    """
    Create a table from the create_table_sql statement.
    :param cur: Cursor object from the database connection
    :param create_table_sql: a CREATE TABLE statement
    """
    try:
        cur.execute(create_table_sql)
    except sqlite3.Error as e:
        print(f"Error creating table: {e}")

def create_user_table(db_file):


  # Create a db_file connection and cursor
  connection, cursor = create_connection(db_file)
  
  # SQL statement for creating the users table
  sql_create_users_table = '''
  CREATE TABLE IF NOT EXISTS users (
      user_id INTEGER,
      embeddings TEXT NOT NULL,
      content TEXT,
      accessible BOOLEAN NOT NULL DEFAULT TRUE
      
  );
  '''

  # Create the users table
  if connection and cursor:
      create_table(cursor, sql_create_users_table)
      # Commit the changes and close the connection
      connection.commit()
      connection.close()
  else:
      print("Error! Cannot create the database connection.")




if __name__=='__main__':
  create_user_table(db_file="users.db")