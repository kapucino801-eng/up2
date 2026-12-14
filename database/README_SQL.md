# Структура базы данных SQLite

База данных проекта — `taskbox.db`. Она создаётся автоматически при старте FastAPI через `Base.metadata.create_all()` в `app/main.py`; вручную выполнять SQL-файл для обычного запуска не нужно.

В базе ровно три основные таблицы:

- `users` — учётные записи; хранится только Argon2-хеш пароля.
- `tasks` — задачи; `user_id` связывает каждую задачу с владельцем.
- `auth_sessions` — серверные сессии; хранится SHA-256-хеш случайного токена, а не сам токен.

Связи: `users.id` → `tasks.user_id` и `users.id` → `auth_sessions.user_id` (один ко многим). Внешние ключи включены для каждого SQLite-соединения; удаление пользователя каскадно удаляет его задачи и сессии. API не предоставляет удаление пользователя — каскад указан для целостности БД.

`schema.sql` — читаемое SQL-представление структуры для проверки преподавателем. Источник истины при запуске приложения — ORM-модели в `app/users/models.py`, `app/tasks/models.py`, `app/auth/models.py`.

Проверить фактическую структуру созданной БД в Git Bash:

```bash
python -c "import sqlite3; c=sqlite3.connect('taskbox.db'); print(*c.execute(\"SELECT name, sql FROM sqlite_master WHERE type IN ('table','index') AND name NOT LIKE 'sqlite_%' ORDER BY type,name\"), sep='\\n'); c.close()"
```
