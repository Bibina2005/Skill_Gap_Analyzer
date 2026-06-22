import sqlite3

def init_db():
    conn=sqlite3.connect('skillgap.db')

    conn.execute('''
                 CREATE TABLE IF NOT EXISTS analyze(
                 id INTEGER PRIMARY KEY AUTOINCREMENT,
                 role TEXT,
                 score INTEGER)
                 '''
                 )
    conn.commit()
    conn.close()