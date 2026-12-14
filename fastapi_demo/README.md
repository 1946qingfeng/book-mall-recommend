# 图书推荐 API（FastAPI 版）

用 FastAPI 重构的推荐服务，数据来自 bookshop MySQL（41 本书 / 58 用户）。

## 接口

| 方法 | 路径 | 说明 |
|---|---|---|
| GET | `/health` | 健康检查 |
| GET | `/recommend/cf/{user_id}` | 协同过滤推荐（Jaccard 相似度） |
| GET | `/recommend/popular` | 热门推荐 |
| GET | `/books/{book_id}` | 书籍详情 |

## 启动

```bash
pip install -r requirements.txt
python main.py
```

打开 http://127.0.0.1:8003/docs 看自动生成的接口文档。

## 示例

```bash
curl http://127.0.0.1:8003/recommend/cf/55?top_k=5
```
