# Лабораторная работа № 8 — Сборка и публикация Docker-образов

**Выполнил:** Джараян Арег. **Уровень:** базовый, вариант № 2 — Python (FastAPI), образ `python:3.11-alpine`, реестр GHCR.

Простое веб-приложение с маршрутами `/` и `/health`. Файл `Dockerfile` использует двухэтапную сборку (multi-stage) и запуск от пользователя без прав администратора. В `.dockerignore` исключены лишние файлы.

## Проверка

```bash
pip install -r requirements.txt
python -m unittest discover -s tests -v
docker build -t lab8-cicd:local .
docker run --rm -d --name lab8-local -p 8000:8000 lab8-cicd:local
curl http://localhost:8000/health
docker stop lab8-local
```

## Автоматическая публикация

При `push` в `main` GitHub Actions проверяет тесты, собирает Docker-образ, использует кэш слоёв и публикует его в GitHub Container Registry:

`ghcr.io/aregdz/lab8-cicd:latest` и `ghcr.io/aregdz/lab8-cicd:sha-<короткий-хеш>`.

При отправке Git-тега вида `v1.0.0` создаётся версия с соответствующей меткой. В pull request образ собирается без публикации. Для публикации используется встроенный `GITHUB_TOKEN`.

**Проверка публикации:** вкладка Actions, рабочий процесс «Lab 8 - Docker Build and Publish». Пакет доступен через раздел Packages аккаунта после успешной публикации.
