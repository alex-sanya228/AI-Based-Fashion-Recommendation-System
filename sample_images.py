import os
import shutil
import random

images_path = r"C:\Users\akali\Desktop\thesis_code\IMAGES"
target_path = r"C:\Users\akali\Desktop\testing\TEST_IMAGES"

for i in range(10):
    sample_img = random.choice(os.listdir(images_path))
    shutil.copy(f'{images_path}\{sample_img}', f'{target_path}\{sample_img}')

    print(sample_img)