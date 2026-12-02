import google.generativeai as genai
import os
import cv2
import PIL
from ultralytics import YOLO
import base64
import time
import random
import shutil

# from vertexai.preview.generative_models import GenerativeModel

from IPython.display import Image
from IPython.core.display import HTML

# genai.configure(api_key='your_key')

# Measure execution time  
start = time.time()  

client = genai.GenerativeModel('gemini-1.5-pro-latest')

# Create folders
try:
  os.mkdir(r'RESULTS')
  os.mkdir(r'RESULTS\CROPPED_CLOTHES')
  os.mkdir(r'RESULTS\DETECTED_CLOTHES')
  os.mkdir(r'RESULTS\STYLE_RECOMMENDATION')
except:
   print('Directories already exist')

# Load the model from the file 
model = YOLO('my_yolo.pt')  

# Specify the folders for images, detection results and cropped clothes
images_path = r"TEST_IMAGES"

detection_results_path = r"RESULTS\DETECTED_CLOTHES"
crop_path = r"RESULTS\CROPPED_CLOTHES"
style_path = r"RESULTS\GEMINI_RECOMMENDATION"

# Create 10 responses for 10 chosen images
for img in os.listdir(r"C:\Users\akali\Desktop\testing\TEST_IMAGES"):
    # if img not in ['1639.jpg', '1730.jpg']:
    #    continue
    
    path_to_im = rf'{images_path}\{img}'

    result = model(source=path_to_im, conf=0.4)

    result[0].save_crop(save_dir=crop_path)

    os.chdir(detection_results_path)
    result[0].save()

    os.chdir('..')
    os.chdir('..')

    # Create list of input messages
    content_list = []

    image = PIL.Image.open(path_to_im)

    message = "This is me wearing some clothes"
    content_list.append(message)

    message = image
    content_list.append(message)

    for each in os.listdir(crop_path):
        message = f"This is a {each}"
        content_list.append(message)

        image = PIL.Image.open(rf"{crop_path}\{each}\im.jpg.jpg")

        message = image
        content_list.append(message)

    message = "Comment on my style briefly. Do it as bullet points"
    content_list.append(message)

    message = "Suggest what can be improved in my style. Give concrete examples. Do it as bullet points. Do not add anything else after that"
    content_list.append(message)

    # Get a response from Gemini 1.5-pro
    response = client.generate_content(content_list)
    response.resolve

    print(response.text) 

    # Save recommendation as a .txt file
    os.chdir(style_path)
    with open(f'gemini {img[:-4]}.txt', 'w') as f:
        f.write(str(response.text))

    os.chdir('..')
    os.chdir('..')

    shutil.rmtree(crop_path)   
    
finish = time.time()
print(f'Execution time is {finish - start} seconds')