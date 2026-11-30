"""Week 04 mini-project — Text Analyzer."""

import re

raw_text = input("Text: ").strip()

if not raw_text:
    print("Text không được rỗng")
else:
    normalized = " ".join(raw_text.lower().split())
    words = normalized.split()
    course_codes = re.findall(r"PJ-[0-9]{3}", raw_text)

    exact_python_count = words.count("python")
    substring_python_count = normalized.count("python")

    print(f"normalized={normalized}")
    print(f"characters={len(normalized)}")
    print(f"words={len(words)}")
    print(f"python_exact_word_count={exact_python_count}")
    print(f"python_substring_count={substring_python_count}")
    print(f"course_codes={course_codes}")
