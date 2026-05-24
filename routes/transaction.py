from flask import Blueprint, request

from services.transaction_service import (
    add_transaction_service,
    get_transactions_service,
    delete_transaction_service,
    update_transaction_service
)

transaction_bp = Blueprint(
    'transaction_bp',
    __name__
)

@transaction_bp.route(
    '/transactions',
    methods=['POST']
)
def add_transaction():

    data = request.get_json()

    response, status = add_transaction_service(data)

    return response, status


@transaction_bp.route(
    '/transactions',
    methods=['GET']
)
def get_transactions():

    response, status = get_transactions_service()

    return response, status

@transaction_bp.route(
    '/transactions/<int:transaction_id>',
    methods=['DELETE']
)
def delete_transaction_route(transaction_id):

    response, status = delete_transaction_service(transaction_id)

    return response, status


@transaction_bp.route(
    '/transactions/<int:transaction_id>',
    methods=['PUT']
)
def update_transaction_route(transaction_id):

    data = request.get_json()

    response, status = update_transaction_service(
        transaction_id,
        data
    )

    return response, status

