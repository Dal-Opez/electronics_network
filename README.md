# Электронная торговая сеть

Django REST API для управления сетью электронных торговых точек.

## Технологии

- Python 3.11+
- Django 5.2
- Django REST Framework
- PostgreSQL
- JWT аутентификация
- Docker

## Установка

1. Клонируйте репозиторий:
```bash
git clone <repository-url>
cd electronic-network
```

2. Создайте файл .env:

DEBUG=True
SECRET_KEY=your-secret-key
DB_NAME=electronic_network
DB_USER=postgres
DB_PASSWORD=password
DB_HOST=localhost
DB_PORT=5432

3. Установите зависимости:
```bash
poetry install
```

4. Примените миграции:
```bash
python manage.py migrate
```

5. Создайте суперпользователя:
```bash
python manage.py createsuperuser
```

6. Запустите сервер:
```bash
python manage.py runserver
```

7. Тестирование:
```bash
python manage.py test network.tests
```

## API Endpoints
- POST /users/login/ - Получение JWT токена

- GET /network/nodes/ - Список звеньев сети

- GET /network/products/ - Список продуктов

- GET /network/contacts/ - Список контактов

## Модели
- Contact: Контактная информация

- Product: Информация о продуктах

- NetworkNode: Звенья сети (заводы, розничные сети, ИП)

## Админ-панель
- Доступна по адресу: /admin/

Функции админки:

- Управление всеми моделями

- Очистка задолженности

- Фильтрация по городу

- Ссылки на поставщиков