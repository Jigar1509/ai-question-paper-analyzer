# AI Question Paper Analyzer

## Overview

AI Question Paper Analyzer is a Python-based NLP project that analyzes previous year university question papers and identifies frequently repeated questions.

The system extracts questions from PDF files, cleans the text, groups semantically similar questions using Sentence Transformers, and generates ranked reports of important questions for exam preparation.

---

## Features

* Extract questions from PDF question papers
* Clean and preprocess extracted text
* Detect semantically similar questions using AI
* Identify frequently repeated questions
* Rank questions by importance
* Generate CSV and TXT reports
* Track the papers in which a question appeared

---

## Technologies Used

* Python
* PDFPlumber
* Sentence Transformers
* Scikit-Learn
* Pandas
* NLP (Natural Language Processing)

---

## Project Structure

```text
.
├── analyzer.py
├── cleaner.py
├── extract.py
├── main.py
├── question_extractor.py
├── papers/
└── README.md
```

---

## How It Works

1. Read all PDF files from the papers folder.
2. Extract text from each PDF.
3. Identify and extract individual questions.
4. Clean and preprocess question text.
5. Generate embeddings using Sentence Transformers.
6. Group similar questions using cosine similarity.
7. Rank questions by frequency.
8. Export results to CSV and TXT reports.

---

## Example Output

| Frequency | Question                         |
| --------- | -------------------------------- |
| 3         | Explain outlier detection.       |
| 2         | Explain KDD process.             |
| 2         | Explain decision tree algorithm. |

---

## Future Improvements

* Streamlit Web Dashboard
* Question Prediction Engine
* Support for Multiple Subjects
* Excel Export
* Interactive Analytics

---

## Author

Jigar Chauhan
Computer Engineering Student
