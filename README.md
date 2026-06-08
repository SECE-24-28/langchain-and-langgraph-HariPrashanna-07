# 🎓 AI Marksheet Evaluation System

## Overview

The AI Marksheet Evaluation System is an intelligent academic analysis platform developed using LangChain, LangGraph, FAISS, Streamlit, and Large Language Models (LLMs).

The application allows students, teachers, and academic institutions to upload marksheet PDFs and automatically generate performance evaluations, strengths and weaknesses analysis, subject-wise insights, and academic improvement recommendations.

The project demonstrates the practical implementation of Retrieval-Augmented Generation (RAG), Vector Databases, Embeddings, Workflow Automation, and AI-powered document analysis.

---

## Features

- Upload student marksheet PDF
- Extract academic data from PDF files
- Create vector embeddings using HuggingFace models
- Store embeddings in FAISS vector database
- Retrieve relevant academic information
- Analyze student performance
- Identify strengths and weak subjects
- Generate personalized suggestions
- LangGraph workflow integration
- Streamlit web interface
- Modular project architecture
- Scalable for multiple students

---

## Technology Stack

### Backend

- Python
- LangChain
- LangGraph

### AI Components

- HuggingFace Embeddings
- Ollama
- Llama 3

### Database

- FAISS Vector Store

### Frontend

- Streamlit

### Document Processing

- PyPDF

---

## Project Architecture

```text
                 ┌───────────────────┐
                 │   Upload PDF      │
                 └─────────┬─────────┘
                           │
                           ▼
                 ┌───────────────────┐
                 │ PDF Extraction    │
                 └─────────┬─────────┘
                           │
                           ▼
                 ┌───────────────────┐
                 │ Text Splitting    │
                 └─────────┬─────────┘
                           │
                           ▼
                 ┌───────────────────┐
                 │ Embeddings Model  │
                 └─────────┬─────────┘
                           │
                           ▼
                 ┌───────────────────┐
                 │ FAISS Database    │
                 └─────────┬─────────┘
                           │
                           ▼
                 ┌───────────────────┐
                 │ LangGraph Flow    │
                 └─────────┬─────────┘
                           │
                           ▼
                 ┌───────────────────┐
                 │ Performance       │
                 │ Analysis          │
                 └─────────┬─────────┘
                           │
                           ▼
                 ┌───────────────────┐
                 │ Final Report      │
                 └───────────────────┘
```

---

## Folder Structure

```text
marksheet-rag/
│
├── app.py
├── rag.py
├── graph.py
├── requirements.txt
├── README.md
│
├── uploads/
│   └── uploaded_pdfs
│
└── vectorstore/
    └── faiss_index
```

---

## Installation

### Step 1: Clone Repository

```bash
git clone https://github.com/yourusername/marksheet-rag.git

cd marksheet-rag
```

### Step 2: Create Virtual Environment

#### Windows

```bash
python -m venv venv

venv\Scripts\activate
```

#### Linux / Mac

```bash
python3 -m venv venv

source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Requirements

Create a file named requirements.txt and add:

```txt
langchain
langgraph
langchain-community
streamlit
faiss-cpu
sentence-transformers
pypdf
ollama
```

---

## Running the Project

Start the Streamlit application:

```bash
streamlit run app.py
```

After running successfully, open:

```text
http://localhost:8501
```

---

## Application Workflow

### Step 1

Upload a marksheet PDF.

### Step 2

The PDF is processed using PyPDF.

### Step 3

Extracted text is divided into smaller chunks.

### Step 4

Embeddings are generated using:

```text
sentence-transformers/all-MiniLM-L6-v2
```

### Step 5

Embeddings are stored in FAISS.

### Step 6

LangGraph executes the evaluation workflow.

### Step 7

The system generates:

- Performance Summary
- Subject Analysis
- Strengths
- Weaknesses
- Improvement Suggestions

---

## Sample Input

```text
Mathematics : 92

Physics : 85

Chemistry : 78

English : 88

Programming : 95
```

---

## Sample Output

```text
Student Performance Report

Overall Performance:
Excellent

Average Score:
87.6

Strengths:
- Mathematics
- Programming

Weak Areas:
- Chemistry

Recommendations:
- Practice Chemistry numerical problems.
- Improve theoretical understanding.
- Continue advanced coding exercises.

Overall Rating:
8.8 / 10
```

---

## LangGraph Workflow

```text
START
  │
  ▼
Analyze Marks
  │
  ▼
Generate Insights
  │
  ▼
Generate Suggestions
  │
  ▼
Generate Final Report
  │
  ▼
END
```

---

## Key Concepts Used

### LangChain

Used for:

- Document Loading
- Text Splitting
- Embeddings
- Retrieval Pipelines
- RAG Implementation

### LangGraph

Used for:

- Workflow Automation
- State Management
- Performance Evaluation Flow
- Future Multi-Agent Integration

### FAISS

Used for:

- Vector Storage
- Similarity Search
- Fast Retrieval

### Streamlit

Used for:

- User Interface
- File Uploading
- Report Display

---

## Future Enhancements

### Version 2

- Chat with Marksheet
- Multiple PDF Uploads
- Semester Comparison
- Student Ranking System
- CGPA Calculation
- Attendance Analysis
- Export Report as PDF

### Version 3

- Multi-Agent Architecture
- Career Guidance Agent
- Placement Prediction Agent
- Faculty Review Agent
- Scholarship Recommendation Agent
- Academic Risk Detection

---

## Learning Outcomes

This project helps understand:

- Generative AI
- Retrieval-Augmented Generation
- LangChain
- LangGraph
- Embeddings
- Vector Databases
- FAISS
- Streamlit
- PDF Processing
- Workflow Automation
- AI Application Development

---

## Resume Description

Developed an AI-powered Marksheet Evaluation System using LangChain, LangGraph, FAISS, and Streamlit. Built a Retrieval-Augmented Generation (RAG) pipeline for academic document analysis and automated performance evaluation. Implemented vector search, embeddings, workflow orchestration, and intelligent recommendation generation to provide personalized academic insights.

---

## Project Highlights

- End-to-End RAG Implementation
- LangGraph Workflow Integration
- Real-world Educational Use Case
- Modular and Scalable Design
- Resume-Ready AI Project
- Suitable for Internships and Placements

---

## Author

Name: Your Name

Department: Electrical and Electronics Engineering

Year: Second Year

Institution: Your College Name

---

## License

MIT License

This project is free to use for educational, academic, and research purposes.
