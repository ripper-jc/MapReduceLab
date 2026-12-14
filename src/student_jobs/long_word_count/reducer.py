from src.core.job.reducer import Reducer


class LongWordCountReducer(Reducer):
    """Задача 2. Сумує входження кожного довгого слова."""

    def reduce(self, key, values, emit):
        emit(key, sum(values))
