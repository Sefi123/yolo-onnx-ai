"""
Script 2: PyTorch Inference
This script runs inference using the YOLO model in PyTorch format.
"""
import torch
from ultralytics import YOLO
from pathlib import Path
import cv2
import json

def main():
    print("=" * 60)
    print("YOLO Assessment - PyTorch Inference")
    print("=" * 60)
    
    # Setup paths
    base_dir = Path(__file__).parent.parent
    model_path = base_dir / "models" / "yolo11n.pt"
    image_path = base_dir / "images" / "image.png"
    output_dir = base_dir / "outputs"
    output_dir.mkdir(exist_ok=True)
    
    # Check if image exists
    if not image_path.exists():
        print(f"\n❌ Error: Image not found at {image_path}")
        print("Please run script 1_setup_and_download.py first")
        return
    
    print(f"\nLoading YOLO model from: {model_path}")
    print("(If model doesn't exist, it will be downloaded automatically)")
    
    # Load YOLO model
    # The ultralytics library will download yolo11n.pt if it doesn't exist
    try:
        model = YOLO("yolo11n.pt")  # This will download if needed
    except Exception as e:
        print(f"Error loading model: {e}")
        return
    
    print("✓ Model loaded successfully")
    print(f"\nModel type: {type(model)}")
    print(f"Model architecture: YOLOv11 Nano")
    
    # Load image
    print(f"\nLoading image: {image_path}")
    image = cv2.imread(str(image_path))
    if image is None:
        print(f"❌ Error: Could not load image from {image_path}")
        return
    
    print(f"✓ Image loaded: {image.shape[1]}x{image.shape[0]} pixels")
    
    # Run inference
    print("\n" + "-" * 60)
    print("Running PyTorch Inference...")
    print("-" * 60)
    
    results = model(image_path, save=False, verbose=False)
    
    # Process results
    result = results[0]  # Get first result
    
    print(f"\n✓ Inference complete!")
    print(f"\nDetected {len(result.boxes)} objects:")
    print("-" * 60)
    
    # Extract and display detection information
    detections = []
    for idx, box in enumerate(result.boxes):
        # Get box coordinates (xyxy format)
        x1, y1, x2, y2 = box.xyxy[0].cpu().numpy()
        
        # Get confidence and class
        confidence = float(box.conf[0].cpu().numpy())
        class_id = int(box.cls[0].cpu().numpy())
        class_name = model.names[class_id]
        
        detection_info = {
            "index": idx + 1,
            "class": class_name,
            "class_id": class_id,
            "confidence": round(confidence, 4),
            "bbox": {
                "x1": round(float(x1), 2),
                "y1": round(float(y1), 2),
                "x2": round(float(x2), 2),
                "y2": round(float(y2), 2),
                "width": round(float(x2 - x1), 2),
                "height": round(float(y2 - y1), 2)
            }
        }
        
        detections.append(detection_info)
        
        print(f"\n{idx + 1}. {class_name}")
        print(f"   Confidence: {confidence:.4f} ({confidence*100:.2f}%)")
        print(f"   Bounding Box: [{x1:.2f}, {y1:.2f}, {x2:.2f}, {y2:.2f}]")
        print(f"   Size: {x2-x1:.2f} x {y2-y1:.2f} pixels")
    
    # Save results
    print("\n" + "-" * 60)
    print("Saving Results...")
    print("-" * 60)
    
    # Save annotated image
    annotated_image = result.plot()
    output_image_path = output_dir / "pytorch_inference_result.jpg"
    cv2.imwrite(str(output_image_path), annotated_image)
    print(f"✓ Annotated image saved: {output_image_path}")
    
    # Save detection data as JSON
    output_json_path = output_dir / "pytorch_detections.json"
    with open(output_json_path, 'w') as f:
        json.dump({
            "model": "yolo11n.pt (PyTorch)",
            "image": str(image_path),
            "image_size": {"width": image.shape[1], "height": image.shape[0]},
            "num_detections": len(detections),
            "detections": detections
        }, f, indent=2)
    print(f"✓ Detection data saved: {output_json_path}")
    
    print("\n" + "=" * 60)
    print("PyTorch Inference Complete!")
    print("=" * 60)

if __name__ == "__main__":
    main()

