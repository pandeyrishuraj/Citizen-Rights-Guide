# ⚖️ Citizen Rights Guide

**An AI-Powered Knowledge Assistant for Citizen Rights in India**

Citizen Rights Guide is an AI-powered application designed to help citizens understand their rights related to the Right to Information (RTI) and Consumer Protection in India.

The application uses document-based question answering to provide relevant information from uploaded documents, making legal information easier to understand and access.

## 🚀 Key Features

- **AI-Powered Question Answering:** Ask questions about RTI and consumer rights in simple language.
- **Document Upload:** Upload PDF, TXT, and Markdown files.
- **Knowledge Base:** Build a knowledge base using uploaded documents.
- **Document Indexing:** Process and index documents for relevant information retrieval.
- **Semantic Search:** Find relevant content using sentence embeddings.
- **Source-Grounded Responses:** Generate answers based on available knowledge base documents.
- **Interactive Interface:** Simple and user-friendly Streamlit interface.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Web application interface |
| Sentence Transformers | Text embeddings |
| FAISS | Vector similarity search |
| PyTorch | Machine learning framework |
| Hugging Face | Pre-trained model support |
| PyPDF | PDF document processing |
| Git & GitHub | Version control |

## 📂 Project Structure

```text
Citizen-Rights-Guide/
│
├── data/
│   └── knowledge_base.md
│
├── tests/
│   └── test_chunking.py
│
├── app.py
├── rag_engine.py
├── requirements.txt
├── README.md
├── LICENSE
├── .gitignore
└── .env.example
```

## ⚙️ Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/pandeyrishuraj/Citizen-Rights-Guide.git
```

### 2. Navigate to Project Directory

```bash
cd Citizen-Rights-Guide
```

### 3. Create Virtual Environment

```bash
python -m venv venv
```

### 4. Activate Virtual Environment

**Windows PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the Application

```bash
streamlit run app.py
```

Open the following URL in your browser:

```text
http://localhost:8501
```

## 📖 How to Use

1. Launch the application.
2. Upload PDF, TXT, or Markdown documents through the Knowledge Base sidebar.
3. Click on **Index uploaded documents**.
4. Enter a question related to RTI or Consumer Rights.
5. Get relevant information based on the available documents.

## 🎯 Project Objective

The main objective of this project is to make information about citizen rights more accessible through AI-powered document retrieval and question answering.

It aims to simplify access to information related to government services, RTI procedures, and consumer protection.

## ⚠️ Disclaimer

This application is an educational project and does not provide professional legal advice. Users should verify important legal information through official government sources or qualified legal professionals.

## 👨‍💻 Developer

**Rishu Raj Pandey**

- GitHub: [@pandeyrishuraj](https://github.com/pandeyrishuraj)
- Project: [Citizen Rights Guide](https://github.com/pandeyrishuraj/Citizen-Rights-Guide)

---

⭐ If you find this project useful, consider giving it a star!
