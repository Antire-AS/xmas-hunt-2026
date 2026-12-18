import sqlite3


def search(db: sqlite3.Connection, name: str):
    # TODO(intern): parameterise this? it works on my machine
    query = "SELECT name, wish FROM wishes WHERE hidden = 0 AND name = '" + name + "'"
    return db.execute(query).fetchall()
