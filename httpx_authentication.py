import httpx  # Импортируем библиотеку httpx


# Иннициализирем JSON-данные, которые будем отправлять при аутентификации
login_payload = {
    "email": "user1234@example.com",
    "password": "string"
}

# Выполняем POST-запрос на аутентификацию /api/v1/authentication/login
login_response = httpx.post("http://localhost:8000/api/v1/authentication/login", json=login_payload)
login_response_data = login_response.json()
# Выводим полученые токены
print("login response:", login_response.json())
print("Status Code:", login_response.status_code)

get_access_token = {"Authorization": f"Bearer {login_response_data['token']['accessToken']}"}

get_response = httpx.get("http://localhost:8000/api/v1/users/me", headers=get_access_token)

print("login response:", get_response.json())
print("Status Code:", get_response.status_code)