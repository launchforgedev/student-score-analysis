# Assignment 2 – AI, ML, Deep Learning and LLM Concepts

## Q1 – Self-assessment

Self-ratings selected:

| Area | Rating |
|---|---|
| Large Language Models (LLMs) | A |
| Deep Learning | A |
| Artificial Intelligence | A |
| Machine Learning | A |

**Rating definition:** A means able to independently implement concepts and write code. These ratings should be supported with practical examples and a clear explanation of personal contribution during an interview.

## Q2 – High-level architecture of an LLM chatbot

A typical LLM chatbot contains a user interface, backend/API, prompt orchestration layer, language model, optional retrieval components, and storage for users or conversation history.

### Main components

1. **User interface:** accepts the question and displays the response.
2. **Backend/API:** validates requests and coordinates application components.
3. **Prompt orchestration:** combines system instructions, the user question and relevant conversation context.
4. **Embedding model:** converts text into numerical vectors when semantic retrieval is needed.
5. **Vector database:** stores embeddings and retrieves semantically relevant document chunks.
6. **LLM:** generates a response from the prompt and supplied context.
7. **Application database/memory:** optionally stores users, conversation records and session information.

### Request flow

1. The user submits a question through the interface.
2. The backend receives and validates it.
3. The orchestration layer prepares the prompt and conversation context.
4. For a retrieval-augmented chatbot, the question is embedded and relevant document chunks are retrieved from a vector database.
5. The retrieved context is included in the LLM prompt.
6. The LLM generates a response.
7. The backend returns the response to the interface.

RAG is an optional architecture pattern. A chatbot that answers only from the model's existing knowledge does not necessarily require a vector database.

## Q3 – Vector database and selection

A vector database stores and searches numerical vector representations (embeddings) of data. Embeddings capture semantic features of text, images or other content. Similarity-search methods, such as cosine similarity or Euclidean distance, help retrieve items whose vectors are close to a query vector.

**Selected database: ChromaDB.**

For a local college-document chatbot that answers questions using admission guidelines, examination procedures and laboratory documentation, I would select ChromaDB.

### Reasons

- Straightforward integration with Python.
- Supports embedding storage and similarity search.
- Integrates with common embedding and RAG frameworks.
- Can run locally for a prototype without depending on a managed cloud database.
- Provides a practical development path for small-to-medium RAG applications.

### Example flow

Documents are split into chunks, converted into embeddings and stored in ChromaDB with their source metadata. A user's question is embedded, relevant chunks are retrieved by similarity search, and those chunks are passed to the LLM as context to generate a grounded answer.

For a substantially larger production workload, I would benchmark alternatives such as Milvus or a managed vector database against scale, availability, operations and cost requirements.
