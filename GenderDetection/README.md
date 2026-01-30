# 🧑‍🤝‍🧑 Gender Detection Using CNN

## 📘 Overview
This project uses a **Convolutional Neural Network (CNN)** to classify gender from face images.  
It applies deep learning techniques using **TensorFlow** and **Keras**, along with OpenCV for face image handling.  
The goal is to explore image-based gender classification as a learning experiment in computer vision.

---

## 🧠 Objective
To build a CNN model that can predict whether a given face image belongs to a **male** or **female**, using image processing and deep learning.

---

## 🧰 Tech Stack
- Python  
- TensorFlow / Keras  
- NumPy  
- Matplotlib  
- OpenCV  
- Scikit-Learn  
- Jupyter Notebook  

---

## 📂 Project Structure
```
GenderDetection/
│
├── notebooks/
│ └── PRAICP-1001-GenderDetc.ipynb
│
├── Data/ 
│ └── gender_dataset_face/
│   └──man/
│   └──woman/
├── requirements.txt
├── README.md
└── .gitignore
```

---


---

## 📦 Dataset Information
- **Total Images:** 3,387  
- **Training Set:** 2,107 images  
- **Validation Set:** 837 images  
- **Test Set:** 443 images  
- **Classes:**  
  - `man`  
  - `woman`  

The dataset contains facial images labeled into two gender classes.

---

## 🧠 Model Architecture

### 🔧 CNN Components
- **Data Augmentation:**  
  Rotation, Zoom, Flip, Brightness adjustments  
- **Convolutional Layers:**  
  3 blocks with Conv2D + ReLU + MaxPooling  
- **Dense Layers:**  
  Fully-connected layers with Dropout (0.3)  
- **Output Layer:**  
  Sigmoid activation (binary classification)

### ⚙️ Training Setup
- **Optimizer:** Adam  
- **Loss Function:** Binary Crossentropy  
- **Epochs:** 50  
- **Callback:** ModelCheckpoint (saved best model based on validation accuracy)  
- **Best Epoch:** 40  

---

## 📈 Model Performance

| Metric | Score |
|--------|--------|
| **Validation Accuracy** | 96.31% |
| **Validation Loss** | 0.11 |
| **Test Accuracy** | 92.27% |

### Evaluation Steps Performed:
- Confusion matrix  
- Classification report  
- Loss & accuracy curves  
- Prediction visualization on test samples  

---

## 🖼️ Real-World Application (OpenCV Integration)
Using **OpenCV Haar Cascade**, the model was integrated to:

- Detect faces in real-time or static images  
- Predict gender for each detected face  
- Draw bounding boxes  
- Label predictions directly on the image  
- Display final annotated output  

This demonstrates how CNN classification works in practical scenarios.

---

## 📌 Project Summary: Gender Detection from a Frame

### 🎯 Project Goals
1. **Image Preprocessing**  
   - Resizing, normalization, augmentation  
   - Splitting into training/validation/test sets  
2. **Gender Prediction Model**  
   - CNN-based binary classifier  

### 🧠 Key Learnings
- Building image-based deep learning models  
- Handling overfitting using dropout  
- Using callbacks to optimize training  
- Integrating ML models with OpenCV for face detection  
- Evaluating ML models using visualization techniques  

---

## ⚠️ Ethical Disclaimer
This project is for **educational purposes only**.  
Gender detection from images is limited, error-prone, and may reflect dataset biases.  
It **must not** be used for any real-world or sensitive decision-making.

---

## 🧾 Requirements
Install required libraries using:

```bash
pip install -r requirements.txt

# ⚙️ How to Run
## 1️⃣ Clone the repository
```
git clone https://github.com/Ameenmhd/AI_projects.git
cd AI_projects/Gender_Detection
```

## 2️⃣ Install dependencies
```
pip install -r requirements.txt
```

## 3️⃣ Launch Jupyter Notebook
```
jupyter notebook notebooks/PRAICP-1001-GenderDetc.ipynb
```
---

# 👤 Author

- Ameen Muhammad M S
- 📧 Email: ameenmuhammedkrk@gmail.com
- 🔗 LinkedIn: https://www.linkedin.com/in/ameen-mhd29
- 💻 GitHub: https://github.com/Ameenmhd


