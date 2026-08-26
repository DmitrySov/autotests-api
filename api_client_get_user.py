import email

from clients.private_http_builder import AuthenticationUserDict
from clients.users.private_users_client import get_private_user_client
from clients.users.public_users_client import get_public_user_client, CreateUserRequestDict
from tools.fakers import get_random_email

# инициализируем клиент PublicUsersClient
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
create_user_response = public_user_client.create_user_api(create_user_request)
create_user_response_data = create_user_response.json()
print("Create user data:", create_user_response_data)

# Инициализируем пользовательские данные для аутентификации
authentication_user = AuthenticationUserDict(
    email= create_user_request['email'],
    password= create_user_request['password']
)

# Инициализируем клиент PrivateUsersClient
private_user_client = get_private_user_client(authentication_user)

# Отправляем GET запрос на получение данных пользователя
get_user_response = private_user_client.get_users_api(create_user_response_data['user']['id'])
get_user_response_data = get_user_response.json()
print("Get user data:", get_user_response_data)

