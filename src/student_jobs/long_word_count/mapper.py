from src.core.job.mapper import Mapper
from src.student_jobs.common.text import letters, tokenize

MIN_LENGTH = 5


class LongWordCountMapper(Mapper):
    """Задача 2. Видає (слово, 1) лише для слів, у яких більше 5 літер."""

    def map(self, record, emit):
        for word in tokenize(record):
            if len(letters(word)) > MIN_LENGTH:
                emit(word, 1)
