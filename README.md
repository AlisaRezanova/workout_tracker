# Workout Tracker
REST API сервис для ведения тренировок и занятий спортом

---
## Технологический стек

* **Язык разработки:** Python 3.10
* **Фреймворк:** Django 5.2 / Django REST Framework
* **База данных:** postgresql
* **Контейнеризация:** Docker / Docker Compose

---

## Функциональность
- Регистрация и авторизация через JWT
- Создание и управление тренировками
- Добавление упражнений к тренировкам
- Планирование тренировок по дате
- Логирование выполненных тренировок

## API эндпоинты

### Авторизация
| Метод | URL | Описание |
|-------|-----|----------|
| POST | /api/users/ | Регистрация |
| POST | /api/token/ | Получить токен |
| POST | /api/token/refresh/ | Обновить токен |
| POST | /api/token/blacklist/ | Выход |

### Тренировки
| Метод | URL                            | Описание                         |
|-------|--------------------------------|----------------------------------|
| GET | /api/workouts/workout/         | Список тренировок                |
| POST | /api/workouts/workout/         | Создать тренировку               |
| GET | /api/workouts/workout/<int:pk> | Детали тренировки                |
| PUT    | /api/workouts/workout/<int:pk> | Обновить тренировку              |
| PATCH  | /api/workouts/workout/<int:pk> | Частично обновить                |
| DELETE | /api/workouts/workout/<int:pk> | Удалить тренировку               |
| GET | /api/workouts/exercises/       | Список упражнений                |
| POST | /api/workouts/exercises/       | Создать упражнение               |
| GET | /api/workouts/exercises/<int:pk> | Детали упражнения                |
| PUT    | /api/workouts/exercises/<int:pk> | Обновить упражнение              |
| PATCH  | /api/workouts/exercises/<int:pk> | Частично обновить                |
| DELETE | /api/workouts/exercises/<int:pk> | Удалить упражнение               |
| GET | /api/workouts/workoutlog/      | Список учета тренировок          |
| POST | /api/workouts/workoutlog/      | Создать учет тренировки          |
| GET | /api/workouts/workoutlog/<int:pk> | Детали учета тренировки          |
| PUT    | /api/workouts/workoutlog/<int:pk> | Обновить учет тренировки         |
| PATCH  | /api/workouts/workoutlog/<int:pk> | Частично обновить                |
| DELETE | /api/workouts/workoutlog/<int:pk> | Удалить учет тренировки          |
| GET | /api/workouts/workoutex/       | Список упражнений в тренировке   |
| POST | /api/workouts/workoutex/       | Добавить упражнение в тренировку |
| GET | /api/workouts/workoutex/<int:pk> | Детали упражнения в тренировке   |
| PUT    | /api/workouts/workoutex/<int:pk> | Обновить упражнение в тренировку |
| PATCH  | /api/workouts/workoutex/<int:pk> | Частично обновить                |
| DELETE | /api/workouts/workoutex/<int:pk> | Удалить  упражнение в тренировку         |

## Быстрый запуск через Docker

### 1. Клонирование репозитория
```
git clone 
```

### 2. Пример файла .env
```
SECRET_KEY='...'
ALLOWED_HOSTS=...
DEBUG=...
DB_NAME=...
DB_USER=...
DB_PASSWORD=...
DB_HOST=...
DB_PORT=...
```

### 3. Сборка и запуск контейнера
```
docker-compose up --build
```

### 4. Выполнение миграций и создание суперпользователя
```
docker-compose exec web python manage.py migrate
docker-compose exec web python manage.py createsuperuser
```
* Проект доступен по адресу: http://localhost:8000/
* Админ-панель Django: http://localhost:8000/admin/