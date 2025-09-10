import os
from operator import itemgetter

from dotenv import load_dotenv
from langchain_community.vectorstores.pgvector import PGVector
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_openai import ChatOpenAI, OpenAIEmbeddings

load_dotenv()

# Initialize embeddings with the modern model
embeddings = OpenAIEmbeddings(model='text-embedding-3-small')

# Connect to the vector store
vector_store = PGVector(
    collection_name="modern_rag_collection",
    connection_string="postgresql+psycopg://postgres@localhost:5432/modern_rag_db",
    embedding_function=embeddings
)

# Create the retriever
retriever = vector_store.as_retriever(search_kwargs={"k": 4})

# Define the prompt template
template = """Answer the question based on the following context:

Context: {context}

Question: {question}

Answer: """

prompt = ChatPromptTemplate.from_template(template)

# Initialize the LLM with modern model
llm = ChatOpenAI(
    temperature=0, 
    model='gpt-4o-mini',  # Using the modern, cost-effective model
    streaming=True
)

# Create the RAG chain
def format_docs(docs):
    return "\n\n".join(doc.page_content for doc in docs)

rag_chain = (
    {
        "context": retriever | format_docs,
        "question": RunnablePassthrough()
    }
    | prompt
    | llm
    | StrOutputParser()
)