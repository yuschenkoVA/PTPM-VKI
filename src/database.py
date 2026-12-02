import sqlite3

class DatabaseRepository:
    def __init__(self, db_path=":memory:"):
        self.conn = sqlite3.connect(db_path)
        self.conn.row_factory = sqlite3.Row
        self._create_table()

    def _create_table(self):
        self.conn.execute("""
            CREATE TABLE IF NOT EXISTS comments (
                id INTEGER PRIMARY KEY,
                name TEXT NOT NULL,
                message TEXT NOT NULL,
                CHECK(length(name) <= 256),
                CHECK(length(message) <= 8096)
            )
        """)
        self.conn.commit()

    def _validate(self, username, message):
        if not isinstance(username, str) or not isinstance(message, str):
            raise TypeError("username и message должны быть строками")
        if len(username) > 256:
            raise ValueError("Логин превышает 256 символов")
        if len(message) > 8096:
            raise ValueError("Сообщение превышает 8096 символов")

    def get_by_id(self, comment_id: int):
        cur = self.conn.execute("SELECT * FROM comments WHERE id = ?", (comment_id,))
        row = cur.fetchone()
        return dict(row) if row else None

    def get_by_name(self, username: str):
        cur = self.conn.execute("SELECT * FROM comments WHERE name = ?", (username,))
        return [dict(row) for row in cur.fetchall()]

    def add(self, comment_id: int, username: str, message: str) -> bool:
        self._validate(username, message)


        if self.get_by_id(comment_id) is not None:
            raise sqlite3.IntegrityError(f"Запись с ID {comment_id} уже существует")

        self.conn.execute(
            "INSERT INTO comments (id, name, message) VALUES (?, ?, ?)",
            (comment_id, username, message)
        )
        self.conn.commit()
        return True

    def update(self, comment_id: int, new_message: str) -> bool:
        if not isinstance(new_message, str):
            raise TypeError("Сообщение должно быть строкой")
        if len(new_message) > 8096:
            raise ValueError("Сообщение превышает 8096 символов")


        if self.get_by_id(comment_id) is None:
            return False

        self.conn.execute("UPDATE comments SET message = ? WHERE id = ?", (new_message, comment_id))
        self.conn.commit()
        return True

    def delete(self, comment_id: int) -> bool:
        cur = self.conn.execute("DELETE FROM comments WHERE id = ?", (comment_id,))
        self.conn.commit()
        return cur.rowcount > 0

    def close(self):
        self.conn.close()