from pdf_reader import extract_text_from_pdf

import nltk
import string
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize

from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity


# ---------------- OPTIONAL (UNCOMMENT FIRST TIME ONLY) ----------------
# nltk.download('punkt')
# nltk.download('stopwords')


# ---------------- NLP PREPROCESSING ----------------
def preprocess(text):
    text = text.lower()

    tokens = word_tokenize(text)

    stop_words = set(stopwords.words('english'))

    words = [
        word for word in tokens
        if word not in stop_words and word not in string.punctuation
    ]

    return " ".join(words)


# ---------------- MATCH SCORE (COSINE SIMILARITY) ----------------
def get_match_score(resume, job):
    vectorizer = CountVectorizer()

    vectors = vectorizer.fit_transform([resume, job])

    score = cosine_similarity(vectors[0:1], vectors[1:2])

    return round(score[0][0] * 100, 2)


# ---------------- ATS SCORE ----------------
def get_ats_score(resume, job):
    resume_words = set(resume.split())
    job_words = set(job.split())

    if len(job_words) == 0:
        return 0

    matched = resume_words.intersection(job_words)

    return round((len(matched) / len(job_words)) * 100, 2)


# ---------------- SKILL GAP ----------------
def get_skill_gap(resume, job):
    resume_words = set(resume.split())
    job_words = set(job.split())

    missing = job_words - resume_words

    return list(missing)


# ---------------- MAIN ----------------
if __name__ == "__main__":

    # 1. Load PDF Resume
    resume_text = extract_text_from_pdf("resume.pdf")

    if not resume_text:
        print("❌ Error: resume.pdf not found or empty")
        exit()

    # 2. Job Description (edit this anytime)
    job_description = """
    We are looking for a Python developer with experience in machine learning, NLP,
    pandas, scikit-learn, and data analysis.
    """

    # 3. Preprocess
    clean_resume = preprocess(resume_text)
    clean_job = preprocess(job_description)

    # 4. Results
    match_score = get_match_score(clean_resume, clean_job)
    ats_score = get_ats_score(clean_resume, clean_job)
    skill_gap = get_skill_gap(clean_resume, clean_job)

    # 5. Output
    print("\n==============================")
    print("📄 RESUME ANALYZER REPORT")
    print("==============================")

    print("\n✔ Match Score (%):", match_score)
    print("✔ ATS Score (%):", ats_score)

    print("\n❌ Missing Skills:")
    print(skill_gap)