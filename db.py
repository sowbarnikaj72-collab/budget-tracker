import sqlite3

def init_db():
      connection = sqlite3.connect('budget.db')
      cursor= connection.cursor()

      cursor.execute('''CREATE TABLE IF NOT EXISTS transactions(
      id INTEGER PRIMARY KEY AUTOINCREMENT,
      date TEXT NOT NULL,
      type TEXT NOT NULL,
      category TEXT NOT NULL,
      amount REAL NOT NULL,
      note TEXT  )
       ''')

      connection.commit()
      connection.close()

init_db()


