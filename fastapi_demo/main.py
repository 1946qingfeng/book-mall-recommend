# -*- coding: utf-8 -*-
"""图书推荐 API（FastAPI 版）

复用商城 bookshop 数据库（41 本书 / 58 用户），
实现协同过滤 / 混合推荐 / 热门 三个接口。
"""
from contextlib import contextmanager
from typing import Optional

import os

import pymysql
from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel, Field

DB_CONFIG = {
    "host": "127.0.0.1",
    "port": 3306,
    "user": "root",
    "password": "123456",
    "database": "bookshop",
    "charset": "utf8mb4",
    "cursorclass": pymysql.cursors.DictCursor,
    "autocommit": True,
}

app = FastAPI(
    title="图书推荐 API",
    description="基于 bookshop 数据的推荐服务（FastAPI 重构版）",
    version="1.0.0",
)


# ---------- 数据库依赖（FastAPI 依赖注入） ----------
def get_conn():
    return pymysql.connect(**DB_CONFIG)


def close_conn(conn):
    try:
        conn.close()
    except Exception:
        pass


# ---------- 响应模型 ----------
class BookItem(BaseModel):
    id: int
    name: str
    score: float = Field(0, description="推荐分数")


class RecommendResponse(BaseModel):
    algorithm: str
    user_id: int
    count: int
    recommendations: list[BookItem]


# ---------- 数据读取 ----------
def load_user_books(conn, user_id: int) -> set:
    with conn.cursor() as cur:
        cur.execute(
            """SELECT DISTINCT oi.book_id FROM books_orderitem oi
               JOIN books_order o ON oi.order_id = o.id
               WHERE o.user_id = %s AND o.status IN ('已完成','待发货')""",
            (user_id,),
        )
        return {r["book_id"] for r in cur.fetchall()}


def load_all_user_books(conn) -> dict:
    with conn.cursor() as cur:
        cur.execute(
            """SELECT o.user_id, oi.book_id FROM books_orderitem oi
               JOIN books_order o ON oi.order_id = o.id
               WHERE o.status IN ('已完成','待发货')"""
        )
        out = {}
        for r in cur.fetchall():
            out.setdefault(r["user_id"], set()).add(r["book_id"])
        return out


def load_books(conn) -> dict:
    with conn.cursor() as cur:
        cur.execute("SELECT id, name, price FROM books_book")
        return {r["id"]: r for r in cur.fetchall()}


# ---------- 算法 ----------
def jaccard(a: set, b: set) -> float:
    if not a or not b:
        return 0.0
    return len(a & b) / len(a | b)


def cf_recommend(conn, user_id: int, top_k: int = 10) -> list:
    user_books = load_user_books(conn, user_id)
    if not user_books:
        return []
    all_ub = load_all_user_books(conn)
    books = load_books(conn)

    scores = {}
    for other_id, other_books in all_ub.items():
        if other_id == user_id:
            continue
        sim = jaccard(user_books, other_books)
        if sim <= 0:
            continue
        for b in other_books - user_books:
            scores[b] = scores.get(b, 0) + sim

    ranked = sorted(scores.items(), key=lambda x: -x[1])[:top_k]
    return [{"id": b, "name": books.get(b, {}).get("name", "?"),
             "score": round(s, 3)} for b, s in ranked]


# ---------- 接口 ----------
@app.get("/")
def index():
    """返回前端页面"""
    from fastapi.responses import FileResponse
    return FileResponse(os.path.join(os.path.dirname(__file__), "static", "index.html"))


@app.get("/health")
def health():
    try:
        conn = get_conn()
        with conn.cursor() as cur:
            cur.execute("SELECT COUNT(*) AS c FROM books_book")
            n = cur.fetchone()["c"]
        close_conn(conn)
        return {"status": "ok", "books": n}
    except Exception as e:
        return {"status": "error", "detail": str(e)[:100]}


@app.get("/recommend/cf/{user_id}", response_model=RecommendResponse)
def recommend_cf(user_id: int, top_k: int = Query(10, ge=1, le=50)):
    conn = get_conn()
    try:
        recs = cf_recommend(conn, user_id, top_k)
        if not recs:
            raise HTTPException(status_code=404, detail="该用户没有购买记录或没有相似用户")
        return {"algorithm": "user_cf_jaccard", "user_id": user_id,
                "count": len(recs), "recommendations": recs}
    finally:
        close_conn(conn)


@app.get("/recommend/popular", response_model=RecommendResponse)
def recommend_popular(top_k: int = Query(10, ge=1, le=50)):
    conn = get_conn()
    try:
        with conn.cursor() as cur:
            cur.execute(
                """SELECT id, name, sales_count FROM books_book
                   ORDER BY sales_count DESC LIMIT %s""",
                (top_k,),
            )
            rows = cur.fetchall()
        recs = [{"id": r["id"], "name": r["name"],
                 "score": float(r["sales_count"] or 0)} for r in rows]
        return {"algorithm": "popularity", "user_id": 0,
                "count": len(recs), "recommendations": recs}
    finally:
        close_conn(conn)


@app.get("/books/{book_id}")
def book_detail(book_id: int):
    conn = get_conn()
    try:
        with conn.cursor() as cur:
            cur.execute(
                """SELECT id, name, price, stock, sales_count, click_count
                   FROM books_book WHERE id = %s""",
                (book_id,),
            )
            row = cur.fetchone()
        if not row:
            raise HTTPException(status_code=404, detail="书籍不存在")
        return row
    finally:
        close_conn(conn)


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8003)
