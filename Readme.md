# 🧠 Image Classifier App (GoogLeNet)

This project implements an image classification system using a pretrained GoogLeNet (Inception v1) model in PyTorch.

---

## 📁 Project Structure

```
image_classifier/
│── app.py              # Main entry point
│── model.py            # Model loading logic
│── utils.py            # Helper functions
│── assets/             # Model + label files
│── setup.sh            # Linux/macOS setup script
│── setup.bat           # Windows setup script
│── requirements.txt    # Python dependencies
│── .gitignore
```

---

## ⚙️ Requirements

* Python 3.8+
* pip

---

## 🚀 Setup Instructions

### 🔹 Option 1: Automatic Setup (Recommended)

#### Linux / macOS:

```
./setup.sh
```

#### Windows:

```
setup.bat
```

---

### 🔹 Option 2: Manual Setup

1. Create virtual environment:

```
python -m venv venv
```

2. Activate environment:

* Linux/macOS:

```
source venv/bin/activate
```

* Windows:

```
venv\Scripts\activate
```

3. Install dependencies:

```
pip install -r requirements.txt
```

---

## ▶️ Running the Application

Place an image in the project directory (e.g., `test.jpg`), then run:

```
python app.py
```

---

## 🧠 Model Details

* Architecture: GoogLeNet (Inception v1)
* Framework: PyTorch
* Dataset: ImageNet (pretrained weights)

---

## 📦 Notes

* The virtual environment (`venv/`) is not included in this repository.
* Model weights are loaded automatically via PyTorch.
* Do not commit large `.pth` files to the repository.

---

## 🔧 Future Improvements

* Custom dataset training
* Real-time webcam classification
* Model optimization (quantization, ONNX export)
* Edge deployment

---

## 🤝 Contributing

Feel free to fork the project and improve it.

---

## 📄 License

MIT License
