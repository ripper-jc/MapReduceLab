#!/usr/bin/env bash
# Запуск усіх трьох задач лабораторної №2.
set -euo pipefail
cd "$(dirname "$0")"
run() {
  python3 -m src.cli.main run --workers 2 --reducers 2 \
    --input data/input --output "data/output/$1" \
    --job "src.student_jobs.$1.mapper:$2Mapper,src.student_jobs.$1.reducer:$2Reducer"
  echo "$1: $(wc -l < "data/output/$1/part-00000.txt") рядків -> data/output/$1/part-00000.txt"
}
run clean_word_count CleanWordCount
run long_word_count LongWordCount
run vowel_ratio VowelRatio
