
# Electronics Book Assistant

An AI-powered Electronics Book Assistant designed for Diploma and B.E. Electronics students.

## Project Objective

To help students understand Electronics concepts by searching textbook content, providing relevant answers and showing PDF page references.

## Features

- Textbook PDF upload
- Electronics question answering
- PDF page number references
- Relevant content retrieval
- Numerical problem solving (planned)
- Hybrid search using Vector Search and BM25 (planned)

## Technology Stack

- Python
- Streamlit
- PyMuPDF
- SymPy
- Sentence Transformers
- BM25

## Architecture

User Question
     |
     v
Streamlit Interface
     |
     v
Textbook PDF Processing
     |
     v
Text Extraction and Chunking
     |
     v
Information Retrieval
     |
     v
Relevant Textbook Pages
     |
     v
Answer and Page Citation

## Installation

1. Clone the repository.

2. Install dependencies:

pip install -r requirements.txt

3. Run the application:

streamlit run app.py

## Evaluation

Baseline search uses keyword matching.

Improved search will combine vector search, BM25 and reranking.

Actual top-5 hit-rate results will be added after evaluation.

## Data Privacy

Textbook PDFs are not included in this GitHub repository.

## Project Status

Initial prototype under development.

## Developed for

EDIO Labs AI & Research Internship Challenge - SVCE
