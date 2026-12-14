# -*- coding: utf-8 -*-
"""算法接口测试

覆盖 7 个算法 API 的四类场景：
  1. 参数缺失    -> 400
  2. 实体不存在  -> 404
  3. 参数类型非法 -> 400（已知缺陷：当前返回 500，见 test_invalid_type_should_400）
  4. 正常参数    -> 200 + 结构正确
"""

import pytest


# ==================== 协同过滤 ====================
class TestCollaborativeFiltering:
    URL = "/algorithm/cf/"

    def test_missing_param_returns_400(self, session, base_url):
        """不传 user_id 应返回 400"""
        r = session.get(base_url + self.URL, timeout=30)
        assert r.status_code == 400
        assert "error" in r.json()

    def test_nonexistent_user_returns_404(self, session, base_url):
        """用户不存在应返回 404"""
        r = session.get(base_url + self.URL + "?user_id=99999", timeout=30)
        assert r.status_code == 404
        assert "error" in r.json()

    def test_invalid_type_should_400(self, session, base_url):
        """BUG-001：user_id 传非数字，应返回 400 而不是 500

        实测：/algorithm/cf/?user_id=abc 返回 500（ValueError 未捕获）
        期望：返回 400 并提示参数非法
        """
        r = session.get(base_url + self.URL + "?user_id=abc", timeout=30)
        assert r.status_code == 400, (
            "BUG-001 未修复：非数字 user_id 返回了 %s" % r.status_code)

    def test_valid_user_returns_recommendations(self, session, base_url):
        """正常用户应返回推荐列表"""
        r = session.get(base_url + self.URL + "?user_id=55", timeout=30)
        assert r.status_code == 200
        d = r.json()
        assert "recommendations" in d
        assert isinstance(d["recommendations"], list)
        assert len(d["recommendations"]) > 0, "用户 55 有购买记录，推荐不应为空"

    def test_requires_login(self, base_url):
        """未登录访问应 302 跳登录页"""
        import requests
        r = requests.get(base_url + self.URL + "?user_id=55",
                         timeout=10, allow_redirects=False)
        assert r.status_code == 302
        assert "/login/" in r.headers.get("Location", "")


# ==================== 基于内容 ====================
class TestContentBased:
    URL = "/algorithm/cb/"

    def test_missing_param_returns_400(self, session, base_url):
        r = session.get(base_url + self.URL, timeout=30)
        assert r.status_code == 400

    def test_nonexistent_book_returns_404(self, session, base_url):
        r = session.get(base_url + self.URL + "?book_id=99999", timeout=30)
        assert r.status_code == 404

    def test_valid_book_returns_similar(self, session, base_url):
        r = session.get(base_url + self.URL + "?book_id=1", timeout=30)
        assert r.status_code == 200
        d = r.json()
        assert "similar_books" in d
        assert "formula" in d, "基于内容算法应返回公式说明"


# ==================== 混合推荐 ====================
class TestHybrid:
    URL = "/algorithm/hybrid/"

    def test_missing_param_returns_400(self, session, base_url):
        r = session.get(base_url + self.URL, timeout=30)
        assert r.status_code == 400

    def test_nonexistent_user_returns_404(self, session, base_url):
        r = session.get(base_url + self.URL + "?user_id=99999", timeout=30)
        assert r.status_code == 404

    def test_valid_user_returns_multi_source(self, session, base_url):
        """混合推荐应返回多路召回信息"""
        r = session.get(base_url + self.URL + "?user_id=55", timeout=30)
        assert r.status_code == 200
        d = r.json()
        assert "recommendations" in d
        assert "algorithms" in d, "混合推荐应说明用了哪几路算法"


# ==================== 行为分析 ====================
class TestBehaviorAnalysis:
    URL = "/algorithm/behavior/"

    def test_missing_param_returns_400(self, session, base_url):
        r = session.get(base_url + self.URL, timeout=30)
        assert r.status_code == 400

    def test_valid_user_returns_weights(self, session, base_url):
        r = session.get(base_url + self.URL + "?user_id=55", timeout=30)
        assert r.status_code == 200
        d = r.json()
        assert "behavior_weights" in d
        assert "behavior_distribution" in d


# ==================== 搜索排序 ====================
class TestSearchRanking:
    URL = "/algorithm/search/"

    def test_missing_param_returns_400(self, session, base_url):
        r = session.get(base_url + self.URL, timeout=30)
        assert r.status_code == 400

    def test_empty_keyword_returns_400(self, session, base_url):
        """空关键词与不传参数同样处理"""
        r = session.get(base_url + self.URL + "?keyword=", timeout=30)
        assert r.status_code == 400

    def test_valid_keyword_returns_results(self, session, base_url):
        r = session.get(base_url + self.URL + "?keyword=Python", timeout=30)
        assert r.status_code == 200
        d = r.json()
        assert "results" in d
        assert "segmented_words" in d, "搜索应返回 jieba 分词结果"


# ==================== 热度排行 ====================
class TestPopularity:
    URL = "/algorithm/popularity/"

    def test_returns_results(self, session, base_url):
        r = session.get(base_url + self.URL, timeout=30)
        assert r.status_code == 200
        d = r.json()
        assert "results" in d
        assert isinstance(d["results"], list)
        assert len(d["results"]) > 0


# ==================== 效果评估 ====================
class TestEvaluation:
    URL = "/algorithm/evaluation/"

    def test_returns_metrics(self, session, base_url):
        r = session.get(base_url + self.URL, timeout=30)
        assert r.status_code == 200
        d = r.json()
        assert "metrics" in d


# ==================== 展示页 ====================
class TestShowcase:
    def test_page_loads(self, session, base_url):
        r = session.get(base_url + "/algorithm/showcase/", timeout=30)
        assert r.status_code == 200
        assert "const ALGOS" in r.text, "展示页应包含前端算法配置"
