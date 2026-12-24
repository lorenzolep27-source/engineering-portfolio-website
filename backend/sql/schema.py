import sqlite3

def schema(project: str, database: str):
    conn = sqlite3.connect(database)
    cursor = conn.cursor()
    
    # Running sql command to create project table
    cursor.execute(
        f'CREATE TABLE IF NOT EXISTS "{project}" (id INTEGER PRIMARY KEY, title TEXT NOT NULL, details TEXT NOT NULL);',
        )

    conn.commit()
    conn.close()