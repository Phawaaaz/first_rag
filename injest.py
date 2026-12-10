import requests
from minsearch import Index

def load_faq_data():
    doc_url = "https://datatalks.club/faq/json/courses.json"
    response = requests.get(doc_url)
    courses_data = response.json()

    documents = []
    url_prefix = "https://datatalks.club/faq"

    for course in courses_data:
        course_url = f"{url_prefix}/{course['path']}"
        course_response = requests.get(course_url)
        course_response.raise_for_status()
        course_data = course_response.json()
        documents.append(course_data)

    return documents


def build_index(documents):
    index = Index(
        text_fields=["question", "section", "answer"],
        keyword_fields=['course']
    )
    index.fit(documents)
    return index