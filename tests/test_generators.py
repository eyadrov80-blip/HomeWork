import pytest

from src.generators import card_number_generator, filter_by_currency, transaction_descriptions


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


@pytest.mark.parametrize(
    'start_num, end_num, result',
    [
        (0, 3, ['0000 0000 0000 0000', '0000 0000 0000 0001', '0000 0000 0000 0002', '0000 0000 0000 0003']),
        (3, 0, ['0000 0000 0000 0003', '0000 0000 0000 0002', '0000 0000 0000 0001', '0000 0000 0000 0000']),
    ],
)
def test_card_number_generator(start_num, end_num, result):
    generator = card_number_generator(start_num, end_num)
    assert next(generator) == result[0]
    assert next(generator) == result[1]
    assert next(generator) == result[2]
    assert next(generator) == result[3]
    with pytest.raises(StopIteration):
        next(generator)


@pytest.mark.parametrize('start_num, end_num', [(-1, 0), (10_000_000_000_000_000, 0)])
def test_card_number_generator_err(start_num, end_num):
    generator = card_number_generator(start_num, end_num)
    with pytest.raises(ValueError):
        next(generator)
