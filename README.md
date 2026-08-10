# AI Text Summarization

An AI-powered text summarization web application built with Python, Flask, and Hugging Face Transformers. The application accepts long-form text and generates a concise summary using a pretrained BART transformer model.

## Features

- AI-based text summarization
- Simple web interface
- Supports long-form text
- Pretrained Transformer model
- Local inference without an external API key
- Flask backend

## Tech Stack

- Python
- Flask
- Hugging Face Transformers
- PyTorch
- BART
- HTML
- CSS
- JavaScript

## Model

The application uses the pretrained:

`facebook/bart-large-cnn`

BART is a Transformer-based sequence-to-sequence model designed for natural language generation tasks, including abstractive text summarization.

## Project Structure

```text
NLPproject/
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
├── templates/
│   └── index.html
└── static/
    ├── css/
    └── js/
```

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/SPace-OP/NLPproject.git
cd NLPproject
```

### 2. Create a virtual environment

Windows:

```bash
python -m venv venv
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the application

```bash
python app.py
```

Open the application at:

```text
http://127.0.0.1:5000
```

## How It Works

```text
User Input
    ↓
Flask Web Application
    ↓
BART Transformer Model
    ↓
Summary Generation
    ↓
Generated Summary
```

The user enters text through the web interface. Flask sends the input to the summarization model, which generates a shorter version while preserving the main information.

## Future Improvements

- PDF and DOCX document summarization
- Adjustable summary length
- Multiple summarization models
- Extractive and abstractive summarization modes
- GPU acceleration
- Improved UI/UX
- Docker support
- Cloud deployment

## License

This project is intended for educational and development purposes.
