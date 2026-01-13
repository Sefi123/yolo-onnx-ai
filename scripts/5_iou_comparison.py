"""
Script 5: IoU Comparison (Optional)
This script compares the predictions from PyTorch and ONNX models using IoU.
"""
import json
import numpy as np
from pathlib import Path
import matplotlib.pyplot as plt
import cv2

def calculate_iou(box1, box2):
    """
    Calculate Intersection over Union (IoU) between two bounding boxes.
    Boxes are in format [x1, y1, x2, y2]
    """
    # Get coordinates
    x1_1, y1_1, x2_1, y2_1 = box1
    x1_2, y1_2, x2_2, y2_2 = box2
    
    # Calculate intersection area
    x1_i = max(x1_1, x1_2)
    y1_i = max(y1_1, y1_2)
    x2_i = min(x2_1, x2_2)
    y2_i = min(y2_1, y2_2)
    
    if x2_i < x1_i or y2_i < y1_i:
        return 0.0  # No intersection
    
    intersection_area = (x2_i - x1_i) * (y2_i - y1_i)
    
    # Calculate union area
    box1_area = (x2_1 - x1_1) * (y2_1 - y1_1)
    box2_area = (x2_2 - x1_2) * (y2_2 - y1_2)
    union_area = box1_area + box2_area - intersection_area
    
    # Calculate IoU
    iou = intersection_area / union_area if union_area > 0 else 0.0
    
    return iou

def match_detections(pytorch_dets, onnx_dets, iou_threshold=0.5):
    """Match detections between PyTorch and ONNX based on IoU."""
    matches = []
    unmatched_pytorch = list(range(len(pytorch_dets)))
    unmatched_onnx = list(range(len(onnx_dets)))
    
    # For each PyTorch detection, find best matching ONNX detection
    for pt_idx, pt_det in enumerate(pytorch_dets):
        pt_box = [
            pt_det["bbox"]["x1"],
            pt_det["bbox"]["y1"],
            pt_det["bbox"]["x2"],
            pt_det["bbox"]["y2"]
        ]
        
        best_iou = 0
        best_onnx_idx = -1
        
        for onnx_idx, onnx_det in enumerate(onnx_dets):
            if onnx_idx not in unmatched_onnx:
                continue
                
            onnx_box = [
                onnx_det["bbox"]["x1"],
                onnx_det["bbox"]["y1"],
                onnx_det["bbox"]["x2"],
                onnx_det["bbox"]["y2"]
            ]
            
            iou = calculate_iou(pt_box, onnx_box)
            
            if iou > best_iou and iou >= iou_threshold:
                best_iou = iou
                best_onnx_idx = onnx_idx
        
        if best_onnx_idx != -1:
            matches.append({
                "pytorch_idx": pt_idx,
                "onnx_idx": best_onnx_idx,
                "iou": best_iou,
                "pytorch_class": pt_det["class"],
                "onnx_class": onnx_dets[best_onnx_idx]["class"],
                "pytorch_conf": pt_det["confidence"],
                "onnx_conf": onnx_dets[best_onnx_idx]["confidence"]
            })
            unmatched_pytorch.remove(pt_idx)
            unmatched_onnx.remove(best_onnx_idx)
    
    return matches, unmatched_pytorch, unmatched_onnx

def create_comparison_visualization(image_path, pytorch_data, onnx_data, matches, output_path):
    """Create side-by-side visualization of PyTorch and ONNX results."""
    # Read original image
    image = cv2.imread(str(image_path))
    image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
    
    # Create figure with two subplots
    fig, axes = plt.subplots(1, 2, figsize=(20, 10))
    
    # PyTorch results
    ax1 = axes[0]
    ax1.imshow(image_rgb)
    ax1.set_title("PyTorch Model Predictions", fontsize=16, fontweight='bold')
    ax1.axis('off')
    
    for det in pytorch_data["detections"]:
        bbox = det["bbox"]
        x1, y1 = bbox["x1"], bbox["y1"]
        x2, y2 = bbox["x2"], bbox["y2"]
        w, h = x2 - x1, y2 - y1
        
        rect = plt.Rectangle((x1, y1), w, h, fill=False, color='green', linewidth=2)
        ax1.add_patch(rect)
        
        label = f'{det["class"]} {det["confidence"]:.2f}'
        ax1.text(x1, y1 - 5, label, color='white', fontsize=10,
                bbox=dict(boxstyle='round', facecolor='green', alpha=0.7))
    
    # ONNX results
    ax2 = axes[1]
    ax2.imshow(image_rgb)
    ax2.set_title("ONNX Model Predictions", fontsize=16, fontweight='bold')
    ax2.axis('off')
    
    for det in onnx_data["detections"]:
        bbox = det["bbox"]
        x1, y1 = bbox["x1"], bbox["y1"]
        x2, y2 = bbox["x2"], bbox["y2"]
        w, h = x2 - x1, y2 - y1
        
        rect = plt.Rectangle((x1, y1), w, h, fill=False, color='blue', linewidth=2)
        ax2.add_patch(rect)
        
        label = f'{det["class"]} {det["confidence"]:.2f}'
        ax2.text(x1, y1 - 5, label, color='white', fontsize=10,
                bbox=dict(boxstyle='round', facecolor='blue', alpha=0.7))
    
    plt.tight_layout()
    plt.savefig(output_path, dpi=150, bbox_inches='tight')
    plt.close()

def create_iou_chart(matches, output_path):
    """Create a chart showing IoU scores for matched detections."""
    if not matches:
        print("No matches to visualize")
        return
    
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(12, 10))
    
    # IoU scores bar chart
    match_labels = [f'{m["pytorch_class"]}\n(Match {i+1})' for i, m in enumerate(matches)]
    iou_scores = [m["iou"] for m in matches]
    
    colors = ['green' if iou >= 0.9 else 'yellow' if iou >= 0.7 else 'orange' for iou in iou_scores]
    
    ax1.bar(range(len(matches)), iou_scores, color=colors, alpha=0.7)
    ax1.set_xlabel('Matched Detections', fontsize=12)
    ax1.set_ylabel('IoU Score', fontsize=12)
    ax1.set_title('IoU Scores for Matched Detections (PyTorch vs ONNX)', fontsize=14, fontweight='bold')
    ax1.set_xticks(range(len(matches)))
    ax1.set_xticklabels(match_labels, rotation=45, ha='right')
    ax1.axhline(y=0.5, color='r', linestyle='--', label='IoU Threshold (0.5)')
    ax1.axhline(y=0.9, color='g', linestyle='--', label='Excellent (0.9)')
    ax1.legend()
    ax1.grid(axis='y', alpha=0.3)
    ax1.set_ylim([0, 1.0])
    
    # Confidence comparison
    pytorch_confs = [m["pytorch_conf"] for m in matches]
    onnx_confs = [m["onnx_conf"] for m in matches]
    
    x = np.arange(len(matches))
    width = 0.35
    
    ax2.bar(x - width/2, pytorch_confs, width, label='PyTorch', color='green', alpha=0.7)
    ax2.bar(x + width/2, onnx_confs, width, label='ONNX', color='blue', alpha=0.7)
    
    ax2.set_xlabel('Matched Detections', fontsize=12)
    ax2.set_ylabel('Confidence Score', fontsize=12)
    ax2.set_title('Confidence Score Comparison', fontsize=14, fontweight='bold')
    ax2.set_xticks(x)
    ax2.set_xticklabels(match_labels, rotation=45, ha='right')
    ax2.legend()
    ax2.grid(axis='y', alpha=0.3)
    ax2.set_ylim([0, 1.0])
    
    plt.tight_layout()
    plt.savefig(output_path, dpi=150, bbox_inches='tight')
    plt.close()

def main():
    print("=" * 60)
    print("YOLO Assessment - IoU Comparison")
    print("=" * 60)
    
    # Setup paths
    base_dir = Path(__file__).parent.parent
    pytorch_json = base_dir / "outputs" / "pytorch_detections.json"
    onnx_json = base_dir / "outputs" / "onnx_detections.json"
    image_path = base_dir / "images" / "image.png"
    output_dir = base_dir / "outputs"
    
    # Check if files exist
    if not pytorch_json.exists():
        print(f"\n❌ Error: PyTorch results not found at {pytorch_json}")
        print("Please run script 2_pytorch_inference.py first")
        return
    
    if not onnx_json.exists():
        print(f"\n❌ Error: ONNX results not found at {onnx_json}")
        print("Please run script 4_onnx_inference.py first")
        return
    
    # Load detection results
    print("\nLoading detection results...")
    with open(pytorch_json, 'r') as f:
        pytorch_data = json.load(f)
    
    with open(onnx_json, 'r') as f:
        onnx_data = json.load(f)
    
    print(f"✓ PyTorch detections: {pytorch_data['num_detections']}")
    print(f"✓ ONNX detections: {onnx_data['num_detections']}")
    
    # Match detections
    print("\n" + "-" * 60)
    print("Matching detections between models...")
    print("-" * 60)
    
    matches, unmatched_pt, unmatched_onnx = match_detections(
        pytorch_data["detections"],
        onnx_data["detections"],
        iou_threshold=0.5
    )
    
    print(f"\n✓ Matched detections: {len(matches)}")
    print(f"  Unmatched PyTorch: {len(unmatched_pt)}")
    print(f"  Unmatched ONNX: {len(unmatched_onnx)}")
    
    # Display match details
    if matches:
        print("\nMatched Detections:")
        print("-" * 60)
        for i, match in enumerate(matches):
            print(f"\nMatch {i+1}:")
            print(f"  Class: {match['pytorch_class']} (PyTorch) vs {match['onnx_class']} (ONNX)")
            print(f"  Confidence: {match['pytorch_conf']:.4f} (PyTorch) vs {match['onnx_conf']:.4f} (ONNX)")
            print(f"  IoU Score: {match['iou']:.4f}")
            
            # Calculate confidence difference
            conf_diff = abs(match['pytorch_conf'] - match['onnx_conf'])
            print(f"  Confidence Difference: {conf_diff:.4f}")
            
            # Assess match quality
            if match['iou'] >= 0.9 and conf_diff < 0.05:
                print("  Assessment: ✓ Excellent match")
            elif match['iou'] >= 0.7:
                print("  Assessment: ✓ Good match")
            else:
                print("  Assessment: ⚠ Fair match")
    
    # Calculate average IoU
    if matches:
        avg_iou = sum(m["iou"] for m in matches) / len(matches)
        print(f"\n{'=' * 60}")
        print(f"Average IoU: {avg_iou:.4f}")
        print(f"{'=' * 60}")
    
    # Create visualizations
    print("\n" + "-" * 60)
    print("Creating visualizations...")
    print("-" * 60)
    
    # Side-by-side comparison
    comparison_path = output_dir / "comparison_visualization.png"
    create_comparison_visualization(image_path, pytorch_data, onnx_data, matches, comparison_path)
    print(f"✓ Comparison visualization saved: {comparison_path}")
    
    # IoU chart
    if matches:
        iou_chart_path = output_dir / "iou_comparison_chart.png"
        create_iou_chart(matches, iou_chart_path)
        print(f"✓ IoU chart saved: {iou_chart_path}")
    
    # Save comparison report
    report_path = output_dir / "comparison_report.json"
    with open(report_path, 'w') as f:
        json.dump({
            "pytorch_detections": pytorch_data['num_detections'],
            "onnx_detections": onnx_data['num_detections'],
            "matched_detections": len(matches),
            "unmatched_pytorch": len(unmatched_pt),
            "unmatched_onnx": len(unmatched_onnx),
            "average_iou": sum(m["iou"] for m in matches) / len(matches) if matches else 0,
            "matches": matches
        }, f, indent=2)
    print(f"✓ Comparison report saved: {report_path}")
    
    print("\n" + "=" * 60)
    print("IoU Comparison Complete!")
    print("=" * 60)

if __name__ == "__main__":
    main()

