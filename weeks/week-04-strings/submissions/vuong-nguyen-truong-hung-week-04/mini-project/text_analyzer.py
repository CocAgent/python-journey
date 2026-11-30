"""Week 04 mini-project — Text Analyzer."""

import re

raw_text = input("Text: ").strip()

if not raw_text:
    print("Text không được rỗng")
else:
    normalized = " ".join(raw_text.lower().split())
    words = normalized.split()
    course_codes = re.findall(r"PJ-\\d{3}", raw_text)

    # Match the starter's substring-count requirement and expose exact-word
    # counting separately so the distinction is explicit.
    python_count = normalized.count("python")
    exact_python_count = words.count("python")

    print(f"normalized={normalized}")
    print(f"characters={len(normalized)}")
    print(f"words={len(words)}")
    print(f"python_count={python_count}")
    print(f"python_exact_word_count={exact_python_count}")
    print(f"course_codes={course_codes}")
