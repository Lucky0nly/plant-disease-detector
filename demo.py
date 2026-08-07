import sys
import torch
import torch.nn as nn
from torchvision import models, transforms
from PIL import Image
import json
import argparse
from pathlib import Path

import config as cfg

def load_model(device):
    # Load the same backbone architecture
    model = models.resnet18(weights=None)
    # Replace the final layer for our 17 classes
    model.fc = nn.Linear(model.fc.in_features, cfg.NUM_CLASSES)
    
    # Load our trained weights
    model_path = cfg.BEST_MODEL_PATH
    if not model_path.exists():
        print(f"Error: Could not find trained model at {model_path}")
        sys.exit(1)
        
    # Load the dictionary securely
    state_dict = torch.load(model_path, map_location=device, weights_only=False)
    
    # Since we stripped out the optimizer for GitHub, the state_dict might be nested
    if 'model_state_dict' in state_dict:
        model.load_state_dict(state_dict['model_state_dict'])
    else:
        model.load_state_dict(state_dict)
        
    model.to(device)
    model.eval() # Set model to evaluation mode (turns off dropout/batchnorm updates)
    return model

def predict_image(image_path, model, device, class_names):
    # Ensure image exists
    if not Path(image_path).exists():
        print(f"Error: Image {image_path} not found.")
        sys.exit(1)
        
    # 1. Load Image
    image = Image.open(image_path).convert('RGB')
    
    # 2. Define the exact same evaluation transform used during our testing phase
    eval_transforms = transforms.Compose([
        transforms.Resize((cfg.IMAGE_SIZE, cfg.IMAGE_SIZE)),
        transforms.ToTensor(),
        transforms.Normalize(cfg.IMAGENET_MEAN, cfg.IMAGENET_STD)
    ])
    
    # 3. Apply Transform and add a fake batch dimension [1, 3, IMAGE_SIZE, IMAGE_SIZE]
    input_tensor = eval_transforms(image).unsqueeze(0).to(device)
    
    # 4. Run Model
    with torch.no_grad():
        outputs = model(input_tensor)
        # Convert raw logits into percentages (0 to 1)
        probabilities = torch.nn.functional.softmax(outputs, dim=1)[0]
        
    # 5. Get Top Prediction
    confidence, predicted_idx = torch.max(probabilities, 0)
    predicted_class = class_names["classes"][predicted_idx.item()]
    
    return predicted_class, confidence.item() * 100

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Live Presentation Demo for Fruit Disease Detection")
    parser.add_argument("image", type=str, help="Path to the image you want to test")
    args = parser.parse_args()

    # Determine device (uses RTX 4050 if available!)
    device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
    print(f"\n[*] Booting up the neural network on: {device}...")
    
    # Load class names from the dictionary
    with open(cfg.CLASS_NAMES_PATH, 'r') as f:
        class_names = json.load(f)
        
    # Load the 44MB model brain
    model = load_model(device)
    
    # Predict
    print(f"[*] Processing image: {args.image}")
    prediction, confidence = predict_image(args.image, model, device, class_names)
    
    # Print nice presentation output
    print("\n" + "="*45)
    print(" LIVE INFERENCE RESULTS")
    print("="*45)
    print(f" Disease Detected : {prediction}")
    print(f" Confidence Score : {confidence:.2f}%")
    print("="*45 + "\n")
