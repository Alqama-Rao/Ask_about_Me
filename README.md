DEMO URL https://github.com/Alqama-Rao/Ask_About_Me

Here's the workflow:

- During data insertion, each piece of content, referred to as a "chunk," is assigned to the corresponding user based on their ID. To manage content accessibility, introduced an "accessible" column, allowing users to designate certain chunks as restricted.

- These content chunks, along with their associated embeddings, are then stored in the database, with each linked to its respective user account.

- When a user inputs a query, the system translates it into embeddings. It then retrieves the relevant, accessible chunks for that particular user by calculating the cosine similarity between the query embeddings and the chunk embeddings. A predefined threshold determines the relevancy cut-off.

- Finally, the identified relevant and accessible chunks are provided to the large language model (LLM) as context, enabling the system to generate informed responses to the user's query.
