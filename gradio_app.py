import gradio as gr
import string

from pdf_reader import extract_text_from_pdf

from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize

from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity


# ---------------- NLP ----------------

def preprocess(text):

    text = text.lower()

    tokens = word_tokenize(text)

    stop_words = set(stopwords.words('english'))

    words = []

    for word in tokens:

        if word not in stop_words and word not in string.punctuation:

            words.append(word)

    return " ".join(words)


# ---------------- MATCH SCORE ----------------

def get_match_score(resume, job):

    vectorizer = CountVectorizer()

    vectors = vectorizer.fit_transform([resume, job])

    similarity = cosine_similarity(
        vectors[0:1],
        vectors[1:2]
    )

    return round(similarity[0][0] * 100, 2)


# ---------------- ATS SCORE ----------------

def get_ats_score(resume, job):

    resume_words = set(resume.split())

    job_words = set(job.split())

    if len(job_words) == 0:

        return 0

    matched = resume_words.intersection(job_words)

    score = (len(matched) / len(job_words)) * 100

    return round(score, 2)


# ---------------- SKILL GAP ----------------

def get_skill_gap(resume, job):

    resume_words = set(resume.split())

    job_words = set(job.split())

    missing = list(job_words - resume_words)

    return ", ".join(missing)


# ---------------- MAIN FUNCTION ----------------

def analyze_resume(pdf_file, job_description):

    if pdf_file is None:

        return 0, 0, "Please upload a PDF"

    resume_text = extract_text_from_pdf(pdf_file.name)

    if not resume_text:

        return 0, 0, "Could not extract text from PDF"

    clean_resume = preprocess(resume_text)

    clean_job = preprocess(job_description)

    match_score = get_match_score(
        clean_resume,
        clean_job
    )

    ats_score = get_ats_score(
        clean_resume,
        clean_job
    )

    missing_skills = get_skill_gap(
        clean_resume,
        clean_job
    )

    return match_score, ats_score, missing_skills


# ---------------- UI ----------------

with gr.Blocks() as app:

    gr.Markdown(
        """
        # 📄 Resume AI Analyzer
        
        Upload your Resume PDF and compare it with a Job Description.
        
        Built using:
        - NLP
        - Cosine Similarity
        - ATS Scoring
        - Skill Gap Detection
        """
    )

    with gr.Row():

        pdf_input = gr.File(
            label="Upload Resume PDF"
        )

        job_input = gr.Textbox(
            label="Job Description",
            lines=8,
            placeholder="Paste job description here..."
        )

    analyze_btn = gr.Button(
        "Analyze Resume"
    )

    with gr.Row():

        match_output = gr.Number(
            label="Match Score (%)"
        )

        ats_output = gr.Number(
            label="ATS Score (%)"
        )

    missing_output = gr.Textbox(
        label="Missing Skills"
    )

    analyze_btn.click(
        fn=analyze_resume,

        inputs=[
            pdf_input,
            job_input
        ],

        outputs=[
            match_output,
            ats_output,
            missing_output
        ]
    )


app.launch()