import sqlite3

from app.models import Actor


class ActorManager():

    def __init__(self, db_name: str, table_name: str) -> None:
        self._conn = sqlite3.connect(db_name)
        self.table_name = table_name

    def create(self, first_name: str, last_name: str) -> Actor:
        cursor = self._conn.execute(
            f"INSERT INTO {self.table_name} "
            f"(first_name, last_name) VALUES (?, ?)",
            (first_name, last_name),
        )
        self._conn.commit()
        return Actor(
            id=cursor.lastrowid,
            first_name=first_name,
            last_name=last_name,
        )

    def all(self) -> list:
        cursor = self._conn.execute(
            f"SELECT * FROM {self.table_name};"
        )
        return [Actor(*row) for row in cursor]

    def update(
        self, pk: int, new_first_name: str, new_last_name: str
    ) -> Actor:
        self._conn.execute(
            f"UPDATE {self.table_name} "
            f"SET first_name=?, last_name=? WHERE id=?",
            (new_first_name, new_last_name, pk),
        )
        self._conn.commit()

    def delete(self, pk: int) -> Actor:
        self._conn.execute(
            f"DELETE FROM {self.table_name} WHERE id=?",
            (pk,),
        )
        self._conn.commit()
