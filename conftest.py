import pytest

@pytest.fixture
def post_data():
    return {
        "title": "Primer post",
        "body": "Contenido",
        "userId": 1
    }

@pytest.fixture
def users_data():
    return{
        "name": "Leanne Graham",
        "username": "Bret",
        "email": "Sincere@april.biz",
    }