from src.core.job.reducer import Reducer


class VowelRatioReducer(Reducer):
    """Задача 3. Для кожної довжини слова сумує голосні, приголосні й кількість слів,
    рахує середні на слово та їхнє співвідношення."""

    def reduce(self, key, values, emit):
        total_v = total_c = words = 0
        for vowels, consonants, count in values:
            total_v += vowels
            total_c += consonants
            words += count

        avg_v = total_v / words
        avg_c = total_c / words
        letters_total = total_v + total_c
        pct_v = 100 * total_v / letters_total if letters_total else 0.0
        pct_c = 100 * total_c / letters_total if letters_total else 0.0
        ratio = f"{avg_c / avg_v:.2f}" if avg_v else "n/a"

        # Ключ доповнюємо нулями, щоб у вихідному файлі довжини йшли по порядку
        # (фреймворк сортує ключі як рядки: інакше "10" стояло б перед "2").
        emit(
            f"len={key:02d}",
            f"слів={words}\tсер.голосних={avg_v:.2f}\tсер.приголосних={avg_c:.2f}\t"
            f"голосних={pct_v:.1f}%\tприголосних={pct_c:.1f}%\tприголосні/голосні={ratio}",
        )
