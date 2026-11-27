from pathlib import Path
import math

from app.ollama_client import get_embedding


GUIDE_PATH = Path(
    "data/it_operations_guide.md"
)


def split_sections():
    """
    Split markdown guide into sections.
    """

    text = GUIDE_PATH.read_text(
        encoding="utf-8"
    )

    parts = text.split("## ")

    sections = []

    for part in parts[1:]:

        lines = part.splitlines()

        title = lines[0].strip()

        content = "\n".join(
            lines[1:]
        ).strip()

        sections.append(
            {
                "title": title,
                "content": content
            }
        )

    return sections


def cosine_similarity(v1, v2):

    dot_product = sum(
        a * b
        for a, b in zip(v1, v2)
    )

    magnitude1 = math.sqrt(
        sum(a * a for a in v1)
    )

    magnitude2 = math.sqrt(
        sum(b * b for b in v2)
    )

    if magnitude1 == 0 or magnitude2 == 0:
        return 0.0

    return (
        dot_product /
        (magnitude1 * magnitude2)
    )


def search_it_guide(
    question,
    top_k=1
):
    """
    Search guide using embeddings.
    """

    sections = split_sections()

    question_embedding = get_embedding(
        question
    )

    scores = []

    for section in sections:

        section_embedding = get_embedding(
            section["content"]
        )

        similarity = cosine_similarity(
            question_embedding,
            section_embedding
        )

        scores.append(
            {
                "title": section["title"],
                "content": section["content"],
                "score": similarity
            }
        )

    scores.sort(
        key=lambda x: x["score"],
        reverse=True
    )

    return scores[:top_k]
