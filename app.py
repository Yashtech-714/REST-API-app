from flask import Flask
from routes.transaction import transaction_bp
from database import get_db_connection

app = Flask(__name__)
app.register_blueprint(transaction_bp)

def create_tables():
    conn = get_db_connection()
    
    conn.execute('''
            CREATE TABLE IF NOT EXISTS transactions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                amount REAL NOT NULL
            )
    ''')
    
    conn.commit()
    conn.close()

create_tables()

if __name__ == '__main__':
    app.run(debug=True)