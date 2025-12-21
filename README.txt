use main.py- by running the python main.py :-
it launches the complete RAG (Retrieval-Augmented Generation) pipeline by:
Loading the embedding model and Qwen LLM
Initializing ChromaDB and connecting to stored vector embeddings
Starting the Flask backend server
Handling incoming user queries
Performing retrieval, answer generation, and returning the final output
This file acts as the brain of the system, orchestrating every component


rag.html - frontend(click the rag.html file open it with the browser):-
in a browser, it loads a clean UI where users can:
Enter legal queries
Send the query to the Flask backend through API calls
View the generated answers from the RAG system
This serves as the front-end layer, enabling user interaction without needing technical knowledge.


crwal.py -it is used to crwal to details from the (law) legal website:-
This script is responsible for extracting raw legal text data from multiple Indian law-related websites. It:
Sends HTTP requests to targeted legal sources
Scrapes article content using BeautifulSoup
Cleans, parses, and extracts usable textual data
Prepares the initial dataset for downstream processing
It performs the data acquisition step required for training the retrieval system.


downloaddllm.py - this is to dsownload the required LLM to embed the quries:-
This script automates the process of downloading required models, such as:
The SentenceTransformer embedding model (all-MiniLM-L6-v2)
The Qwen2.5-0.5B LLM used for answer generation
It ensures all required AI models are available locally before running the RAG pipeline.
This avoids manual downloading and ensures consistency across environments.


savetocrome.py- it is used to save oure chungs inside our db:-
This script converts raw textual chunks into embeddings and stores them in ChromaDB. It:
Loads preprocessed legal text chunks
Generates embeddings using SentenceTransformer
Creates/updates a ChromaDB collection
Saves embeddings, metadata, and sources
This is the data indexing step, enabling fast and accurate retrieval during question answering.



Summary:-
Together, these scripts form a complete RAG-based legal QA system:
crawl.py → Collect data
downloaddllm.py → Download models
savetochroma.py → Store embeddings in the vector database
main.py → Run backend, handle queries, generate answers
rag.html → Front-end for user interaction

