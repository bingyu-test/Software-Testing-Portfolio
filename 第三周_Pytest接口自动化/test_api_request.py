import requests
import pytest

#get请求参数化
@pytest.mark.parametrize("post_id",[1,2,3])

def test_get_posts(post_id):
    response = requests.get(f"https://jsonplaceholder.typicode.com/posts/{post_id}",timeout=30)

    assert response.status_code == 200
    assert response.json()["id"] == post_id

#post请求
def test_post_posts():
    payload = {"title": "学习", "body": "软件测试", "userId": 1}
    response = requests.post("https://jsonplaceholder.typicode.com/posts", json=payload, timeout=15)

    assert response.status_code == 201
    assert response.json()["title"] == "学习"
