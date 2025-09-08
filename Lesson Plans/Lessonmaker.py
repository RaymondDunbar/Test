import os
import shutil

num_lessons = 25
for i in range(num_lessons):
    filename = f"Lesson {i+1}.md"
    with open(filename, 'w') as f:
        f.write("")
