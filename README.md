# 🍎 Fruit Disease Detection

A deep learning pipeline to classify fruit images into **17 disease and healthy categories** across 4 fruit types (Apple, Guava, Mango, Pomegranate) using **PyTorch** and **ResNet18 transfer learning**, achieving a final test accuracy of **97.07%**.

---

## 📁 Project Structure

```
SUMMER_PROJECT/
│
├── config.py                    ← Central config (paths, hyperparameters)
├── setup_project.py             ← Run once to create folder structure
├── requirements.txt
│
├── dataset/
│   └── raw/                     ← Place your raw images here
│       ├── APPLE/
│       │   ├── Blotch_Apple/
│       │   ├── Healthy_Apple/
│       │   ├── Rot_Apple/
│       │   └── Scab_Apple/
│       ├── GUAVA/
│       │   ├── Anthracnose_Guava/
│       │   ├── Fruitfly_Guava/
│       │   └── Healthy_Guava/
│       ├── MANGO/
│       │   ├── Alternaria_Mango/
│       │   ├── Anthracnose_Mango/
│       │   ├── Black Mould Rot (Aspergillus)_Mango/
│       │   ├── Healthy_Mango/
│       │   └── Stem and Rot (Lasiodiplodia)_Mango/
│       └── POMEGRANATE/
│           ├── Alternaria_Pomegranate/
│           ├── Anthracnose_Pomegranate/
│           ├── Bacterial_Blight_Pomegranate/
│           ├── Cercospora_Pomegranate/
│           └── Healthy_Pomegranate/
│
├── outputs/
│   ├── models/                  ← Saved model checkpoints
│   ├── logs/                    ← Training history JSON
│   ├── plots/                   ← Training curves, confusion matrix
│   └── class_names.json         ← Class label mapping
│
└── notebooks/
    ├── 01_dataset_analysis.ipynb
    ├── 02_data_preprocessing.ipynb
    ├── 03_model_building.ipynb
    ├── 04_model_training.ipynb
    └── 05_evaluation.ipynb
```

---

## 🚀 Quick Start

### 1. Clone the Repository
```bash
git clone https://github.com/Lucky0nly/Fruit-disease-detector.git
cd Fruit-disease-detector
```

### 2. Create a Virtual Environment
```bash
python -m venv .venv

# Windows
.venv\Scripts\activate

# macOS / Linux
source .venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Create Project Folders
```bash
python setup_project.py
```

### 5. Add Your Dataset
Place your raw images into `dataset/raw/` following the folder structure above.

### 6. Run Notebooks in Order
| # | Notebook | Purpose |
|---|---|---|
| 01 | `01_dataset_analysis.ipynb` | Explore and visualize the dataset |
| 02 | `02_data_preprocessing.ipynb` | Transforms, augmentation, DataLoaders |
| 03 | `03_model_building.ipynb` | ResNet18 model setup |
| 04 | `04_model_training.ipynb` | Train the model |
| 05 | `05_evaluation.ipynb` | Evaluate on test set |

### 7. Run Inference (Test on a Single Image)
Once the model is trained (or if you downloaded the pre-trained weights), you can test it on any individual image using the demo script:
```bash
python demo.py path/to/your/image.jpg
```

---

## 🧠 Model Architecture

| Component | Details |
|---|---|
| Backbone | ResNet18 (pretrained on ImageNet) |
| Input Size | 256 × 256 × 3 (RGB) |
| Output | 17 classes (softmax) |
| Final Layer | Linear(512 → 17) |
| Optimizer | AdamW (lr=1e-4, weight_decay=1e-4) |
| Loss | Weighted CrossEntropyLoss |
| LR Scheduler | ReduceLROnPlateau |

---

## 🍓 Disease Classes (17 Total)

| Fruit | Classes |
|---|---|
| **Apple** | Blotch, Rot, Scab, Healthy |
| **Guava** | Anthracnose, Fruitfly, Healthy |
| **Mango** | Alternaria, Anthracnose, Black Mould Rot, Stem & Rot, Healthy |
| **Pomegranate** | Alternaria, Anthracnose, Bacterial Blight, Cercospora, Healthy |

---

## 📊 Dataset

- **Total Images**: ~6,537
- **Image Formats**: JPEG, PNG
- **Resolution**: Varies (all resized to 256×256 during preprocessing)
- **Split**: 70% Train / 15% Validation / 15% Test

---

## 🛠️ Key Features

- ✅ **Transfer Learning** — ResNet18 pretrained on ImageNet
- ✅ **Data Augmentation** — Random flips, rotation, color jitter, Random Erasing, Gaussian Blur
- ✅ **Class Imbalance Handling** — WeightedRandomSampler + weighted loss
- ✅ **Early Stopping** — Prevents overfitting
- ✅ **Model Checkpointing** — Best model saved automatically
- ✅ **Full Evaluation** — Confusion matrix, per-class F1, misclassified examples
- ✅ **Central Config** — All hyperparameters in one place (`config.py`)

---

## 📋 Requirements

- Python 3.10+
- PyTorch 2.x + CUDA (GPU recommended, CPU supported)
- See `requirements.txt` for full list

---

## 📄 License

This project is for educational and research purposes.
