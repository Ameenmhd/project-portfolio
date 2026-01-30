# 🐛 Pest Segmentation Using Attention U-Net
## 📘 Overview
```
This project builds an Attention U-Net segmentation model that detects and segments pests in agricultural crop images.
Early pest detection is crucial for minimizing crop damage, optimizing pesticide use, and improving yield.

The pipeline converts XML bounding-box annotations into segmentation masks and trains a deep learning model to highlight pest-affected regions.
```

## 🎯 Project Goal
```
To build a precise and efficient image segmentation model that identifies pest regions on crop leaves using an Attention U-Net architecture.
```

## 🗂️ Dataset & Annotation Details
- Dataset contains crop images organized by pest type
- Each image includes a corresponding XML annotation file
- Annotations follow a Pascal VOC structure
-Each XML file contains:
    <object> tag containing pest class
    bounding box coordinates (xmin, ymin, xmax, ymax)

- Workflow:
    - Extract filenames from annotation folders
    - Link images to annotation files
    - Parse XML → extract bounding boxes
    - Generate segmentation masks from bounding boxes
    - Save masks using the same filename as the image

---

## ⚙️ Pipeline Summary

### 🔹 1. Annotation Parsing & Image Organization
- Parsed XML files to extract pest classes and bounding boxes  
- Organized images into class-wise folders  
- Verified annotation–image matching  

### 🔹 2. Mask Generation
- Converted bounding boxes → binary segmentation masks  
- Pest regions labeled as white (255)  
- Background labeled as black (0)  
- Masks saved in a folder parallel to the original images  

### 🔹 3. Model Architecture — Attention U-Net
- Built a custom Attention U-Net  
- Encoder–decoder structure with skip connections  
- Attention gates added to highlight important spatial features  
- Inputs resized to 256×256  
- Images normalized to the [0, 1] range  

### 🔹 4. Training & Evaluation

- Trained on Google Colab due to compute limitations
- Loss functions:
    - Binary Crossentropy
    - Dice Loss
- Metrics computed:
    - Accuracy
    - Loss
    - Dice Coefficient (F1 score)
- Evaluated on both validation & test sets

---

## 📊 Performance Metrics
```
| Metric           | Validation Set | Test Set |
| ---------------- | -------------- | -------- |
| Loss             | 0.1315         | 0.1209   |
| Accuracy         | 0.8232         | 0.8402   |
| Dice Coefficient | 0.7507         | 0.7693   |
```
The model achieves a Dice score of ~0.77, indicating strong segmentation performance for pest detection.

---

## 🚧 Challenges Faced
- Parsing complex XML annotation structures
- Manually generating segmentation masks from bounding boxes
- Training Attention U-Net was slow due to limited hardware
- Hyperparameter tuning required significant experimentation

---

## 🚀 Conclusion
```
- The Attention U-Net model successfully segments pests from crop leaves with high accuracy and a Dice score near 0.77 on the test set.
This pipeline is scalable and can be extended to:
    - Multi-class segmentation
    - High-resolution crop images
    - More advanced architectures (U-Net++, DeepLabV3+, R2Attention U-Net)
- This work demonstrates an effective deep-learning-based approach for agricultural pest monitoring.
```
---

# 📁 Project Structure
```
Pest_Segmentation_Attention_UNet/
│
├── notebooks/
│   └── AI-Client-Project-2.ipynb
│
├── images/
│   └── sample visualizations
│
├── model/
│   └── best_model.keras (not uploaded if >100MB)
│
├── masks/
│   └── generated pest segmentation masks
│
├── annotations/
│   └── XML files for bounding boxes
│
├── requirements.txt
├── README.md
└── .gitignore
```
# ⚙️ How to Run
## 1️⃣ Clone the Repository
```bash
git clone https://github.com/Ameenmhd/AI_projects.git
cd AI_projects/Pest_Segmentation_Attention_UNet
```
## 2️⃣ Install Requirements
```bash
pip install -r requirements.txt
```

## 3️⃣ Launch the Notebook
```bash
jupyter notebook notebooks/AI-Client-Project-2.ipynb
```

---

# 🧾 Requirements
```
tensorflow
numpy
opencv-python
matplotlib
scikit-learn
pillow
xmltodict
tqdm
```

---

# 👤 Author
```
Ameen Muhammad M S
📧 Email: ameenmuhammedkrk@gmail.com
🔗 LinkedIn: https://www.linkedin.com/in/ameen-mhd29
💻 GitHub: https://github.com/Ameenmhd
```