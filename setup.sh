#!/bin/bash

# YOLO Assessment - Automated Setup Script
# This script sets up the complete environment

echo "=========================================="
echo "YOLO Assessment - Automated Setup"
echo "=========================================="

# Check Python version
echo ""
echo "Checking Python version..."
python3 --version

if [ $? -ne 0 ]; then
    echo "❌ Error: Python 3 is not installed"
    echo "Please install Python 3.8 or higher"
    exit 1
fi

echo "✓ Python is installed"

# Create virtual environment
echo ""
echo "Creating virtual environment..."
python3 -m venv venv

if [ $? -ne 0 ]; then
    echo "❌ Error: Failed to create virtual environment"
    exit 1
fi

echo "✓ Virtual environment created"

# Activate virtual environment
echo ""
echo "Activating virtual environment..."
source venv/bin/activate

# Upgrade pip
echo ""
echo "Upgrading pip..."
pip install --upgrade pip

# Install requirements
echo ""
echo "Installing required packages..."
echo "This may take a few minutes..."
pip install -r requirements.txt

if [ $? -ne 0 ]; then
    echo "❌ Error: Failed to install requirements"
    exit 1
fi

echo ""
echo "=========================================="
echo "✓ Setup Complete!"
echo "=========================================="
echo ""
echo "To run the assessment:"
echo "  1. Activate the virtual environment:"
echo "     source venv/bin/activate"
echo ""
echo "  2. Run the complete pipeline:"
echo "     python run_all.py"
echo ""
echo "  OR run scripts individually:"
echo "     python scripts/1_setup_and_download.py"
echo "     python scripts/2_pytorch_inference.py"
echo "     python scripts/3_convert_to_onnx.py"
echo "     python scripts/4_onnx_inference.py"
echo "     python scripts/5_iou_comparison.py"
echo ""
echo "=========================================="

