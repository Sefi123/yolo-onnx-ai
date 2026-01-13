"""
YOLO Assessment - Main Runner Script
This script runs all assessment tasks in sequence.
"""
import subprocess
import sys
from pathlib import Path

def run_script(script_path):
    """Run a Python script and handle errors."""
    print("\n" + "=" * 80)
    print(f"Running: {script_path.name}")
    print("=" * 80)
    
    result = subprocess.run([sys.executable, str(script_path)], capture_output=False)
    
    if result.returncode != 0:
        print(f"\n❌ Error: Script {script_path.name} failed with exit code {result.returncode}")
        return False
    
    return True

def main():
    print("*" * 80)
    print("YOLO ASSESSMENT - COMPLETE PIPELINE")
    print("*" * 80)
    print("\nThis script will run all assessment tasks:")
    print("1. Setup and Download")
    print("2. PyTorch Inference")
    print("3. Convert to ONNX")
    print("4. ONNX Inference")
    print("5. IoU Comparison (Optional)")
    print("\n" + "*" * 80)
    
    base_dir = Path(__file__).parent
    scripts_dir = base_dir / "scripts"
    
    scripts = [
        scripts_dir / "1_setup_and_download.py",
        scripts_dir / "2_pytorch_inference.py",
        scripts_dir / "3_convert_to_onnx.py",
        scripts_dir / "4_onnx_inference.py",
        scripts_dir / "5_iou_comparison.py"
    ]
    
    # Run all scripts
    for script in scripts:
        if not script.exists():
            print(f"\n❌ Error: Script not found: {script}")
            continue
        
        success = run_script(script)
        
        if not success:
            print("\n❌ Pipeline stopped due to error.")
            print("Please fix the error and run again.")
            return
    
    print("\n" + "*" * 80)
    print("✓ ALL TASKS COMPLETED SUCCESSFULLY!")
    print("*" * 80)
    print("\nResults are saved in the 'outputs' folder:")
    print("  - pytorch_inference_result.jpg")
    print("  - onnx_inference_result.jpg")
    print("  - pytorch_detections.json")
    print("  - onnx_detections.json")
    print("  - comparison_visualization.png")
    print("  - iou_comparison_chart.png")
    print("  - comparison_report.json")
    print("\nCheck README.md for detailed documentation!")
    print("*" * 80)

if __name__ == "__main__":
    main()

