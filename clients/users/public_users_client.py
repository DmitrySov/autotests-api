import httpx
from typing import TypedDict

from httpx import Response, Client

from clients.api_client import APIClient
from clients.public_http_builder import get_public_http_client
from clients.users.private_users_client import PrivateUsersClient


class CreateUserRequestDict(TypedDict):
    """
        Описание структуры запроса на создание пользователя.
    """
    email: str
    password: str
    lastName: str
    firstName: str
    middleName: str


class PublicUsersClient(APIClient):
    """
       Клиент для работы с /api/v1/users
    """

    def create_user_api(self, response: CreateUserRequestDict) -> Response:
        """
             Метод выполняет создание пользователя.
             :param response:
             :param request: Словарь с email, password, lastName, firstName, middleName.
             :return: Ответ от сервера в виде объекта httpx.Response
        """
        return self.post("/api/v1/users", json=response)


def get_public_user_client() -> PublicUsersClient:
    """
    Функция создает экземпляр PublicUsersClient уже с настроенным HTTP-клиентом.
    :return: Готовый к пользованию PublicUsersClient
    """
    return PublicUsersClient(client=get_public_http_client())


