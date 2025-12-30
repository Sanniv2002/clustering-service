# test_run.py
import os
from pipeline import process_images

TEST_DIR = "../test"

images = [
    os.path.join(TEST_DIR, f)
    for f in os.listdir(TEST_DIR)
    if f.lower().endswith((".jpg", ".png"))
]

result = process_images(images)

print("\n=== PEOPLE → IMAGES MAP ===\n")
for person, entries in result.items():
    print(person)
    for e in entries:
        print(f"  - {e['image']}  bbox={e['bbox']}")
    print()