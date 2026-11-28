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


def format_card_number(number: int) -> str:
    '''
    Форматирует одно число в вид 'XXXX XXXX XXXX XXXX'.
    :param number: целое число (0 … 9 999 999 999 999 999)
    :return: строка с группами по 4 цифры
    '''
    s = f"{number:016d}"                     # 16 цифр, ведущие нули
    return " ".join(s[i:i + 4] for i in range(0, 16, 4))


def card_number_generator(start_number: int, end_number: int) -> Generator[str, Any, None]:
    '''
    Генератор номера банковских карт в формате XXXX XXXX XXXX XXXX.
    Диапазон от 0000 0000 0000 0001 до 9999 9999 9999 9999.
    :param start_number: начальное значение для генерации
    :param end_number: конечное значение для генерации
    :return: Строка в формате 'XXXX XXXX XXXX XXXX'
    '''
    if start_number > end_number:
        inx = -1
    else:
        inx = 1

    for num in range(start_number, end_number + inx, inx):
        if not (0 <= num <= 9_999_999_999_999_999):
            raise ValueError  # ("Число должно помещаться в 16 цифр")
        else:
            yield format_card_number(num)
