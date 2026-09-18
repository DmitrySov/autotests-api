from idlelib import query
from typing import TypedDict

from httpx import Response

from clients.api_client import APIClient
from clients.private_http_builder import AuthenticationUserDict, get_private_http_client
from httpx_create_user import response

class Exercise(TypedDict):
    id: str
    title: str
    courseId: str
    maxScore: int
    minScore: int
    orderIndex: int
    description: str
    estimatedTime: str

class GetExercisesResponseDict(TypedDict):
    exercise: list[Exercise]

class GetExercisesQueryDict(TypedDict):
    """
    Описание структуры запроса на получение списка упражнений курса.
    """
    courseId: str


class CreateExerciseRequestDict(TypedDict):
    """
    Описание структуры для создания задания
    """
    title: str
    courseId: str
    maxScore: int
    minScore: int
    orderIndex: int
    description: str
    estimatedTime: str


class UpdateExerciseRequestDict(TypedDict):
    """
    Описание структуры для обновления задания
    """
    title: str
    maxScore: int
    minScore: int
    orderIndex: int
    description: str
    estimatedTime: str



class ExercisesClient(APIClient):
    """
    Клиент для работы с /api/v1/exercises
    """
    def get_exercises_api(self, query : GetExercisesQueryDict) -> Response:
        """
        Метод получения списка заданий.
        :param query: Словарь с courseId.
        :return: Ответ от сервера в виде объекта httpx.Response
        """
        return self.get("/api/v1/exercises", params=query)

    def get_exercise_api(self, exercise_id) -> Response:
        """
        Метод для получения информации о задании
        :param exercise_id: Индентификатор задания
        :return: Ответ от сервера в виде объекта httpx.Response
        """
        return self.get(f"/api/v1/exercise{exercise_id}")

    def create_exercise_api(self, request : CreateExerciseRequestDict) -> Response:
        """
        Метод для создания задания
        :param request: Словарь с title, courseId, maxScore, minScore, orderIndex, description, estimatedTime
        :return: Ответ от сервера в виде объекта httpx.Response
        """
        return self.post("/api/v1/exercises", json=request)

    def update_exercise_api(self, exercise_id, request : UpdateExerciseRequestDict) -> Response:
        """
        Метод для обновления задания
        :param exercise_id: индентификатор задания
        :param request: Слова title, maxScore, minScore, orderIndex, description, estimatedTime
        :return: Ответ от сервера в виде объекта httpx.Response
        """
        return self.patch(f"/api/v1/exercise{exercise_id}", json=request)

    def delete_exercise_api(self, exercise_id) -> Response:
        """
        Метод удаления задания
        :param exercise_id: Индентификатор задания
        :return: Ответ от сервера в виде объекта httpx.Response
        """
        return self.delete(f"/api/v1/exercise{exercise_id}")

    def get_exercises(self, query: GetExercisesQueryDict) -> GetExercisesResponseDict:
        response_data = self.get_exercise_api(query)
        return response_data.json()

    def get_exercise(self, exercise_id: str) -> Response:
        response_data = self.get_exercise_api(exercise_id)
        return response_data.json()

    def create_exercise(self, request : CreateExerciseRequestDict) -> GetExercisesResponseDict:
        response_data = self.get_exercises_api(request)
        return response_data.json()

    def update_exercise(self, exercise_id: str, request: UpdateExerciseRequestDict) -> GetExercisesResponseDict:
        response_data = self.update_exercise_api(exercise_id, request)
        return response_data.json()


def get_exercises_client(user: AuthenticationUserDict) -> ExercisesClient:
    """
    Функция создает экземпляр PublicUsersClient уже с настроенным HTTP-клиентом.
    :return: Готовый к пользованию PublicUsersClient
    """
    return ExercisesClient(get_private_http_client(user))



