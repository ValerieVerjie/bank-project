import sys
from src.bank import (
    load_bank,
    find_question,
    question_lines,
    count_levels,
    count_topics,
    count_matrix,
)


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else "datasets/bank.csv"

    try:
        questions, skipped = load_bank(path)
    except FileNotFoundError:
        print(f"Ошибка: файл {path} не найден.")
        return

    if "--show" in sys.argv:
        idx = sys.argv.index("--show")
        qid = int(sys.argv[idx + 1])
        question = find_question(questions, qid)
        if question:
            for line in question_lines(question):
                print(line)
        else:
            print(f"Вопрос с id {qid} не найден.")
        return

    if "--stats" in sys.argv:
        levels = count_levels(questions)
        topics = count_topics(questions)

        for lvl in sorted(levels.keys()):
            print(f"Уровень {lvl}: {levels[lvl]}")
        for topic in sorted(topics.keys()):
            print(f"{topic}: {topics[topic]}")
        return

    if "--matrix" in sys.argv:
        matrix = count_matrix(questions)
        levels_header = [1, 2, 3, 4, 5]
        print("тема\t" + "\t".join(str(l) for l in levels_header))

        for topic in sorted(matrix.keys()):
            row = [topic]
            for lvl in levels_header:
                count = matrix[topic].get(lvl, 0)
                row.append(str(count))
            print("\t".join(row))
        return

    print(f"Вопросов: {len(questions)}")
    if skipped > 0:
        print(f"Пропущено строк: {skipped}")


if __name__ == "__main__":
    main()
