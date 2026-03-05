# 🌾 AgroSage — Smart Agriculture Crop Process Explainer Bot

## Project Overview
AgroSage is a **Generative AI chatbot** built for agricultural education. It explains crop lifecycles, farming processes, irrigation methods, harvesting techniques, and storage practices using **Google Gemini Flash** with a custom **RAG (Retrieval-Augmented Generation)** pipeline.

---

## Tech Stack

| Component | Technology |
|-----------|-----------|
| **LLM** | Grok ai |
| **RAG Engine** | Custom TF-IDF Retriever (no external ML deps) |
| **Knowledge Base** | 17 curated agricultural documents |
| **UI Framework** | Streamlit |
| **Language** | Python 3.10+ |

---

## Features

✅ **RAG Pipeline** — Retrieves relevant documents from knowledge base before answering  
✅ **Grok LLM** — Fast, accurate, free-tier accessible  
✅ **17 Knowledge Documents** — Covers complete crop lifecycle from seed to storage  
✅ **Restricted Scope** — System prompt enforces educational-only responses  
✅ **Source Transparency** — Shows which documents were retrieved for each answer  
✅ **Dark Green Organic UI** — Beautiful agricultural-themed interface  
✅ **No heavy ML dependencies** — Pure Python TF-IDF (runs anywhere!)  

---

## Setup Instructions

### 1. Clone/Download the project
```bash
cd agri_bot
```

### 2. Create virtual environment
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Get Grok API Key
- Visit [Grok](https://console.grok.con)
- Create a free API key

### 5. Run the application
```bash
streamlit run app.py
```

### 6. Enter your API key in the sidebar
The app will open in your browser at `http://localhost:8501`

---

## Project Structure

```
agri_bot/
├── app.py              # Main Streamlit application
├── rag_engine.py       # TF-IDF RAG pipeline
├── knowledge_base.py   # Agricultural knowledge documents (17 docs)
├── requirements.txt    # Python dependencies
└── README.md           # This file
```

---

## Knowledge Base Topics

The knowledge base contains **17 comprehensive documents** covering:

1. 🌱 Crop Lifecycle Overview
2. 🌾 Seed Selection and Preparation
3. 🚜 Land Preparation Process
4. 🌿 Sowing and Planting Methods
5. 🌱 Germination Process
6. 🍃 Vegetative Growth Stage
7. 💧 Irrigation Processes and Water Management
8. 🌸 Flowering and Pollination Stage
9. 🌾 Grain Filling and Maturation
10. 🚜 Harvesting Process and Techniques
11. 🏭 Post-Harvest Handling and Processing
12. 🏪 Storage Practices for Crops
13. 🌾 Rice Crop Lifecycle
14. 🌾 Wheat Crop Lifecycle
15. 🌽 Maize (Corn) Crop Lifecycle
16. ♻️ Sustainable Farming and Crop Rotation
17. 🥦 Vegetable Crop Production Processes

---

## How RAG Works in This Project

```
User Query
    ↓
[TF-IDF Retriever]
    ↓
Top-K Relevant Documents (from Knowledge Base)
    ↓
[Prompt Builder]
  System Prompt + Retrieved Context + User Query
    ↓
[Gemini Flash LLM]
    ↓
Grounded, Educational Response
    ↓
User + Source Citations Displayed
```

---

## System Restrictions (By Design)

This bot is deliberately restricted to educational use:

❌ **Will NOT provide** fertilizer recommendations  
❌ **Will NOT provide** pesticide dosages or treatment protocols  
❌ **Will NOT make** yield predictions or economic forecasts  

✅ **Will explain** crop growth stages  
✅ **Will explain** irrigation cycles  
✅ **Will explain** harvesting processes  
✅ **Will explain** storage best practices  

---

## Sample Queries

```
✓ "Explain the stages of crop growth from sowing to harvest"
✓ "What is the irrigation cycle for rice?"
✓ "Explain the harvesting process for wheat"
✓ "What are basic storage practices for grain?"
✓ "How does germination work?"
✓ "What happens during the flowering stage of maize?"
✓ "Explain crop rotation and its benefits"
✓ "What is drip irrigation and how does it work?"
```

---

## Team Size
4–5 Members (as per project specification)

## Industry Domain
Agriculture / Smart Farming

## Project Category
Generative AI / RAG-based Chatbot
