import requests
import pytest
import yaml

from config import BASE_URL,timeout

with open("login_data.yaml","r",encoding="utf-8") as f:
    login_cases = yaml.safe_load(f)

@pytest.mark.parametrize(
    "case",
    login_cases,
    ids = [c["case_name"] for c in login_cases]
)

def test_login_by_yaml(case):
    url = f"{BASE_URL}/auth/login"
    payload = {
        "username": case["username"],
        "password": case["password"]
    }
    res = requests.post(url, json=payload, timeout=timeout)

    assert res.status_code == case["expected_status"],(
        f"用例{case['case_name']}失败"
        f"预期{case['expected_status']}, 实际{res.status_code},返回{res.json()}"
    )
