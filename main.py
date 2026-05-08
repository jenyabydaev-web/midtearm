import os
import pandas as pd
import matplotlib.pyplot as plt

from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session

import gradio as gr
from pyngrok import ngrok

# DB 및 크롤러 import
from database import (
    SessionLocal,
    get_quotes,
    create_quote,
    update_quote,
    delete_quote,
    Quote,
    create_db_tables
)

from crawler import crawl_quotes

# =========================================================
# FastAPI 초기화
# =========================================================

app = FastAPI(title="격언 관리 CRUD 시스템")

# =========================================================
# DB Session
# =========================================================

def get_db():
    db = SessionLocal()

    try:
        yield db

    finally:
        db.close()

# =========================================================
# CREATE
# =========================================================

@app.post("/api/quotes", summary="새 격언 추가")
def add_quote(
    text: str,
    author: str,
    category: str,
    db: Session = Depends(get_db)
):
    """
    새 격언 추가
    """

    return create_quote(
        db,
        text,
        author,
        category
    )

# =========================================================
# READ
# =========================================================

@app.get("/api/quotes", summary="모든 격언 조회")
def read_quotes(
    db: Session = Depends(get_db)
):
    """
    모든 격언 조회
    """

    return get_quotes(db)

# =========================================================
# UPDATE
# =========================================================

@app.put("/api/quotes/{quote_id}", summary="격언 수정")
def edit_quote(
    quote_id: int,
    text: str = None,
    author: str = None,
    db: Session = Depends(get_db)
):
    """
    격언 수정
    """

    updated = update_quote(
        db,
        quote_id,
        text,
        author
    )

    if not updated:
        raise HTTPException(
            status_code=404,
            detail="Quote not found"
        )

    return updated

# =========================================================
# DELETE
# =========================================================

@app.delete("/api/quotes/{quote_id}", summary="격언 삭제")
def remove_quote(
    quote_id: int,
    db: Session = Depends(get_db)
):
    """
    격언 삭제
    """

    deleted = delete_quote(
        db,
        quote_id
    )

    if not deleted:
        raise HTTPException(
            status_code=404,
            detail="Quote not found"
        )

    return {
        "message": f"Quote {quote_id} deleted successfully"
    }

# =========================================================
# CRAWLER
# =========================================================

@app.post("/api/crawl", summary="데이터 수집")
def run_crawler():
    """
    크롤러 실행
    """

    create_db_tables()

    crawl_quotes()

    return {
        "message": "Crawling completed!"
    }

# =========================================================
# Gradio 분석 함수
# =========================================================

def get_ui_data():

    db = SessionLocal()

    quotes = db.query(Quote).all()

    db.close()

    if not quotes:
        return (
            None,
            None,
            "데이터가 없습니다. 먼저 Crawl을 실행하세요."
        )

    # DataFrame 생성
    df = pd.DataFrame([
        {
            "ID": q.id,
            "작가": q.author,
            "내용": q.text
        }
        for q in quotes
    ])

    # 그래프 생성
    fig, ax = plt.subplots(figsize=(10, 5))

    df["작가"].value_counts().plot(
        kind="bar",
        ax=ax,
        color="orange"
    )

    ax.set_title("Distribution of Authors")

    plt.xticks(rotation=45)

    plt.tight_layout()

    return (
        df,
        fig,
        f"Всего цитат: {len(df)}"
    )

# =========================================================
# Gradio UI
# =========================================================

with gr.Blocks(theme=gr.themes.Soft()) as demo:

    gr.Markdown(
        "# 🎓 격언 관리 및 실시간 분석 시스템 (Kyungbok Univ)"
    )

    # =====================================================
    # TAB 1
    # =====================================================

    with gr.Tab("Viewing and Analysis"):

        btn = gr.Button(
            "Update and Analyze Data",
            variant="primary"
        )

        status = gr.Textbox(
            label="Status"
        )

        with gr.Row():

            tbl = gr.Dataframe(
                label="Quotes Data"
            )

            img = gr.Plot(
                label="Author Analysis"
            )

        btn.click(
            fn=get_ui_data,
            outputs=[
                tbl,
                img,
                status
            ]
        )

    # =====================================================
    # TAB 2
    # =====================================================

    with gr.Tab("Add (Create)"):

        with gr.Row():

            t_in = gr.Textbox(
                label="Quote Text"
            )

            a_in = gr.Textbox(
                label="Author"
            )

            c_in = gr.Textbox(
                label="Category"
            )

        result_box = gr.Textbox(
            label="Result"
        )

        def add_new_quote(
            text,
            author,
            category
        ):

            db = SessionLocal()

            quote = create_quote(
                db,
                text,
                author,
                category
            )

            db.close()

            return f"Created: {quote.text[:30]}..."

        add_btn = gr.Button(
            "Save to Database"
        )

        add_btn.click(
            fn=add_new_quote,
            inputs=[
                t_in,
                a_in,
                c_in
            ],
            outputs=result_box
        )

# =========================================================
# Mount Gradio
# =========================================================

app = gr.mount_gradio_app(
    app,
    demo,
    path="/ui"
)

# =========================================================
# MAIN
# =========================================================

if __name__ == "__main__":

    import uvicorn

    # 테이블 생성
    create_db_tables()

    # ngrok token
    ngrok.set_auth_token(
        "3Cmydrs3eVM2KXXByFOnRBcPqaW_3PJJdoy8Ga3d9LJs2JTbq"
    )

    # ngrok 연결
    public_url = ngrok.connect(8000).public_url

    print("\n" + "=" * 50)

    print(f"🚀 교수님 제출 링크:")
    print(f"{public_url}/ui")

    print()

    print(f"📖 Swagger API:")
    print(f"{public_url}/docs")

    print("=" * 50 + "\n")

    # 서버 실행
    uvicorn.run(
        app,
        host="127.0.0.1",
        port=8000
    )