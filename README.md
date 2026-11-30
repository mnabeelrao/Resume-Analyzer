# Resume Analyzer

A Python application that compares a PDF resume with a job description. It reports a semantic-style match score, an ATS keyword score, and the words from the job description that are missing from the resume.

## Features

- Extract text from PDF resumes with PyPDF2
- Clean and normalize text with NLTK
- Calculate similarity with scikit-learn cosine similarity
- Calculate an ATS-style keyword coverage score
- Display missing keywords as a skill gap
- Run as an interactive Gradio web app or a command-line script

## Project Structure

```text
app.py          Command-line resume analyzer
gradio_app.py   Gradio web interface
pdf_reader.py   PDF text extraction helper
```

## Requirements

- Python 3.10 or newer
- A virtual environment is recommended

The application uses:

- `gradio`
- `nltk`
- `PyPDF2`
- `scikit-learn`

## Installation

From the project directory in Windows PowerShell:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install gradio nltk PyPDF2 scikit-learn
```

Download the required NLTK data once:

```python
python -c "import nltk; nltk.download('punkt'); nltk.download('stopwords')"
```

## Run the Web Interface

```powershell
python gradio_app.py
```

Open the local URL printed by Gradio, usually `http://127.0.0.1:7860`.

Upload a PDF resume and paste a job description, then select **Analyze Resume**.

## Run from the Command Line

Place the resume in the project directory and name it `resume.pdf`.

You can edit the sample job description in `app.py`, then run:

```powershell
python app.py
```

The report includes:

- **Match Score:** Cosine similarity between the cleaned resume and job description
- **ATS Score:** Percentage of job-description words found in the resume
- **Missing Skills:** Job-description words not found in the resume

## Scoring Notes

- Scores are calculated from cleaned word tokens, not from a machine-learning recruitment model.
- The skill-gap list is keyword based and may include ordinary words.
- PDF text quality varies; scanned PDFs may need OCR before they can be analyzed.
- The ATS score is case-insensitive and is calculated after English stop words are removed.

## Troubleshooting

If NLTK reports that a resource is missing, run the download command again.

If `PyPDF2.PdfReader` cannot read a PDF or returns no text, confirm that the file is text-based and not a scanned image.
# Resume-Analyzer
