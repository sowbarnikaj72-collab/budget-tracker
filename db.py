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


def add_transaction(date,type_,category,amount,note):      
      connection=sqlite3.connect('budget.db')   
      cursor=connection.cursor()   
      cursor.execute(
            "insert into transactions (date,type,category,amount,note) VALUES (?,?,?,?,?)",(date,type_,category,amount,note)
      )
      connection.commit()
      connection.close()
      
    
init_db()
