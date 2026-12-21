from sqlalchemy import select
from sqlalchemy.orm import Session

from app.db.models import Chunk
from app.config import settings

def search_chunks(db: Session, vector: list[float], top_k: int = 3):
    distance = Chunk.embedding.cosine_distance(vector)
    stmt = (select(Chunk.id, Chunk.content, distance)
            .where(distance <= settings.max_distance)
            .order_by(distance)
            .limit(top_k))
    return db.execute(stmt).all()

        # return conn.execute(
        #     """
        #     SELECT id, content, embedding <=> %s AS distance
        #     FROM chunks
        #     ORDER BY distance
        #     LIMIT %s
        #     """, (question_vector, top_k)
        # ).fetchall()

def add_chunks(db: Session, text: list[str], vectors: list[float]):
    new_chunks = [
        Chunk(content=text, embedding=vector)
        for text, vector in zip(text, vectors)
    ]
    db.add_all(new_chunks)
