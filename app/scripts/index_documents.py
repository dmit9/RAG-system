from langchain_text_splitters import RecursiveCharacterTextSplitter
from sqlalchemy import delete

from app.ai.embeddings import EmbeddingTaskType, embed
from app.config import BASE_DIR
from app.db.models import Chunk
from app.db.session import SessionLocal
from app.repositories.chunks import add_chunks

BATCH_SIZE = 100


def main() -> None:
    paths = sorted((BASE_DIR / "data" / "docs").glob("*.md"))
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=100,
    )

    chunks: list[str] = []
    for path in paths:
        chunks.extend(splitter.split_text(path.read_text(encoding="utf-8")))

    if not chunks:
        print("No documents to index.")
        return

    vectors: list[list[float]] = []
    for start in range(0, len(chunks), BATCH_SIZE):
        batch = chunks[start : start + BATCH_SIZE]
        vectors.extend(embed(batch, EmbeddingTaskType.RETRIEVAL_DOCUMENT))

    if len(vectors) != len(chunks):
        raise RuntimeError(
            f"Got {len(vectors)} embeddings for {len(chunks)} chunks"
        )

    # One transaction: old data is kept if inserting the new data fails
    with SessionLocal.begin() as db:
        db.execute(delete(Chunk))
        add_chunks(db, chunks, vectors)

    print(f"Documents indexed: {len(paths)}, chunks: {len(chunks)}")


if __name__ == "__main__":
    main()