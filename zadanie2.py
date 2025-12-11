import matplotlib
matplotlib.use('TkAgg')

import requests
from io import BytesIO
from PIL import Image
import matplotlib.pyplot as plt
import numpy as np


url = "https://upload.wikimedia.org/wikipedia/commons/2/29/Himalayas%2C_Ama_Dablam%2C_Nepal.jpg"


headers = {"User-Agent": "Mozilla/5.0"}
response = requests.get(url, headers=headers)


img = Image.open(BytesIO(response.content))


img_np = np.array(img)

plt.figure(figsize=(8,4))
plt.hist(img_np.ravel(), bins=256, color='black')
plt.title("Histogram ogólny - jasność")
plt.xlabel("Wartość piksela")
plt.ylabel("Ilość pikseli")
plt.show()


plt.figure(figsize=(8,4))
colors = ('r','g','b')
for i, col in enumerate(colors):
    plt.hist(img_np[:,:,i].ravel(), bins=256, color=col, alpha=0.6)
plt.title("Histogramy kanałowe R G B")
plt.xlabel("Wartość piksela")
plt.ylabel("Ilość pikseli")
plt.show()

