from clients.exercises.exercises_client import get_exercises_client
from clients.private_http_builder import AuthenticationUserDict
from clients.users.public_users_client import get_public_user_client, CreateUserRequestDict
from tools.fakers import get_random_email

public_user_client = get_public_user_client()

# инициализируем запрос на создание пользователя
create_user_request = CreateUserRequestDict(
    email= get_random_email(),
    password = "string",
    lastName= "string",
    firstName= "string",
    middleName= "string"
)

# отправляем POST запрос на создание пользователя
create_user_response = public_user_client.create_user(create_user_request)

authentication_user = AuthenticationUserDict(
    email= create_user_request["email"],
    password = create_user_request["password"]
)

exercises_client = get_exercises_client(authentication_user)

exercises_client.get_exercise_api()