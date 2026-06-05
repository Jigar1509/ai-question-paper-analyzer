import re

def clean_question(question):

    question = re.sub(
        r'^\([a-z]\)\s*',
        '',
        question
    )

    question = re.sub(
        r'\b(03|04|07)\b',
        '',
        question
    )

    question = re.sub(
        r'\*+',
        '',
        question
    )

    question = re.sub(
        r'\b\d+\b$',
        '',
        question
    )

    question = re.sub(
        r'\s+',
        ' ',
        question
    )

    return question.strip()