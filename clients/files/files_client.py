from typing import TypedDict

from httpx import Response

from clients.api_client import APIClient
from clients.private_http_builder import AuthenticationUserDict, get_private_http_client


class CreateFileRequestDict(TypedDict):
    filename: str | None
    directory: str | None
    upload_file: str | None


class FilesClient(APIClient):
    """
        Клиент для работы с /api/v1/files
    """
    def get_files_api(self, file_id: str) -> Response:
        """
        Метод получения файла.

        :param file_id: Идентификатор файла.
        :return: Ответ от сервера в виде объекта httpx.Response
        """
        return self.get(f'/api/v1/files{file_id}')

    def create_file_api(self, request: CreateFileRequestDict) -> Response:
        """Метод создания файла.

        :param request: Словарь с filename, directory, upload_file.
        :return: Ответ от сервера в виде объекта httpx.Response
        """
        return self.post('/api/v1/files', data=request,
                         files= {"upload_file": open(request['upload_file'], "rb")})

    def delete_file_api(self, file_id: str) -> Response:
        """Метод удаления файла.

        :param file_id: Идентификатор файла
        :return: Ответ от сервера в виде объекта httpx.Response"""
        return self.delete(f'/api/v1/files{file_id}')

    def create_file(self, request: CreateFileRequestDict) -> Response:
        response_data = self.create_file_api(request)
        return response_data.json()


def get_files_client(user: AuthenticationUserDict) -> FilesClient:
    """
    Функция создает экземпляр PublicUsersClient уже с настроенным HTTP-клиентом.
    :return: Готовый к пользованию PublicUsersClient
    """
    return FilesClient(get_private_http_client(user))


