from database import get_db_connection


def create_transaction(title, amount):

    conn = get_db_connection()

    conn.execute(
        '''
        INSERT INTO transactions(title, amount)
        VALUES (?, ?)
        ''',
        (title, amount)
    )

    conn.commit()

    conn.close()


def get_all_transactions():

    conn = get_db_connection()

    rows = conn.execute(
        'SELECT * FROM transactions'
    ).fetchall()

    conn.close()

    return [dict(row) for row in rows]


def delete_transaction(transaction_id):

    conn = get_db_connection()

    conn.execute(
        'DELETE FROM transactions WHERE id = ?',
        (transaction_id,)
    )

    conn.commit()

    conn.close()


def update_transaction(transaction_id, title, amount):

    conn = get_db_connection()

    conn.execute(
        '''
        UPDATE transactions
        SET title = ?, amount = ?
        WHERE id = ?
        ''',
        (title, amount, transaction_id)
    )

    conn.commit()

    conn.close()