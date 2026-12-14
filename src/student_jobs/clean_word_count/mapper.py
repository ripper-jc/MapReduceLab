from src.core.job.mapper import Mapper
from src.student_jobs.common.text import tokenize


class CleanWordCountMapper(Mapper):
    """Задача 1. Для кожного очищеного від пунктуації слова видає пару (слово, 1)."""

    def map(self, record, emit):
        for word in tokenize(record):
            emit(word, 1)
