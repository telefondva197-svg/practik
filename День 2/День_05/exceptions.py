"""Иерархия доменных исключений TaskFlow."""


class TaskFlowError(Exception):
    """Базовое исключение приложения TaskFlow."""


class ValidationError(TaskFlowError):
    """Ошибка некорректных входных данных."""


class TaskNotFoundError(TaskFlowError):
    """Задача с указанным ID не найдена."""


class StorageError(TaskFlowError):
    """Ошибка работы с хранилищем задач."""