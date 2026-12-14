from src.core.job.reducer import Reducer


class CleanWordCountReducer(Reducer):
    """Задача 1. Сумує одиниці для кожного слова -> кількість входжень."""

    def reduce(self, key, values, emit):
        emit(key, sum(values))
