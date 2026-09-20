from clients.courses.courses_client import get_courses_client, CreateCourseRequestDict
from clients.exercises.exercises_client import get_exercises_client, CreateExerciseRequestDict
from clients.files.files_client import get_files_client, CreateFileRequestDict
from clients.private_http_builder import AuthenticationUserDict
from clients.users.private_users_client import get_private_user_client
from clients.users.public_users_client import get_public_user_client, CreateUserRequestDict
from tools.fakers import get_random_email

public_user_client = get_public_user_client()

# инициализируем запрос на создание пользователя
create_user_request = CreateUserRequestDict(
    email=get_random_email(),
    password="string",
    lastName="string",
    firstName="string",
    middleName="string"
)

# отправляем POST запрос на создание пользователя
create_user_response_data = public_user_client.create_user(create_user_request)

authentication_user = AuthenticationUserDict(
    email=create_user_request["email"],
    password=create_user_request["password"]
)
# Авторизация пользователя
private_user_client = get_private_user_client(authentication_user)
# Отправляем GET запрос на получение данных пользователя
get_user_response_data = private_user_client.get_user(create_user_response_data['user']['id'])
print("Get user data:", get_user_response_data)

file_client = get_files_client(authentication_user)
course_client = get_courses_client(authentication_user)
exercises_client = get_exercises_client(authentication_user)

# Загружаем файл
create_file_request = CreateFileRequestDict(
    filename="image.png",
    directory="courses",
    upload_file="./test_data/kotik.jpg"
)

create_file_response = file_client.create_file(create_file_request)
print('Create file data:', create_file_response)

create_course_request = CreateCourseRequestDict(
    title="Python",
    maxScore=100,
    minScore=10,
    description="Python API course",
    estimatedTime="2 weeks",
    previewFileId=create_file_response['file']['id'],
    createdByUserId=create_user_response_data['user']['id']
)
create_course_response = course_client.create_course(create_course_request)
print("Create course data:", create_course_response)


create_exercise_request = CreateExerciseRequestDict(
    title="Exercise 1",
    courseId=create_course_response['course']['id'],
    maxScore=5,
    minScore=1,
    orderIndex=0,
    description="Exercise 1",
    estimatedTime="5 minutes"
)
exercises_client_response = exercises_client.create_exercise(create_exercise_request)
print("Create exercise data:", exercises_client_response)

