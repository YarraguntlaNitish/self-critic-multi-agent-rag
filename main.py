"""
Self-Critic Multi-Agent RAG System

This system retrieves knowledge, generates answers,
evaluates them using multiple critics, and iteratively improves responses.
"""


from vectorstore.build_store import build_vectorstore
from memory.memory import Memory
from graph.rag_graph import run_pipeline

vectorstore = build_vectorstore()
memory = Memory()

def run(query):
    return run_pipeline(query, vectorstore, memory)