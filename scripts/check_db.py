"""Проверяет наличие обязательных таблиц и внешних ключей в taskbox.db."""
import sqlite3
from pathlib import Path

path = Path(__file__).resolve().parents[1] / "taskbox.db"
if not path.exists():
    raise SystemExit("База taskbox.db не найдена. Сначала запустите приложение один раз.")

with sqlite3.connect(path) as connection:
    connection.execute("PRAGMA foreign_keys=ON")
    tables = {row[0] for row in connection.execute(
        "SELECT name FROM sqlite_master WHERE type='table'"
    )}
    required = {"users", "tasks", "auth_sessions"}
    missing = required - tables
    if missing:
        raise SystemExit(f"Не найдены таблицы: {', '.join(sorted(missing))}")
    for table in sorted(required):
        print(f"\n[{table}]")
        for row in connection.execute(f"PRAGMA table_info({table})"):
            print(f"  {row[1]} | {row[2]} | NOT NULL={bool(row[3])} | PK={bool(row[5])}")
        for row in connection.execute(f"PRAGMA foreign_key_list({table})"):
            print(f"  FK: {row[3]} -> {row[2]}.{row[4]}")
print("\nOK: все обязательные таблицы найдены.")
