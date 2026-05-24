from models.transaction_model import (
    create_transaction,
    get_all_transactions,
    delete_transaction,
    update_transaction
)


def add_transaction_service(data):

    title = data.get('title')
    amount = data.get('amount')

    if not title:
        return {
            "error": "Title is required"
        }, 400

    if amount is None:
        return {
            "error": "Amount is required"
        }, 400

    create_transaction(title, amount)

    return {
        "message": "Transaction created"
    }, 201


def get_transactions_service():

    return get_all_transactions(), 200


def delete_transaction_service(transaction_id):

    delete_transaction(transaction_id)

    return {
        "message": "Transaction deleted"
    }, 200


def update_transaction_service(transaction_id, data):

    title = data.get('title')
    amount = data.get('amount')

    update_transaction(
        transaction_id,
        title,
        amount
    )

    return {
        "message": "Transaction updated"
    }, 200