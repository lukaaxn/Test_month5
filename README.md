# Тестовое задание
# Python/Django разработчик
# Тема: разработка REST API для простого блога

# Как запустить :

1. Клонируйте репозиторий:
   ```bash
   git clone <your-repo-url>
   cd <папка-проекта>
   ```
2. Создайте виртуальное окружение и активируйте его:
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```
3. Установите зависимости:
   ```bash
   pip install django djangorestframework djangorestframework-simplejwt drf-yasg
   ```
4. Примените миграции:
   ```bash
   python3 manage.py migrate
   ```
5. Создайте суперпользователя:  (необязательно)
   ```bash
   python3 manage.py createsuperuser
   ```
6. Запустите сервер:
   ```bash
   python3 manage.py runserver
   ```

# Документация
- Swagger: http://localhost:8000/swagger/
- ReDoc:   http://localhost:8000/redoc/

# Что реализовано
- Регистрация/логин через JWT (см. /api/v1/token/)
- CRUD для постов (только автор может менять/удалять свои)
- Комментарии к постам (только авторизованные)
- Гости могут только читать опубликованные посты
- Права доступа и валидация через DRF
- Автогенерируемая документация

# Примеры эндпоинтов
- `POST   /api/v1/token/` — получить JWT токен
- `POST   /api/v1/token/refresh/` — обновить JWT токен
- `GET    /api/v1/posts/` — список постов (пагинация)
- `POST   /api/v1/posts/` — создать пост (только авторизованный)
- `GET    /api/v1/posts/{id}/` — подробный просмотр поста
- `PUT/DELETE /api/v1/posts/{id}/` — изменить/удалить (только автор)
- `POST   /api/v1/posts/{id}/comments/` — добавить комментарий
- `GET    /api/v1/posts/{id}/comments/` — список комментариев
