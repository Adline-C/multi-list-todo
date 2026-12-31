import sqlite3
def init_db():
    conn = sqlite3.connect('todo.db')
    cursor=conn.cursor()
    cursor.execute("PRAGMA foreign_keys = ON")
    cursor.execute(''' CREATE TABLE IF NOT EXISTS lists
    ( id INTEGER PRIMARY KEY, name TEXT NOT NULL)
    ''')
    cursor.execute(''' CREATE TABLE IF NOT EXISTS items (id INTEGER PRIMARY KEY, list_id INTEGER NOT NULL, name TEXT NOT NULL, priority TEXT NOT NULL, done INTEGER NOT NULL DEFAULT 0, FOREIGN KEY (list_id) REFERENCES lists(id) ON DELETE CASCADE)''')
    cursor.execute('''SELECT COUNT(*) FROM lists''')
    count = cursor.fetchone()[0]
    if count == 0:
        cursor.executemany('''INSERT INTO lists (id,name) VALUES (?,?)''', [(1,'Groceries'),(2,'Work'),(3,'Personal')])
        cursor.executemany('''INSERT INTO items (id,list_id,name,priority,done) VALUES (?,?,?,?,?)''', [(1,1,'Buy Milk','low',0),(2,1,'Buy Eggs','medium',0),(3,2,'Report','high',0),(4,3,'Submit Assignment','high',0),(5,3,'Do Laundry','medium',0)])
    conn.commit()
    conn.close()

if __name__ == '__main__':
    init_db()