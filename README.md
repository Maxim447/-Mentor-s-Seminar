# Shorturl_app (Сервис сокращения URL)
## Инструкция по локальному запуску
### Требования:
1. Python 3.8+
2. Docker

### Запуск с Docker
```txt
cd shorturl_app
docker volume create shorturl_data
docker build -t <your_username>/shorturl-service:latest .
docker run -d -p 8080:8080 -v shorturl_data:/app/data <your_username>/shorturl-service:latest
```

### Запуск без Docker
```txt
cd shorturl_app
pip install -r requirements.txt
uvicorn main:app --reload --port 8080
```

### Docs
- http://localhost:8080/docs

### Postman коллекция
- [shorturl_app/postman/collection.json](https://github.com/Maxim447/-Mentor-s-Seminar/blob/final-hw/shorturl_app/postman/collection.json)

### Ссылки
- [docker hub](https://hub.docker.com/repository/docker/maxim777/shorturl-service/general)

# Todo_app (TODO-сервис)
## Инструкция по локальному запуску
### Требования:
1. Python 3.8+
2. Docker

### Запуск с Docker
```txt
cd todo_app
docker volume create todo_data
docker build -t <your_username>/todo-service:latest .
docker run -d -p 8081:8081 -v todo_data:/app/data <your_username>/todo-service:latest
```

### Запуск без Docker
```txt
cd todo_app
pip install -r requirements.txt
uvicorn main:app --reload --port 8081
```

### Docs
- http://localhost:8081/docs

### Postman коллекция
- [shorturl_app/postman/collection.json](https://github.com/Maxim447/-Mentor-s-Seminar/blob/final-hw/todo_app/postman/collection.json)

### Ссылки
- [docker hub](https://hub.docker.com/repository/docker/maxim777/todo-service/general)
