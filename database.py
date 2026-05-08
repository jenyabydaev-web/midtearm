from sqlalchemy import create_engine, Column, Integer, String, Text
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# SQLite 데이터베이스 설정 (Настройка базы данных SQLite)
DB_URL = "sqlite:///./quotes.db"
engine = create_engine(DB_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

# Quotes 테이블 정의 (Определение таблицы Quotes)
class Quote(Base):
    __tablename__ = "quotes"
    id = Column(Integer, primary_key=True, index=True)
    text = Column(Text, nullable=False)
    author = Column(String(100))
    category = Column(String(50))

# 테이블 생성 함수 (Функция создания таблиц)
def create_db_tables():
    Base.metadata.create_all(bind=engine)

# --- CRUD 함수 정의 (Определение функций CRUD) ---

def get_quotes(db):
    """모든 격언 조회 (Read All)"""
    return db.query(Quote).all()

def create_quote(db, text, author, category):
    """새로운 격언 추가 (Create)"""
    db_quote = Quote(text=text, author=author, category=category)
    db.add(db_quote)
    db.commit()
    db.refresh(db_quote)
    return db_quote

def update_quote(db, quote_id, text=None, author=None, category=None):
    """기존 격언 수정 (Update)"""
    db_quote = db.query(Quote).filter(Quote.id == quote_id).first()
    if db_quote:
        if text: db_quote.text = text
        if author: db_quote.author = author
        if category: db_quote.category = category
        db.commit()
        db.refresh(db_quote)
    return db_quote

def delete_quote(db, quote_id):
    """격언 삭제 (Delete)"""
    db_quote = db.query(Quote).filter(Quote.id == quote_id).first()
    if db_quote:
        db.delete(db_quote)
        db.commit()
    return db_quote