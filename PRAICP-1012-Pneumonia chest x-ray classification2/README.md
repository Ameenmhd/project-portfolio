# 🫁 Pneumonia Chest X-ray Classification

## 📘 Overview
This project trains a Convolutional Neural Network (CNN) to classify chest X-ray images as **Pneumonia** or **Normal**.  
The notebook demonstrates data loading and cleaning, image preprocessing and augmentation, model training and evaluation, and sample predictions.

---

## 🎯 Objectives
- Preprocess chest X-ray images (resize, normalize, augment)  
- Train a CNN to distinguish Pneumonia vs Normal X-rays  
- Evaluate the model using accuracy, loss curves, confusion matrix, and classification report  
- Save the best model and demonstrate inference on sample images

---

## 🧰 Tech Stack
- Python  
- TensorFlow / Keras  
- NumPy, Pandas  
- OpenCV / Pillow  
- Matplotlib, Seaborn  
- Scikit-Learn  
- Jupyter Notebook

---

## 📂 Project Structure
```
Pneumonia_Xray_Classification/
│
├── notebooks/
│ └── PRAICP-1012-Pneumonia chest x-ray 
│
├── data/ (link or instructions to download dataset)
│
├── requirements.txt
├── README.md
└── .gitignore
```

---

## 📦 Dataset
- **Classes:** `NORMAL`, `PNEUMONIA`  
- **Total Images:** 3387+  
- **Split:**  
  - Train → 70%  
  - Validation → 15%  
  - Test → 15%  
- **Source:**  
  Add your dataset link here (Kaggle or other)

---

## ⚙️ Key Steps in the Pipeline

### 🔹 1. **Data Preparation**
- Clean directory structure for each class  
- Train/Val/Test split performed manually  
- Optimized input pipeline using:
  - `cache()`
  - `shuffle()`
  - `prefetch()`  

### 🔹 2. **Data Visualization**
- Displayed random images for sanity check  
- Verified class balance and data integrity  

### 🔹 3. **Model Architecture (CNN)**
Built with `tf.keras.Sequential` containing:
- Input layer  
- **4 Conv2D + MaxPooling blocks**  
- Dense layers with **Dropout (0.3–0.5)**  
- Sigmoid activation for binary classification  

### 🔹 4. **Training Configuration**
- **Optimizer:** Adam (lr = 0.0001)  
- **Loss:** Binary Crossentropy  
- **Metrics:** Accuracy  
- **Callbacks Used:**  
  - `EarlyStopping` (patience=10)  
  - `ModelCheckpoint` (best model based on val_accuracy)  

### 🔹 5. **Evaluation**
- Loaded best saved model  
- Generated:  
  - Accuracy & loss curves  
  - Classification report  
  - Confusion matrix  
  - Predictions on random test samples  

---

## 🏁 Final Results

### ✔️ **Validation & Test Scores**
| Metric | Score |
|--------|--------|
| **Validation Accuracy** | 96.13% |
| **Validation Loss** | 0.12 |
| **Test Accuracy** | 96.25% |

---



## 🧮 Confusion Matrix
[[217 22]
[ 11 631]]

**Interpretation:**  
- True Normal = 217  
- False Positive (Normal → Pneumonia) = 22  
- False Negative (Pneumonia → Normal) = 11  
- True Pneumonia = 631  

---

## 🚀 Real-World Application
This CNN model can assist radiologists by:

- Highlighting potential pneumonia cases  
- Speeding up triage in overwhelmed hospitals  
- Supporting initial screenings during outbreaks (e.g., COVID-19)

**Not a diagnostic tool — only for learning & experimentation.**

---

## ⚠️ Challenges Faced
- Organizing the dataset manually while preserving labels  
- Fine-tuning augmentation and preprocessing pipeline  
- Finding the right model depth to avoid overfitting  

---

## 🎯 Key Learnings
- Medical imaging preprocessing  
- CNN architecture design  
- Binary classification performance evaluation  
- Using callbacks to improve model stability  
- Real-world inference with test images  

---

## 🧾 Requirements
```
tensorflow
keras
numpy
pandas
matplotlib
seaborn
opencv-python
scikit-learn
pillow
tqdm
jupyter
```


## ⚙️ How to Run (local)
1. Clone the parent repo or this project folder:
```bash
git clone https://github.com/Ameenmhd/AI_projects.git
cd AI_projects/Pneumonia_Xray_Classification
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```
3. Launch the notebook:
```bash
jupyter notebook notebooks/"PRAICP-1012-Pneumonia chest x-ray classification2.ipynb"
```

---

# 👤 Author
```
Ameen Muhammad M S
📧 Email: ameenmuhammedkrk@gmail.com

🔗 LinkedIn: https://www.linkedin.com/in/ameen-mhd29

💻 GitHub: https://github.com/Ameenmhd
```



