# StudyBot

StudyBot is a simple AI-powered study assistant that helps you ask questions from your own PDF notes.

Instead of going through a long PDF every time you need to find something, you can upload your notes, type a question, and StudyBot looks for the most relevant information and generates an answer based on your document.

## What it does

Upload study notes in PDF format
Extract text from the uploaded document
Split the document into smaller, manageable sections
Convert the text into embeddings using OpenAI
Store and search the embeddings using FAISS
Find the most relevant sections for a question
Generate an answer using OpenAI's GPT model
Provide a simple interface through Streamlit

## How it works

StudyBot uses a Retrieval-Augmented Generation (RAG) approach.

```text
Upload PDF
    ↓
Extract Text
    ↓
Split into Chunks
    ↓
Create Embeddings
    ↓
Store in FAISS
    ↓
Ask a Question
    ↓
Find Relevant Chunks
    ↓
Send Context to GPT
    ↓
Generate Answer
```

The idea is simple: instead of asking the AI to answer from general knowledge, StudyBot first searches the uploaded notes and then uses the relevant content to generate the response.

## Tech Stack

**Python** – Core programming language
**Streamlit** – Web interface
**LangChain** – Document processing and LLM workflow
**OpenAI** – Embeddings and AI-generated responses
**FAISS** – Vector storage and similarity search
**PyPDF2** – PDF text extraction
**python-dotenv** – Environment variable management

## Project Structure

```text
StudyBot/
│
├── app.py
├── README.md
├── requirements.txt
└── .gitignore
```

## Getting Started

### 1. Clone the repository

```bash
git clone <github-repo-name>
cd studybot
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

On Windows:

```bash
venv\Scripts\activate
```

### 3. Install the dependencies

```bash
pip install -r requirements.txt
```

### 4. Add your OpenAI API key

Create a `.env` file in the project folder:

```text
OPENAI_API_KEY=your_api_key_here
```

Make sure you **never commit your `.env` file or API key to GitHub**.

### 5. Run the application

```bash
streamlit run app.py
```

The application will open in your browser.

## Using StudyBot

1. Start the application.
2. Upload your PDF notes from the sidebar.
3. Wait for the document to be processed.
4. Enter a question related to your notes.
5. StudyBot searches the document for relevant information.
6. The AI generates an answer using the retrieved content.

## Why I Built This

I built StudyBot as a practical way to understand how RAG applications work with documents.

While working on it, I explored how PDF text extraction, text chunking, embeddings, vector databases, similarity search, and LLMs can be combined to create a useful AI application.

It also helped me understand the flow of information from a user's document to the final AI-generated response.

## Future Improvements

Some features I would like to add in the future:

Support for multiple PDFs
Chat history and follow-up questions
Display the source pages used for an answer
Better document and file management
Support for additional document formats
Improved conversational experience
Cloud deployment

## Author

**Kunal Dhanke**

Computer Engineering | Full Stack Development | Cloud |DevOps | AI & GenAI
