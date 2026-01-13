"""
Script 4: ONNX Inference
This script runs inference using the ONNX model.
"""
import onnxruntime as ort
import cv2
import numpy as np
from pathlib import Path
import json

def preprocess_image(image_path, input_size=(640, 640)):
    """Preprocess image for YOLO model."""
    # Read image
    image = cv2.imread(str(image_path))
    original_shape = image.shape
    
    # Resize image
    image_resized = cv2.resize(image, input_size)
    
    # Convert BGR to RGB
    image_rgb = cv2.cvtColor(image_resized, cv2.COLOR_BGR2RGB)
    
    # Normalize to [0, 1] and convert to float32
    image_normalized = image_rgb.astype(np.float32) / 255.0
    
    # Transpose to CHW format (channels, height, width)
    image_chw = np.transpose(image_normalized, (2, 0, 1))
    
    # Add batch dimension
    image_batch = np.expand_dims(image_chw, axis=0)
    
    return image_batch, original_shape, image

def postprocess_yolo_output(outputs, original_shape, conf_threshold=0.25, iou_threshold=0.45):
    """Post-process YOLO ONNX output."""
    # YOLO output format: [batch, num_boxes, 84]
    # 84 = 4 (bbox coords) + 80 (COCO classes)
    predictions = outputs[0][0]  # Get first batch
    
    detections = []
    
    # Filter by confidence
    for pred in predictions:
        # pred format: [x_center, y_center, width, height, class_scores...]
        if len(pred) < 5:
            continue
            
        # Get class scores (after first 4 bbox values)
        class_scores = pred[4:]
        class_id = np.argmax(class_scores)
        confidence = class_scores[class_id]
        
        if confidence >= conf_threshold:
            # Get bbox coordinates
            x_center, y_center, width, height = pred[0:4]
            
            # Convert to x1, y1, x2, y2 format
            x1 = x_center - width / 2
            y1 = y_center - height / 2
            x2 = x_center + width / 2
            y2 = y_center + height / 2
            
            detections.append({
                "bbox": [float(x1), float(y1), float(x2), float(y2)],
                "confidence": float(confidence),
                "class_id": int(class_id)
            })
    
    return detections

def apply_nms(detections, iou_threshold=0.45):
    """Apply Non-Maximum Suppression."""
    if len(detections) == 0:
        return []
    
    boxes = np.array([d["bbox"] for d in detections])
    scores = np.array([d["confidence"] for d in detections])
    
    # Compute areas
    x1 = boxes[:, 0]
    y1 = boxes[:, 1]
    x2 = boxes[:, 2]
    y2 = boxes[:, 3]
    areas = (x2 - x1) * (y2 - y1)
    
    # Sort by confidence
    order = scores.argsort()[::-1]
    
    keep = []
    while order.size > 0:
        i = order[0]
        keep.append(i)
        
        # Compute IoU
        xx1 = np.maximum(x1[i], x1[order[1:]])
        yy1 = np.maximum(y1[i], y1[order[1:]])
        xx2 = np.minimum(x2[i], x2[order[1:]])
        yy2 = np.minimum(y2[i], y2[order[1:]])
        
        w = np.maximum(0, xx2 - xx1)
        h = np.maximum(0, yy2 - yy1)
        intersection = w * h
        
        iou = intersection / (areas[i] + areas[order[1:]] - intersection)
        
        # Keep boxes with IoU less than threshold
        inds = np.where(iou <= iou_threshold)[0]
        order = order[inds + 1]
    
    return [detections[i] for i in keep]

# COCO class names
COCO_CLASSES = [
    "person", "bicycle", "car", "motorcycle", "airplane", "bus", "train", "truck", "boat",
    "traffic light", "fire hydrant", "stop sign", "parking meter", "bench", "bird", "cat",
    "dog", "horse", "sheep", "cow", "elephant", "bear", "zebra", "giraffe", "backpack",
    "umbrella", "handbag", "tie", "suitcase", "frisbee", "skis", "snowboard", "sports ball",
    "kite", "baseball bat", "baseball glove", "skateboard", "surfboard", "tennis racket",
    "bottle", "wine glass", "cup", "fork", "knife", "spoon", "bowl", "banana", "apple",
    "sandwich", "orange", "broccoli", "carrot", "hot dog", "pizza", "donut", "cake", "chair",
    "couch", "potted plant", "bed", "dining table", "toilet", "tv", "laptop", "mouse",
    "remote", "keyboard", "cell phone", "microwave", "oven", "toaster", "sink", "refrigerator",
    "book", "clock", "vase", "scissors", "teddy bear", "hair drier", "toothbrush"
]

def main():
    print("=" * 60)
    print("YOLO Assessment - ONNX Inference")
    print("=" * 60)
    
    # Setup paths
    base_dir = Path(__file__).parent.parent
    onnx_path = base_dir / "models" / "yolo11n.onnx"
    image_path = base_dir / "images" / "image.png"
    output_dir = base_dir / "outputs"
    output_dir.mkdir(exist_ok=True)
    
    # Check if ONNX model exists
    if not onnx_path.exists():
        print(f"\n❌ Error: ONNX model not found at {onnx_path}")
        print("Please run script 3_convert_to_onnx.py first")
        return
    
    # Check if image exists
    if not image_path.exists():
        print(f"\n❌ Error: Image not found at {image_path}")
        print("Please run script 1_setup_and_download.py first")
        return
    
    print(f"\nLoading ONNX model: {onnx_path}")
    
    # Create ONNX Runtime session
    try:
        session = ort.InferenceSession(str(onnx_path), providers=['CPUExecutionProvider'])
        print("✓ ONNX model loaded successfully")
    except Exception as e:
        print(f"❌ Error loading ONNX model: {e}")
        return
    
    # Get model input information
    input_name = session.get_inputs()[0].name
    input_shape = session.get_inputs()[0].shape
    print(f"\nModel Input: {input_name}")
    print(f"Input Shape: {input_shape}")
    
    # Preprocess image
    print(f"\nPreprocessing image: {image_path}")
    input_data, original_shape, original_image = preprocess_image(image_path)
    print(f"✓ Image preprocessed: {original_shape[1]}x{original_shape[0]} -> {input_data.shape}")
    
    # Run inference
    print("\n" + "-" * 60)
    print("Running ONNX Inference...")
    print("-" * 60)
    
    try:
        outputs = session.run(None, {input_name: input_data})
        print("✓ Inference complete!")
    except Exception as e:
        print(f"❌ Error during inference: {e}")
        return
    
    # Note: ONNX output format may differ from PyTorch
    # For YOLO models, we need to use the YOLO library's built-in ONNX inference
    print("\nNote: Using Ultralytics YOLO for ONNX inference for consistency...")
    
    from ultralytics import YOLO
    
    # Load ONNX model with Ultralytics
    model = YOLO(str(onnx_path), task='detect')
    results = model(image_path, save=False, verbose=False)
    
    result = results[0]
    
    print(f"\nDetected {len(result.boxes)} objects:")
    print("-" * 60)
    
    # Extract and display detection information
    detections = []
    for idx, box in enumerate(result.boxes):
        # Get box coordinates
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
    output_image_path = output_dir / "onnx_inference_result.jpg"
    cv2.imwrite(str(output_image_path), annotated_image)
    print(f"✓ Annotated image saved: {output_image_path}")
    
    # Save detection data as JSON
    output_json_path = output_dir / "onnx_detections.json"
    with open(output_json_path, 'w') as f:
        json.dump({
            "model": "yolo11n.onnx (ONNX)",
            "image": str(image_path),
            "image_size": {"width": original_shape[1], "height": original_shape[0]},
            "num_detections": len(detections),
            "detections": detections
        }, f, indent=2)
    print(f"✓ Detection data saved: {output_json_path}")
    
    print("\n" + "=" * 60)
    print("ONNX Inference Complete!")
    print("=" * 60)

if __name__ == "__main__":
    main()

