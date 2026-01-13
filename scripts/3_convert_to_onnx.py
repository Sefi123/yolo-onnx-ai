"""
Script 3: Convert PyTorch Model to ONNX
This script converts the YOLO PyTorch model to ONNX format.
"""
from ultralytics import YOLO
from pathlib import Path
import onnx

def main():
    print("=" * 60)
    print("YOLO Assessment - Convert to ONNX")
    print("=" * 60)
    
    # Setup paths
    base_dir = Path(__file__).parent.parent
    model_path = base_dir / "models" / "yolo11n.pt"
    output_dir = base_dir / "models"
    onnx_path = output_dir / "yolo11n.onnx"
    
    print(f"\nLoading PyTorch model: {model_path}")
    
    # Load YOLO model
    try:
        model = YOLO("yolo11n.pt")
    except Exception as e:
        print(f"❌ Error loading model: {e}")
        return
    
    print("✓ Model loaded successfully")
    
    # Convert to ONNX
    print("\n" + "-" * 60)
    print("Converting to ONNX format...")
    print("-" * 60)
    print("\nThis may take a minute...")
    
    try:
        # Export to ONNX
        # The export method will create the ONNX file
        onnx_model_path = model.export(format="onnx", dynamic=False, simplify=True)
        
        print(f"\n✓ Conversion successful!")
        print(f"✓ ONNX model saved at: {onnx_model_path}")
        
        # Verify the ONNX model
        print("\n" + "-" * 60)
        print("Verifying ONNX model...")
        print("-" * 60)
        
        # Load and check the ONNX model
        onnx_model = onnx.load(onnx_model_path)
        onnx.checker.check_model(onnx_model)
        
        print("✓ ONNX model is valid!")
        
        # Display model information
        print("\nONNX Model Information:")
        print(f"  IR Version: {onnx_model.ir_version}")
        print(f"  Producer: {onnx_model.producer_name}")
        print(f"  Graph nodes: {len(onnx_model.graph.node)}")
        
        # Display input information
        print("\n  Inputs:")
        for input_tensor in onnx_model.graph.input:
            print(f"    - {input_tensor.name}")
            shape = [dim.dim_value for dim in input_tensor.type.tensor_type.shape.dim]
            print(f"      Shape: {shape}")
        
        # Display output information
        print("\n  Outputs:")
        for output_tensor in onnx_model.graph.output:
            print(f"    - {output_tensor.name}")
        
        # Move the ONNX file to our models directory if it's not already there
        import shutil
        if str(onnx_model_path) != str(onnx_path):
            shutil.move(str(onnx_model_path), str(onnx_path))
            print(f"\n✓ Moved ONNX model to: {onnx_path}")
        
    except Exception as e:
        print(f"\n❌ Error during conversion: {e}")
        import traceback
        traceback.print_exc()
        return
    
    print("\n" + "=" * 60)
    print("ONNX Conversion Complete!")
    print("=" * 60)

if __name__ == "__main__":
    main()

