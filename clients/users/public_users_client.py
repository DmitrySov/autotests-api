import httpx
from typedict import TypeDict

from httpx import Response

from clients.api_client import APIClient


class CreateUserResponse(TypeDict):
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

    def create_user_api(self, response: CreateUserResponse) -> Response:
        """
             Метод выполняет создание пользователя.
             :param response:
             :param request: Словарь с email, password, lastName, firstName, middleName.
             :return: Ответ от сервера в виде объекта httpx.Response
        """
        return self.post("/api/v1/users", json=response)
