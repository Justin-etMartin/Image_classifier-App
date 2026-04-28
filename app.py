import tkinter as tk
from tkinter import filedialog
from PIL import Image, ImageTk
import torch
from torchvision import transforms

from model import load_model
from utils import resource_path

# Load model once
model = load_model()

# Load labels
with open(resource_path("assets/imagenet_classes.txt")) as f:
    classes = [line.strip() for line in f]

# Preprocessing
transform = transforms.Compose([
    transforms.Resize(256),
    transforms.CenterCrop(224),
    transforms.ToTensor(),
    transforms.Normalize(
        mean=[0.485, 0.456, 0.406],
        std=[0.229, 0.224, 0.225]
    )
])

def classify_image(path):
    image = Image.open(path).convert("RGB")
    tensor = transform(image).unsqueeze(0)

    with torch.no_grad():
        output = model(tensor)
        _, pred = output.max(1)

    return classes[pred.item()]

def open_image():
    path = filedialog.askopenfilename()
    if not path:
        return

    img = Image.open(path)
    img = img.resize((250, 250))
    img = ImageTk.PhotoImage(img)

    panel.config(image=img)
    panel.image = img

    result = classify_image(path)
    label.config(text="Prediction: " + result)

# UI
root = tk.Tk()
root.title("Offline GoogLeNet Classifier")

btn = tk.Button(root, text="Select Image", command=open_image)
btn.pack()

panel = tk.Label(root)
panel.pack()

label = tk.Label(root, text="Prediction will appear here")
label.pack()
footer = tk.Label(
    root,
    text=(
        "Developed by Dometi Justin Etse Kwasi\n"
        "Index Number: PS/EPH/22/0014\n"
        "Report all bugs to dometi.justin@stu.ucc.edu.gh\n"
        "WHY, YOU MAY ASK? BECAUSE I HAVE AN INSECTICIDE SPRAY AND I'M NOT AFRAID TO USE IT! TRY ME!\n"
        "2024 (c) Dometi Justin Etse Kwasi. All rights reserved."
    ),
    font=("Arial", 9),
    justify="center",
    fg="gray"
)
footer.pack(pady=10)

root.mainloop()