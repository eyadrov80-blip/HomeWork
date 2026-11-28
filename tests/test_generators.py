import pytest

from src.generators import filter_by_currency, transaction_descriptions


def test_filter_by_currency_USD(transactions):
    generator = filter_by_currency(transactions, 'USD')
    assert next(generator) == transactions[0]
    assert next(generator) == transactions[1]
    assert next(generator) == transactions[3]
    with pytest.raises(StopIteration):
        next(generator)


def test_filter_by_currency_RUB(transactions):
    generator = filter_by_currency(transactions, 'RUB')
    assert next(generator) == transactions[2]
    assert next(generator) == transactions[4]
    with pytest.raises(StopIteration):
        next(generator)


def test_filter_by_currency_EU(transactions):
    generator = filter_by_currency(transactions, 'EU')
    with pytest.raises(StopIteration):
        next(generator)


def test_filter_by_currency_(transactions):
    generator = filter_by_currency(transactions, '')
    with pytest.raises(StopIteration):
        next(generator)

def test_transaction_descriptions(transactions):
    generator = transaction_descriptions(transactions)
    assert next(generator) == transactions[0]['description']
    assert next(generator) == transactions[1]['description']
    assert next(generator) == transactions[2]['description']
    assert next(generator) == transactions[3]['description']
    assert next(generator) == transactions[4]['description']
    with pytest.raises(StopIteration):
        next(generator)