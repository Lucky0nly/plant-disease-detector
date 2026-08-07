from fpdf import FPDF

class PDF(FPDF):
    def header(self):
        self.set_font("helvetica", "B", 16)
        self.cell(0, 10, "Fruit Disease Detection Project - Complete Summary", align="C", new_x="LMARGIN", new_y="NEXT")
        self.ln(5)

    def chapter_title(self, title):
        self.set_font("helvetica", "B", 14)
        self.set_fill_color(200, 220, 255)
        self.cell(0, 8, title, fill=True, new_x="LMARGIN", new_y="NEXT")
        self.ln(2)

    def chapter_body(self, text):
        self.set_font("helvetica", "", 11)
        self.multi_cell(0, 6, text)
        self.ln(5)

pdf = PDF()
pdf.add_page()
pdf.set_auto_page_break(auto=True, margin=15)

sections = [
    ("1. Project Goal & Overview", 
     "The primary goal of this project was to build a robust Machine Learning pipeline capable of identifying "
     "17 distinct diseases and healthy states across 4 different types of fruits (Apple, Guava, Mango, Pomegranate) "
     "using standard optical (RGB) images. We aimed to create a model that generalizes well to new, unseen data."),
     
    ("2. Dataset Architecture & Preprocessing",
     "Dataset Structure: We discovered that the raw dataset was nested incorrectly (only 4 top-level fruit folders "
     "instead of 17 disease folders). We wrote a preprocessing script to flatten the directory structure so PyTorch's "
     "ImageFolder could accurately detect all 17 classes.\n\n"
     "Data Split (70% Train, 15% Validation, 15% Test): We used a strict non-overlapping split. 70% of the images "
     "were used to train the model, 15% were used as a 'practice exam' during training to prevent overfitting, and "
     "the remaining 15% was hidden away to test the final model's real-world accuracy.\n\n"
     "Data Augmentation: To artificially expand our ~4,575 training images, we applied random rotations, flips, and "
     "color jitters. This prevents the model from memorizing the exact pixels and forces it to learn the actual "
     "disease patterns."),
     
    ("3. Model Selection: Transfer Learning with ResNet-18",
     "Instead of building a model from scratch, we used Transfer Learning with ResNet-18 (an 11-million parameter "
     "network pre-trained by Microsoft on over a million images). "
     "Since ResNet-18 already knew how to detect edges, shapes, and textures, we simply removed its final layer "
     "and replaced it with a 17-node classifier specifically for our fruit diseases.\n\n"
     "Why ResNet-18? We started small to establish a strong baseline. Massive models (like ConvNeXt) have up to "
     "300 million parameters and would likely 'overfit' (memorize) our small dataset. ResNet-18 provided the perfect "
     "balance of speed, regularization, and power."),
     
    ("4. Hardware & Technical Challenges",
     "GPU Acceleration: We utilized the NVIDIA RTX 4050 Laptop GPU by installing the CUDA 12.1 version of PyTorch. "
     "This hardware acceleration dramatically sped up the matrix multiplications required for training.\n\n"
     "The Windows Multiprocessing Bottleneck: We encountered a known Windows bug where PyTorch's multi-threaded "
     "data loader (spawn method) would crash Jupyter Notebooks. To fix this, we set NUM_WORKERS=0, forcing the "
     "system to load images sequentially on the CPU. While this created a slight data bottleneck, it guaranteed "
     "100% stability during the hour-long training sessions."),
     
    ("5. Training Methodology & Fine-Tuning",
     "Loss & Imbalance Handling: We used Weighted Cross-Entropy Loss to handle class imbalances, ensuring the model "
     "paid equal attention to rare diseases and common ones.\n\n"
     "Phase 1 (Frozen Backbone): We first froze the 11-million pre-trained parameters and only trained the final "
     "17-node layer. This achieved a strong ~89.9% testing accuracy.\n\n"
     "Phase 2 (Fine-Tuning): We then 'unfroze' the entire network (FREEZE_BACKBONE=False) and trained all 11 million "
     "parameters with a small learning rate using the AdamW optimizer. This allowed the model to slightly adjust its "
     "internal edge-detectors specifically for fruit textures."),
     
    ("6. Final Results & Conclusion",
     "After the final fine-tuning pass across 29 epochs (with Early Stopping preventing overfitting), the model "
     "achieved extraordinary final metrics on the isolated test set:\n\n"
     "- Best Validation Accuracy: 96.63%\n"
     "- Final Test Accuracy: 97.07%\n\n"
     "Conclusion: By combining careful data isolation (70/15/15 split), robust augmentation, and full-network "
     "fine-tuning on the RTX 4050 GPU, we successfully built an incredibly accurate 17-class fruit disease "
     "classifier ready for real-world deployment."),
     
    ("7. Changes & Hyperparameter Tuning",
     "To achieve the record-breaking 97.07% accuracy, we performed extensive hyperparameter tuning and pipeline upgrades:\n\n"
     "- Dataset Rebalancing: Shifted from a 50/15/35 split to a standard 70/15/15 split to provide the model with significantly more training data.\n"
     "- Resolution Upgrade: Increased the input image resolution from 224x224 to 256x256, allowing the model to detect much finer disease details.\n"
     "- Advanced Augmentations: Introduced Random Erasing (simulating blocked patches) and Gaussian Blur to artificially damage training images, making the model incredibly robust to poor real-world image quality.\n"
     "- Imbalance Correction: Implemented a WeightedRandomSampler to perfectly balance the training batches, ensuring rare diseases were shown just as often as common ones.")
]

for title, body in sections:
    pdf.chapter_title(title)
    pdf.chapter_body(body)

pdf.output("summary.pdf")
print("Successfully generated summary.pdf")
