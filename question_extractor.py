import re

def extract_questions(text):

    pattern = r'\([a-c]\).*?(?=\([a-c]\)|OR|Q\.\d+|$)'

    questions = re.findall(
        pattern,
        text,
        flags=re.DOTALL
    )

    return questions