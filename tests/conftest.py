# -*- coding: utf-8 -*-
"""pytest 公共 fixture：登录会话"""
import re

import pytest
import requests

BASE_URL = "http://127.0.0.1:8002"
TEST_USER = "u046"
TEST_PWD = "123456"


@pytest.fixture(scope="session")
def base_url():
    return BASE_URL


@pytest.fixture(scope="session")
def session():
    """登录一次，整个测试会话复用"""
    s = requests.Session()
    r = s.get(BASE_URL + "/login/", timeout=10)
    assert r.status_code == 200, "登录页打不开，服务是否已启动？"
    m = re.search(r'name="csrfmiddlewaretoken" value="([^"]+)"', r.text)
    assert m, "登录页里找不到 csrf token"
    csrf = m.group(1)
    r = s.post(BASE_URL + "/login/",
               data={"csrfmiddlewaretoken": csrf,
                     "username": TEST_USER, "password": TEST_PWD},
               headers={"Referer": BASE_URL + "/login/"},
               timeout=10, allow_redirects=False)
    assert r.status_code == 302, "登录失败，检查测试账号 %s 是否存在" % TEST_USER
    return s
