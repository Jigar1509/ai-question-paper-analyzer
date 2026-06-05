from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

model = SentenceTransformer(
    "all-MiniLM-L6-v2"
)

def group_questions(
    questions,
    threshold=0.85
):

    texts = [
        q["question"]
        for q in questions
    ]

    embeddings = model.encode(
        texts,
        show_progress_bar=True
    )

    similarity_matrix = cosine_similarity(
        embeddings
    )

    visited = set()

    groups = []

    for i in range(len(questions)):

        if i in visited:
            continue

        group = [questions[i]]

        visited.add(i)

        for j in range(i + 1, len(questions)):

            if similarity_matrix[i][j] >= threshold:

                group.append(
                    questions[j]
                )

                visited.add(j)

        groups.append(group)

    return groups