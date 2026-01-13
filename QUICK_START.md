# 🚀 Quick Start Guide

## For Complete Beginners (No Python Knowledge Required)

### Step 1: Open Terminal

**On macOS:**
- Press `Cmd + Space`
- Type "Terminal"
- Press Enter

**On Windows:**
- Press `Win + R`
- Type "cmd"
- Press Enter

### Step 2: Navigate to Project

```bash
cd /Users/safeerahmad/Desktop/assessment/yolo-assessment
```

### Step 3: Run Setup (Automated)

**On macOS/Linux:**
```bash
chmod +x setup.sh
./setup.sh
```

**On Windows:**
```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

### Step 4: Activate Virtual Environment

**On macOS/Linux:**
```bash
source venv/bin/activate
```

**On Windows:**
```bash
venv\Scripts\activate
```

You should see `(venv)` at the start of your command prompt.

### Step 5: Run Everything

```bash
python run_all.py
```

This will:
1. ✅ Download the YOLO model and sample image
2. ✅ Run PyTorch inference
3. ✅ Convert model to ONNX
4. ✅ Run ONNX inference
5. ✅ Compare results with IoU

### Step 6: View Results

Check the `outputs/` folder for:
- `pytorch_inference_result.jpg` - PyTorch predictions
- `onnx_inference_result.jpg` - ONNX predictions
- `comparison_visualization.png` - Side-by-side comparison
- `iou_comparison_chart.png` - IoU scores chart
- JSON files with detailed detection data

## ⏱️ Expected Time

- Setup: 2-5 minutes
- Running all scripts: 3-10 minutes
- Total: 5-15 minutes

## 🎯 What Each Script Does (Simple Explanation)

### Script 1: Setup and Download
**What:** Gets the AI model and a test image  
**Why:** We need these files to run the tests  
**Output:** Downloads needed files  

### Script 2: PyTorch Inference
**What:** Uses the AI model to detect objects in the image  
**Why:** This is the original/standard way to run the model  
**Output:** Image with boxes around detected objects + detection data  

### Script 3: Convert to ONNX
**What:** Converts the model to a different format (ONNX)  
**Why:** ONNX format is faster and works on more platforms  
**Output:** A new model file (.onnx)  

### Script 4: ONNX Inference
**What:** Uses the ONNX model to detect objects  
**Why:** To prove the converted model works the same way  
**Output:** Image with boxes around detected objects + detection data  

### Script 5: IoU Comparison
**What:** Compares predictions from both models  
**Why:** To verify both models give the same results  
**Output:** Charts showing how similar the predictions are  

## 🤔 Understanding the Output

### When you see:
```
Detected 3 objects:
1. person
   Confidence: 0.9234 (92.34%)
   Bounding Box: [100.5, 200.3, 400.7, 600.9]
```

**This means:**
- The AI found 3 objects in the image
- First object is a "person"
- The AI is 92.34% sure it's a person
- The box around it starts at position (100.5, 200.3) and ends at (400.7, 600.9)

### When you see:
```
Average IoU: 0.9856 (98.56%)
```

**This means:**
- The PyTorch and ONNX models agree 98.56% on where objects are
- This is excellent! (>95% is considered very good)
- Both models are working correctly

## 🆘 Common Issues

### Issue: "python3: command not found"
**Solution:** Install Python from https://www.python.org/downloads/

### Issue: "Permission denied"
**Solution:** 
```bash
chmod +x setup.sh
```

### Issue: "No module named 'ultralytics'"
**Solution:** Make sure virtual environment is activated:
```bash
source venv/bin/activate  # macOS/Linux
# OR
venv\Scripts\activate     # Windows
```

### Issue: Script fails or errors
**Solution:** 
1. Check you're in the right directory
2. Make sure virtual environment is activated
3. Try reinstalling requirements:
```bash
pip install -r requirements.txt --force-reinstall
```

## 📱 Need More Help?

1. Check `README.md` for detailed documentation
2. Look at the code comments in each script
3. Each script has clear print statements showing what it's doing

## ✅ How to Know It Worked

You should see:
1. ✓ Green checkmarks in terminal output
2. ✓ Files created in `outputs/` folder
3. ✓ Images showing detected objects with boxes
4. ✓ High IoU scores (>95%) in comparison

## 🎓 For the Assessment Video

When recording, show:
1. **Terminal commands** - Show each command you run
2. **Output messages** - Show the script progress
3. **Result files** - Open and show the generated images
4. **Explain** - Talk through what's happening (see README.md for explanations)
5. **AI tool usage** - Mention how Cursor AI helped generate the code

### Video Structure Suggestion:
1. Introduction (30 sec)
2. Show project structure (30 sec)
3. Run scripts and explain each one (5 min)
4. Show and explain results (2 min)
5. Explain AI tool usage (1 min)
6. Show IoU comparison (1 min)
7. Conclusion (30 sec)

**Total: ~10 minutes**

## 🎉 Success!

Once completed, you'll have:
- ✅ Demonstrated PyTorch inference
- ✅ Demonstrated ONNX conversion and inference
- ✅ Shown IoU comparison
- ✅ Created comprehensive documentation
- ✅ Used AI tools effectively (Cursor AI generated all this code!)

---

**Remember:** The README.md file has much more detailed explanations if you need to understand how anything works!

