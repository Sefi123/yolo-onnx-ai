"""
Script 1: Setup and Download
This script downloads the YOLO model and a sample image for testing.
"""
import os
import requests
from pathlib import Path

def download_file(url, destination):
    """Download a file from URL to destination."""
    print(f"Downloading {url}...")
    response = requests.get(url, stream=True)
    response.raise_for_status()
    
    with open(destination, 'wb') as f:
        for chunk in response.iter_content(chunk_size=8192):
            f.write(chunk)
    print(f"✓ Downloaded to {destination}")

def main():
    # Create directories if they don't exist
    base_dir = Path(__file__).parent.parent
    models_dir = base_dir / "models"
    images_dir = base_dir / "images"
    
    models_dir.mkdir(exist_ok=True)
    images_dir.mkdir(exist_ok=True)
    
    print("=" * 60)
    print("YOLO Assessment - Setup and Download")
    print("=" * 60)
    
    # Download YOLO11n model
    model_path = models_dir / "yolo11n.pt"
    if not model_path.exists():
        # YOLO models are typically downloaded automatically by ultralytics
        # But we can also download manually if needed
        print("\nNote: YOLO11n model will be downloaded automatically by ultralytics")
        print("when running inference for the first time.")
    else:
        print(f"\n✓ Model already exists at {model_path}")
    
    # Download a sample image (using a public image URL)
    image_path = images_dir / "image.png"
    if not image_path.exists():
        # Using a sample image from Ultralytics repository
        sample_image_url = "https://ultralytics.com/images/bus.jpg"
        try:
            download_file(sample_image_url, image_path)
        except Exception as e:
            print(f"\nNote: Automatic download failed: {e}")
            print("Please manually place your image.png in the 'images' folder")
    else:
        print(f"\n✓ Image already exists at {image_path}")
    
    print("\n" + "=" * 60)
    print("Setup complete!")
    print("=" * 60)
    print(f"\nProject structure:")
    print(f"  Models: {models_dir}")
    print(f"  Images: {images_dir}")
    print(f"  Outputs: {base_dir / 'outputs'}")

if __name__ == "__main__":
    main()

