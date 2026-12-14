from src.core.job.mapper import Mapper
from src.student_jobs.common.text import count_vowels_consonants, letters, tokenize


class VowelRatioMapper(Mapper):
    """Задача 3. Ключ — довжина слова (кількість літер),
    значення — (голосні, приголосні, 1) для цього слова."""

    def map(self, record, emit):
        for word in tokenize(record):
            vowels, consonants = count_vowels_consonants(word)
            emit(len(letters(word)), (vowels, consonants, 1))
