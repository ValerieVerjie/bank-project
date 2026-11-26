# ==========================================
# ЗАДАНИЕ 1 и 4: Загрузка банка
# ==========================================
def load_bank(path):
    questions = []
    skipped_lines = 0
    
    try:
        with open(path, 'r', encoding='utf-8') as f:
            f.readline() # Пропускаем заголовок
            
            for line in f:
                line = line.strip()
                if not line: continue
                
                parts = line.split(';')
                
                if len(parts) != 7:
                    skipped_lines += 1
                    continue
                
                try:
                    question = {
                        "id": int(parts[0]),
                        "topic": parts[1],
                        "level": int(parts[2]),
                        "type": parts[3],
                        "text": parts[4].replace('\\n', '\n'),
                        "options": parts[5].split('|') if parts[5] else [],
                        "answer": parts[6]
                    }
                    questions.append(question)
                except ValueError:
                    skipped_lines += 1
                    
    except FileNotFoundError:
        raise

    return questions, skipped_lines

# ==========================================
# ЗАДАНИЕ 2: Поиск вопроса и вывод
# ==========================================
def find_question(questions, qid):
    for q in questions:
        if q["id"] == int(qid):
            return q
    return None

def question_lines(question):
    lines = [question["text"]]
    if question["options"]:
        for i, option in enumerate(question["options"], start=1):
            lines.append(f"{i}) {option}")
    return lines

# ==========================================
# ЗАДАНИЕ 3: Статистика
# ==========================================
def count_levels(questions):
    levels_count = {}
    for q in questions:
        lvl = q["level"]
        levels_count[lvl] = levels_count.get(lvl, 0) + 1
    return levels_count

def count_topics(questions):
    topics_count = {}
    for q in questions:
        topic = q["topic"]
        topics_count[topic] = topics_count.get(topic, 0) + 1
    return topics_count

# ==========================================
# ЗАДАНИЕ 8: Матрица
# ==========================================
def count_matrix(questions):
    matrix = {}
    for q in questions:
        topic = q["topic"]
        lvl = q["level"]
        
        if topic not in matrix:
            matrix[topic] = {}
            
        matrix[topic][lvl] = matrix[topic].get(lvl, 0) + 1
            
    return matrix