import anthropic
import base64
from ultralytics import YOLO
import os
import time
import shutil

# Function to encode the image
def encode_image(image_path):
  with open(image_path, "rb") as image_file:
    return base64.b64encode(image_file.read()).decode('utf-8')
  
# Start measuring time to estimate execution time
start = time.time()  

# Insert your key here!
api = ''
client = anthropic.Anthropic(api_key=api)

# Create folders
try:
  os.mkdir(r'RESULTS')
  os.mkdir(r'RESULTS\CROPPED_CLOTHES')
  os.mkdir(r'RESULTS\DETECTED_CLOTHES')
  os.mkdir(r'RESULTS\ANTHROPIC_RECOMMENDATION')
except:
   print('Directories already exist')

# Load YOLO model from the file 
model = YOLO('my_yolo.pt')  

# Specify the folders for images, detection results and cropped clothes
images_path = r"TEST_IMAGES"

detection_results_path = r"RESULTS\DETECTED_CLOTHES"
crop_path = r"RESULTS\CROPPED_CLOTHES"
style_path = r"RESULTS\ANTHROPIC_RECOMMENDATION"

for img in os.listdir(r"C:\Users\akali\Desktop\testing\TEST_IMAGES"):
    if img not in ['1172.jpg', '1368.jpg', '1583.jpg', '1639.jpg', '1730.jpg']:
       continue
    
    path_to_im = rf'{images_path}\{img}'

    result = model(source=path_to_im, conf=0.4)

    result[0].save_crop(save_dir=crop_path)

    os.chdir(detection_results_path)
    result[0].save()

    os.chdir('..')
    os.chdir('..')

    content_list = []

    base64_image = encode_image(path_to_im)

    message = {"type": "text", "text": "This is me wearing some clothes"}
    content_list.append(message)

    message = {"type": "image", "source": {"type": "base64",
                                            "media_type": "image/jpeg",
                                            "data": base64_image,
                                            },
                }
    content_list.append(message)

    for each in os.listdir(crop_path):
        message = {"type": "text", "text": f"This is a {each}"}
        content_list.append(message)

        base64_image = encode_image(rf"{crop_path}\{each}\im.jpg.jpg")

        message = {"type": "image", "source": {"type": "base64",
                                               "media_type": "image/jpeg",
                                               "data": base64_image,
                                                },
                    }
        content_list.append(message)

    message = {"type": "text", "text": "Comment on my style briefly. Do it as bullet points"}
    content_list.append(message)

    message = {"type": "text", "text": "Suggest what can be improved in my style. Give concrete examples. Do it as bullet points. Do not add anything else after that"}
    content_list.append(message)

    # Get a response from Claude 3 opus
    response = client.messages.create(
    model="claude-3-opus-20240229",
    system="You are a fashion designer and stylist, like Monique Lhuillier",
    messages=[
    {
      "role": "user",
      "content": content_list,
    }
    ],
    max_tokens=500,
    )

    # print(response.content[0].text) 

    # Save claude recommendation as a .txt file
    os.chdir(style_path)
    with open(f'anthropic recommendation {img[:-4]}.txt', 'w') as f:
        message = response.content[0].text
        f.write(message)

    os.chdir('..')
    os.chdir('..')

    shutil.rmtree(crop_path)   

finish = time.time()
print(f'Execution time is {finish - start} seconds')