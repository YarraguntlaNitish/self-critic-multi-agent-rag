# 🧠 Self-Critic Multi-Agent RAG System

## 🚀 Overview

Traditional Retrieval-Augmented Generation (RAG) systems generate answers using retrieved context, but they **lack self-evaluation and improvement mechanisms**.

This project introduces a **Self-Critic Multi-Agent RAG System** that not only generates answers but also:

* Evaluates them using multiple specialized AI agents
* Identifies weaknesses (hallucination, poor reasoning, lack of clarity)
* Iteratively improves responses using a feedback loop

👉 The system behaves like an AI that **reviews and improves its own answers before delivering them**.

---

## 🎯 Problem Statement

Most RAG systems:

* ❌ Produce answers without validation
* ❌ Cannot detect hallucinations reliably
* ❌ Lack iterative refinement
* ❌ Provide no transparency in answer quality

---

## 💡 Solution

This system implements a **multi-agent architecture** where:

1. The system retrieves relevant context
2. Generates an answer using an LLM
3. Multiple critic agents evaluate the answer across dimensions
4. A decision system determines whether to:

   * Accept the answer
   * Refine it
   * Regenerate it
5. The system iterates until a quality threshold is met

---

## 🏗️ Architecture

```
User Query
   ↓
Retriever (FAISS Vector DB)
   ↓
Generator (Groq LLM)
   ↓
Multi-Critic Agents
   ├── Factual Accuracy Critic
   ├── Reasoning Critic
   ├── Clarity Critic
   ↓
Score Aggregator
   ↓
Decision Engine
   ├── Refine Answer
   ├── Regenerate Answer
   └── Accept Answer
   ↓
Memory Update
   ↓
Final Response + Iteration Logs
```

---

## 🔥 Key Features

### 🤖 Multi-Agent System

* Separate agents for generation, evaluation, and refinement

### 🧪 Multi-Critic Evaluation

* **Factual Accuracy** → checks correctness vs context
* **Reasoning Quality** → checks logical flow
* **Clarity** → checks readability

### 🔁 Self-Critique Loop

* Iteratively improves answers until quality threshold is reached

### 🧠 Memory Integration

* Maintains recent conversation history for better responses

### 📊 Transparent Evaluation

* Shows:

  * Scores
  * Issues
  * Suggestions
  * Iteration improvements

### ⚡ Fast LLM Inference

* Powered by Groq (low-latency open-source LLMs)

---

## 🛠️ Tech Stack

| Component  | Technology Used       |
| ---------- | --------------------- |
| LLM        | Groq (LLaMA 3)        |
| Framework  | LangChain             |
| Vector DB  | FAISS                 |
| Embeddings | Sentence Transformers |
| UI         | Streamlit             |
| Language   | Python                |

---

## 📂 Project Structure

```
self_critic_rag_pro/
│
├── agents/              # Generator, Refiner, Critics
├── memory/              # Chat memory module
├── vectorstore/         # FAISS setup
├── graph/               # Core pipeline logic
├── app/                 # Streamlit UI
├── config.py            # API & model config
├── main.py              # Entry point
├── requirements.txt
├── README.md
```

---

## ▶️ How It Works (Step-by-Step)

1. User enters a query
2. System retrieves relevant documents
3. Generator creates an initial answer
4. Critics evaluate:

   * Accuracy
   * Reasoning
   * Clarity
5. Scores are aggregated
6. Decision engine:

   * Improves weak answers
   * Regenerates bad answers
7. Loop continues until high-quality answer is produced

---

## 🧪 Example Output

```
Iteration 1 → Score: 5 → Missing details
Iteration 2 → Score: 7 → Improved clarity
Iteration 3 → Score: 9 → Final answer accepted
```

👉 This demonstrates **self-improving behavior**

---

## ⚙️ Setup Instructions

### 1. Clone the repository

```
git clone <your-repo-link>
cd self_critic_rag_pro
```

---

### 2. Install dependencies

```
pip install -r requirements.txt
```

---

### 3. Set environment variables

Create a `.env` file:

```
GROQ_API_KEY=your_api_key_here
```

---

### 4. Run the application

```
streamlit run app/streamlit_app.py
```

---

## 📊 Output Visualization

The UI displays:

* ✅ Final Answer
* 📊 Score per iteration
* 🔍 Critic evaluations
* 🔁 Improvement history

---

## 🚀 Future Enhancements

* 📄 Multimodal RAG (PDF, Images)
* 📈 RAGAS evaluation metrics
* 🧠 Long-term memory (vector-based memory)
* 🌐 Deployment (AWS / Streamlit Cloud)
* 🔐 Authentication (multi-user support)

---

## 🧠 Key Learnings

This project demonstrates:

* Multi-agent system design
* Self-reflective AI architectures
* Retrieval-Augmented Generation (RAG)
* LLM evaluation techniques
* Iterative improvement loops

---

## 👨‍💻 Author

** Nitish **

---

## ⭐ If you like this project

Give it a star ⭐ and feel free to contribute!
