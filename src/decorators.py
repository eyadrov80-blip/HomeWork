import functools
import logging
import sys
from typing import Any, Callable, Optional, TypeVar


F = TypeVar("F", bound=Callable[..., Any])


def _make_logger(filename: Optional[str]) -> logging.Logger:
    '''
    Логгер для декоратора с использованием встроенного модуля logging
    :param filename: путь к файлу логов. Если None — логи
            направляются в stdout.
    :return: logging.Logger: настроенный логгер с одним обработчиком.
    '''
    # Создадим структуру для модуля logging с названием "log_func"
    logger = logging.getLogger("log_func")
    # Установим уровень сообщений INFO
    logger.setLevel(logging.INFO)
    # Настроим чтобы сообщения обрабатывались только в одном логгере
    logger.propagate = False
    # Добавим очистку заголовка, чтобы повторные вызовы не дублировали записи
    logger.handlers.clear()

    # Формат вывода
    formatter = logging.Formatter(
        "%(asctime)s - %(levelname)s - %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )

    # Точка вывода
    if filename is not None:  # Со
        handler: logging.Handler = logging.FileHandler(filename, encoding="utf-8")
    else:
        handler = logging.StreamHandler(sys.stdout)

    handler.setFormatter(formatter)
    logger.addHandler(handler)
    return logger


def _format_params(args: tuple[Any, ...], kwargs: dict[str, Any]) -> str:
    """Собрать входные параметры функции в строку для лога.

    Args:
        args: позиционные аргументы вызываемой функции.
        kwargs: именованные аргументы вызываемой функции.

    Returns:
        str: строка вида '1, key=2' или пустая строка, если
            аргументов не было.
    """
    parts = [repr(a) for a in args]
    parts += [f"{k}={v!r}" for k, v in kwargs.items()]
    return ", ".join(parts)


def log(filename: Optional[str] = None) -> Callable[[F], F]:
    '''
    Декоратор логирования вызова функции.

    Записывает в лог начало вызова, успешное завершение
    с результатом либо ошибку с её типом и входными параметрами.
    Исключение после логирования пробрасывается дальше.
    :param filename: Путь к файлу логов. Если None (по умолчанию), логи выводятся в консоль.
    :return Callable: декоратор, оборачивающий исходную функцию без изменения её поведения.
    '''

    def decorator(func: F) -> F:
        '''
        Обернуть функцию оболочкой логирования.
        :param func: Функция, вызовы которой логируются.
        :return: Callable: обёрнутая функция с сохранёнными метаданными (имя, docstring, сигнатура).
        '''

        @functools.wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            '''Вызвать func, записывая начало, результат и ошибки в лог.'''
            logger = _make_logger(filename)
            params = _format_params(args, kwargs)

            logger.info(f"Начало: {func.__name__}, параметры: ({params})")

            try:
                result = func(*args, **kwargs)
            except Exception as e:
                logger.error(f"{func.__name__} error: {type(e).__name__}. " f"Входные параметры: ({params})")
                raise

            logger.info(f"{func.__name__} ok. Результат: {result!r}")
            return result

        return wrapper  # type: ignore[return-value]

    return decorator
