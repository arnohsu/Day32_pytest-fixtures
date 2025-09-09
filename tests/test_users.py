import pytest
import requests

# fixture：基礎 URL
@pytest.fixture(scope="module")
def base_url():
    return "https://jsonplaceholder.typicode.com"

# fixture：封裝 API 呼叫
@pytest.fixture(scope="function")
def get_user(base_url):
    def _get_user(user_id):
        return requests.get(f"{base_url}/users/{user_id}")
    return _get_user

# 測試 1：確認 /users/1 可以成功取得
def test_get_user_success(get_user):
    response = get_user(1)
    assert response.status_code == 200
    data = response.json()
    assert "username" in data

# 測試 2：確認回傳資料格式正確
def test_get_user_content(get_user):
    response = get_user(1)
    data = response.json()
    assert isinstance(data["id"], int)
    assert isinstance(data["username"], str)

# 測試 3：不存在的 user 應該回傳 404
def test_get_user_not_found(get_user):
    response = get_user(9999)
    assert response.status_code == 404
