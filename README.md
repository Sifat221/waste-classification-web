# ♻️ Waste Classification Web App

## 📌 Project Overview

This is a web-based waste classification system built using Flask and Deep Learning.

The system allows users to upload an image and automatically predicts the waste type such as **Plastic, Metal, Glass, or Polythene**.

It uses a trained CNN model for classification and provides real-time prediction through a simple web interface.

---

## 🌐 Web Features

* Upload image from browser
* Real-time prediction result
* Clean and simple UI
* Shows waste category with confidence
* Works locally using Flask server

---

## 🖥️ Web Interface

### 🔹 Home Page

![UI](./ui.png)

### 🔹 Prediction Result

![Result](./result.png)

---

## ⚙️ Technologies Used

* Python
* Flask
* TensorFlow / Keras
* HTML, CSS, JavaScript
* NumPy, PIL

---

## 📂 Project Structure

```
Waste_Classification_code/
│
├── templates/
│   ├── index.html
│   └── result.html
│
├── static/
│   ├── style.css
│   └── script.js
│
├── model/
│   └── waste_model.keras
│
├── app.py
├── ui.png
├── result.png
└── README.md
```

---

## ▶️ How to Run the Web App

### 1. Clone the Repository

```bash
git clone https://github.com/Sifat221/Waste_Classification_code.git
cd Waste_Classification_code
```

### 2. Create Virtual Environment

```bash
python -m venv waste_env
waste_env\Scripts\activate
```

### 3. Install Requirements

```bash
pip install tensorflow flask pillow numpy opencv-python
```

### 4. Run the Server

```bash
python app.py
```

### 5. Open in Browser

```
http://127.0.0.1:5000
```

---

## 📊 How It Works

1. User uploads an image
2. Image is processed and resized
3. Trained CNN model predicts the waste class
4. Result is displayed on the web page

---

## 💡 Project Significance

This system helps automate waste classification, reduce human effort, and improve recycling efficiency using AI.

---

## 🔮 Future Improvements

* Add more waste categories
* Improve UI design
* Deploy online (Render / Railway)
* Add real-time camera support

---

## 👨‍💻 Author

**Sifat Khan**
CSE, Daffodil International University

---
