Electronics Book Assistant

An AI-powered Electronics Book Assistant designed for Diploma and B.E. Electronics students.

Live Demo

"Open Electronics Book Assistant" (https://edio-electronics-book-assistant-hjcev4v5gmfrzwdsmjqilv.streamlit.app/)

GitHub Repository

"View Source Code" (https://github.com/pothumponnuselladurai-del/EDIO-Electronics-Book-Assistant)

Project Objective

To help students understand Electronics concepts by searching textbook content, retrieving relevant information and displaying PDF page references.

Features

- Textbook PDF upload
- Electronics question search
- PDF page number references
- Relevant content retrieval
- Hybrid search using Vector Search and BM25
- Ohm's Law numerical calculator
- Search evaluation dashboard

Technology Stack

- Python
- Streamlit
- PyMuPDF
- SymPy
- Sentence Transformers
- BM25
- NumPy
- Scikit-learn

Architecture

User Question
↓
Streamlit Interface
↓
Textbook PDF Processing
↓
Text Extraction and Chunking
↓
Hybrid Information Retrieval
↓
Relevant Textbook Content
↓
Page References

Installation

1. Clone the repository.

2. Install dependencies:

pip install -r requirements.txt

3. Run the application:

streamlit run app.py

Evaluation

The project includes Vector Search and Hybrid Search evaluation functionality.

Actual evaluation results should be added after running the tests with verified expected PDF page references.

Data Privacy

Textbook PDFs are not included in this GitHub repository. Users upload their own textbook PDFs through the application.

Project Status

Initial working prototype deployed using Streamlit Community Cloud. Further improvements and testing are ongoing.

Developed For

EDIO Labs AI & Research Internship Challenge – SVCE
