from pages.post_api_page import Post_Api
from utils.logger import logger
import pytest_check as check

api = Post_Api()

def test_get_post():

    logger.info("Llamando un post a la url: ")

    response = api.get_post(1)

    check.equal(
        response.status_code,
        204,
        "Estatus incorrecto"
    )

    posts = response.json()
    check.equal(
        posts["id"],
        1,
        "El id no coincide"
    )

def test_create_post(post_data):

    logger.info("Crear un post")

    response = api.create_post(
        post_data["title"],
        post_data["body"],
        post_data["user_id"]
    )

    check.equal(
    response.status_code,
     201,
    "No se creó el post"
)

def test_delete_post(post_data):

    logger.info("Borrar un post")

    response = api.create_post(post_data["title"], post_data["body"], post_data["user_id"])
    assert response.status_code == 201
    post_id = response.json()["id"]

    delete_response = api.delete_post(post_id)
    assert delete_response.status_code == 204