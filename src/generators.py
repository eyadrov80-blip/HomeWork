from typing import Any, Dict, Generator, List


# fmt: off
def filter_by_currency(transactions: List[Dict[str, Any]],
                       currency_code: str) -> Generator[dict[str, Any], Any, None]:
    '''
    Возвращает итератор, который поочередно выдает транзакции, где валюта операции соответствует заданной.
    :param transactions: список словарей, представляющих транзакции, в формате:
        [   {   "id": 939719570,
                "state": "EXECUTED",
                "date": "2018-06-30T02:08:58.425572",
                "operationAmount": {"amount": "9824.07", "currency": {"name": "USD", "code": "USD"}},
                "description": "Перевод организации",
                "from": "Счет 75106830613657916952",
                "to": "Счет 11776614605963066702"                           },   ...     ]
    :param currency_code: значение для фильтрации по ключу code
    :return: Итератор (Словарь) соответствующий ключу
    '''
# fmt: on
    for operation in transactions:
        amount_currency = operation['operationAmount']
        currency = amount_currency['currency']
        if currency['code'] == currency_code:
            yield operation


def transaction_descriptions(transactions: List[Dict[str, Any]]) -> Generator[str]:
    '''
    Возвращает описание каждой операции по очереди.
    :param transactions: список словарей, представляющих транзакции, в формате:
        [   {   "id": 939719570,
                "state": "EXECUTED",
                "date": "2018-06-30T02:08:58.425572",
                "operationAmount": {"amount": "9824.07", "currency": {"name": "USD", "code": "USD"}},
                "description": "Перевод организации",
                "from": "Счет 75106830613657916952",
                "to": "Счет 11776614605963066702"                           },   ...     ]
    :return: Дескриптор операции (Строка)
    '''
    for operation in transactions:
        yield operation['description']
