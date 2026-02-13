import time
import docx
import logging
from fuzzywuzzy import fuzz
from Levenshtein import distance as lev_lib

logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")


def levenstein(str_1, str_2):
    a, b = len(str_1), len(str_2)
    if a > b:
        str_1, str_2 = str_2, str_1
        a, b = b, a

    current_row = list(range(a + 1))
    for i in range(1, b + 1):
        previous_row, current_row = current_row, [i] + [0] * a
        for j in range(1, a + 1):
            add, delete, change = previous_row[j] + 1, current_row[j - 1] + 1, previous_row[j - 1]
            if str_1[j - 1] != str_2[i - 1]:
                change += 1
            current_row[j] = min(add, delete, change)

    return current_row[a]


def read_text(path):
    doc = docx.Document(path)
    return '\n'.join(p.text for p in doc.paragraphs).strip()


text1 = read_text('Doc1.docx')
text2 = read_text('Doc2.docx')

# levenstein_function
start = time.time()
d1 = levenstein(text1, text2)
t1 = time.time() - start
logging.info(f"levenstein_function: distance = {d1}, time = {t1:.10f} sec")

# python-Levenshtein
start = time.time()
d2 = lev_lib(text1, text2)
t2 = time.time() - start
logging.info(f"Levenshtein lib: distance = {d2}, time = {t2:.10f} sec")

# fuzzywuzzy
ratio = fuzz.ratio(text1, text2)
logging.info(f"fuzzywuzzy: similarity = {ratio}%")

logging.info(f"Скорость библиотеки быстрее в {t1 / t2:.10f} раз")