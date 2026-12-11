
from pathlib import Path
from sqlalchemy import create_engine, Column, Integer, String, Text
from sqlalchemy.orm import declarative_base, sessionmaker
DB_PATH = Path(__file__).resolve().parent / "chat_history.db"
DATABASE_URL = f"sqlite:///{DB_PATH.as_posix()}"
engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False}
)
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)
Base = declarative_base()
class ChatHistory(Base):
    __tablename__ = "chat_history"
    id = Column(Integer, primary_key=True, index=True)
    question = Column(String(500), nullable=False)
    answer = Column(Text, nullable=False)
    sources = Column(Text, nullable=True)
def init_db():
    Base.metadata.create_all(bind=engine)
def save_message(question, answer, sources):
    db = SessionLocal()

    try:
        record = ChatHistory(
            question=question,
            answer=answer,
            sources=", ".join(sources)
        )

        db.add(record)
        db.commit()
    finally:
        db.close()
def get_history():
    db = SessionLocal()

    try:
        records = (
            db.query(ChatHistory)
            .order_by(ChatHistory.id.desc())
            .all()
        )

        return [
            {
                "id": item.id,
                "question": item.question,
                "answer": item.answer,
                "sources": item.sources.split(", ") if item.sources else []
            }
            for item in records
        ]

    finally:
        db.close()
