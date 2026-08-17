#Streamlit is an open-source Python library that lets you build and share interactive web apps using only Python code, with no HTML, CSS, or JavaScript required.
#LangChain is an open-source framework designed to simplify building applications with large language models (LLMs).
#pypdf2
#Faiss CPU is the CPU-only version of FAISS (Facebook AI Similarity Search), an open-source library created by Meta for fast similarity search and clustering of large sets of high-dimensional vectors.

from dotenv import load_dotenv
import os
import streamlit as st
from PyPDF2 import PdfReader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings, ChatOpenAI
from langchain_community.vectorstores import FAISS
from langchain_core.prompts import ChatPromptTemplate
from langchain_classic.chains.combine_documents import create_stuff_documents_chain
load_dotenv()
my_api_key=os.getenv("OPENAI_API_KEY")
st.header("StudyBot")

with st.sidebar:
    st.title("My Notes")
    file=st.file_uploader("Upload your notes in pdf",type="pdf")

if file is not None:
    my_pdf=PdfReader(file)
    text=""
    for page in my_pdf.pages:
        text += page.extract_text()
    st.write(text)


#break it into chunks

    Splitter = RecursiveCharacterTextSplitter(
    separators=["\n"], chunk_size=500, chunk_overlap=100,length_function=len
    )
    chunks=Splitter.split_text(text) 
    st.write(chunks)

# generate embeddings
    embeddings=OpenAIEmbeddings(api_key=my_api_key)

#create vectorstore
    vectorstore=FAISS.from_texts(chunks, embedding=embeddings)

#get user query
    query=st.text_input("Type a query")

#perform similarity search ad fetch matching chunks
    matching_chunks=vectorstore.similarity_search(query)


#define LLM
    llm=ChatOpenAI(
        api_key=my_api_key, 
        model="gpt-4o-mini",
        temperature=0,
        max_tokens=200
   )

#Generate response 

    customized_prompt=ChatPromptTemplate.from_template(
        """
        Act as my asistant tutor and answer the questions baaed on following contet. If you does not know the answer simply say Hey Jenny, I don't know the answer: 
        {context}
        Question:{input}
        """
    )

    chain=create_stuff_documents_chain(llm, customized_prompt)
    output=chain.invoke({
        "context":matching_chunks,
        "input":query
    })
    st.write(output)







    


