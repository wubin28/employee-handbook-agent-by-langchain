"""
Debug script to check what the retriever is actually retrieving
"""

import os
from pathlib import Path
from dotenv import load_dotenv
from langchain_community.embeddings import FastEmbedEmbeddings
from langchain_community.vectorstores import LanceDB
import lancedb

load_dotenv()

# Initialize embeddings (same as in employee_handbook_agent.py)
print("🔧 Initializing FastEmbed embeddings (default model)...")
embeddings = FastEmbedEmbeddings()  # Use default model (same as agno)

# Load existing vector store
print("📂 Loading vector store...")
db = lancedb.connect("./tmp/lancedb")
vector_store = LanceDB(
    connection=db,
    embedding=embeddings,
    table_name="employee_handbook",
)

# Create retriever
print("🔍 Creating retriever...")
retriever = vector_store.as_retriever(
    search_type="similarity",
    search_kwargs={"k": 10}  # Increase to 10 to see more results
)

# Test query
query = "公司的年假政策是什么？"
print(f"\n{'='*60}")
print(f"Query: {query}")
print(f"{'='*60}\n")

# Retrieve documents
docs = retriever.invoke(query)

print(f"Retrieved {len(docs)} documents:\n")

for i, doc in enumerate(docs, 1):
    page = doc.metadata.get('page', 'unknown')
    print(f"--- Document {i} (Page {page + 1 if isinstance(page, int) else page}) ---")
    print(doc.page_content[:500])  # Show first 500 characters
    print(f"\n")

# Also test with English query
print(f"\n{'='*60}")
query_en = "What is the annual leave policy?"
print(f"Query (English): {query_en}")
print(f"{'='*60}\n")

docs_en = retriever.invoke(query_en)

print(f"Retrieved {len(docs_en)} documents:\n")

for i, doc in enumerate(docs_en, 1):
    page = doc.metadata.get('page', 'unknown')
    print(f"--- Document {i} (Page {page + 1 if isinstance(page, int) else page}) ---")
    print(doc.page_content[:500])  # Show first 500 characters
    print(f"\n")

