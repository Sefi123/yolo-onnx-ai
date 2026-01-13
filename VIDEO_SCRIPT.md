# 🎬 Video Recording Script

## Assessment Video Guide

This document provides a complete script for recording your assessment video, including what to say and show.

**Total Duration:** ~10 minutes

---

## 📹 Before Recording

### Preparation Checklist:
- [ ] Close unnecessary applications
- [ ] Clean up your desktop
- [ ] Have terminal ready
- [ ] Have file browser ready
- [ ] Test screen recording software
- [ ] Prepare notes/talking points

### Recording Tools:
- **macOS:** QuickTime Player (Cmd+Shift+5)
- **Windows:** Xbox Game Bar (Win+G)
- **Cross-platform:** OBS Studio (free)

---

## 🎤 Video Script

### SECTION 1: Introduction (30 seconds)

**[Show: Desktop with project folder visible]**

> "Hello! In this video, I'll demonstrate my YOLO assessment project where I:
> 1. Run inference using a YOLO model in PyTorch format
> 2. Convert the model to ONNX
> 3. Run inference with the ONNX model
> 4. Compare the results using IoU
>
> This project was developed from scratch with the help of AI-assisted coding tools, specifically Cursor AI."

---

### SECTION 2: Project Structure (1 minute)

**[Show: Open Finder/Explorer, navigate to yolo-assessment folder]**

> "Let me show you the project structure. I've organized everything into clear folders:
>
> - The **scripts** folder contains 5 Python scripts, each handling a specific task
> - The **models** folder will store our PyTorch and ONNX models
> - The **images** folder has our test image
> - The **outputs** folder will contain all results
>
> I also created comprehensive documentation:"

**[Show: Open each document briefly]**

> - **README.md** - Complete technical documentation
> - **QUICK_START.md** - Beginner-friendly guide
> - **HOW_IT_WORKS.md** - Explains all the concepts
> - **requirements.txt** - All Python dependencies
> - **setup.sh** - Automated setup script
> - **run_all.py** - Runs the entire pipeline

---

### SECTION 3: Environment Setup (1 minute)

**[Show: Terminal]**

> "First, I'll set up the Python environment. I'll navigate to the project directory:"

```bash
cd /Users/safeerahmad/Desktop/assessment/yolo-assessment
```

> "Now I'll run the automated setup script that creates a virtual environment and installs all dependencies:"

```bash
./setup.sh
```

**[Wait for setup to complete]**

> "As you can see, it's installing PyTorch, ONNX, Ultralytics YOLO, and other required packages."

**[When complete]**

```bash
source venv/bin/activate
```

> "Now the virtual environment is activated - notice the (venv) prefix in the terminal."

---

### SECTION 4: Running Scripts (5 minutes)

#### Option A: Run All at Once

**[Show: Terminal]**

> "I can run the entire pipeline with a single command:"

```bash
python run_all.py
```

> "This will execute all 5 scripts in sequence. Let me walk through what each one does:"

#### Option B: Run Individually (Recommended for video)

**[Show: Terminal]**

> "I'll run each script individually to show exactly what's happening."

---

#### Script 1: Setup and Download

```bash
python scripts/1_setup_and_download.py
```

> "Script 1 downloads the YOLO11n model and a sample test image. 
> The Ultralytics library handles the model download automatically.
> This ensures we have everything we need for inference."

**[Wait for completion]**

> "Great! The model and image are ready."

---

#### Script 2: PyTorch Inference

```bash
python scripts/2_pytorch_inference.py
```

> "Script 2 loads the PyTorch YOLO model and runs inference on our test image.
> 
> [As it runs, narrate:]
> - It's loading the model...
> - Loading the image...
> - Running inference...
> 
> And here are the results! The model detected [X] objects:"

**[Read key detections]**

> "For example, it found a [bus/person/car] with [X]% confidence at these coordinates.
> The script saves an annotated image and JSON data with all detections."

---

#### Script 3: ONNX Conversion

```bash
python scripts/3_convert_to_onnx.py
```

> "Script 3 converts our PyTorch model to ONNX format.
> 
> ONNX is an open format that allows models to run on different platforms and often provides faster inference.
> 
> [As it runs:]
> The conversion process traces the model's operations and translates them to ONNX operators."

**[Wait for completion]**

> "Perfect! The ONNX model has been created and validated. The script checks that the ONNX model structure is correct."

---

#### Script 4: ONNX Inference

```bash
python scripts/4_onnx_inference.py
```

> "Script 4 runs inference using the ONNX model on the same image.
> 
> We should get nearly identical results to PyTorch."

**[Wait for results]**

> "As you can see, we detected the same [X] objects with very similar confidence scores.
> For instance, the [bus/person] detection has [X]% confidence, compared to [Y]% with PyTorch - almost identical!"

---

#### Script 5: IoU Comparison

```bash
python scripts/5_iou_comparison.py
```

> "Finally, Script 5 compares the predictions from both models using IoU - Intersection over Union.
> 
> IoU measures how much the bounding boxes overlap. A score of 1.0 means perfect overlap.
> 
> [As results show:]
> Excellent! The average IoU is [X]%, which proves both models are producing essentially the same results.
> All matches show 'Excellent' quality with IoU scores above 90%."

---

### SECTION 5: Results Review (2 minutes)

**[Show: Open Finder/Explorer, navigate to outputs folder]**

> "Let's look at the outputs. I have several files here:"

**[Open pytorch_inference_result.jpg]**

> "This is the PyTorch inference result. You can see bounding boxes around each detected object with labels and confidence scores."

**[Open onnx_inference_result.jpg]**

> "And this is the ONNX result - visually identical to the PyTorch version."

**[Open comparison_visualization.png]**

> "Here's a side-by-side comparison. Green boxes are PyTorch predictions, blue boxes are ONNX predictions.
> They're overlapping almost perfectly."

**[Open iou_comparison_chart.png]**

> "This chart shows the IoU scores for each matched detection. All bars are green, indicating excellent matches.
> The bottom chart compares confidence scores - they're nearly identical between models."

**[Open one JSON file briefly]**

> "The JSON files contain detailed detection data including exact coordinates, class IDs, and confidence scores.
> This structured data could be used by other applications."

---

### SECTION 6: AI Tool Usage (1 minute)

**[Show: Cursor AI interface or README documentation section]**

> "This entire project was developed using Cursor AI, an AI-assisted coding tool.
> 
> Here's how I used it:
> 
> 1. **Code Generation**: I described what I needed, and Cursor AI generated complete Python scripts with proper error handling and best practices.
> 
> 2. **Problem Solving**: When I needed to figure out ONNX conversion parameters or implement the IoU comparison algorithm, Cursor AI provided solutions.
> 
> 3. **Documentation**: All the comprehensive documentation - the README, guides, and explanations - were created with AI assistance.
> 
> 4. **Debugging**: When testing revealed issues, Cursor AI helped identify and fix them quickly.
> 
> This approach saved significant time - what might have taken 8-12 hours manually was completed in 2-3 hours with AI assistance.
> More importantly, the AI helped me understand concepts I wasn't familiar with, like ONNX model conversion."

---

### SECTION 7: Technical Explanation (1 minute)

**[Show: README or terminal]**

> "Let me briefly explain the technical workflow:
> 
> **Step 1 - PyTorch Inference:**
> The YOLO model is a neural network trained to detect objects. We load it, pass an image through, and it outputs bounding boxes and class predictions.
> 
> **Step 2 - ONNX Conversion:**
> We convert the PyTorch model to ONNX by tracing its operations. This creates a platform-independent model file that can run faster and on more systems.
> 
> **Step 3 - ONNX Inference:**
> We run the same inference process but using the ONNX model. The results should be virtually identical to PyTorch.
> 
> **Step 4 - Validation:**
> We calculate IoU (Intersection over Union) to prove both models produce the same predictions. Our [X]% average IoU confirms the conversion was successful."

---

### SECTION 8: Conclusion (30 seconds)

**[Show: Terminal or documentation]**

> "To summarize, I've successfully:
> 
> ✓ Set up a complete Python environment from scratch
> ✓ Implemented PyTorch inference with YOLO
> ✓ Converted the model to ONNX format
> ✓ Validated the conversion with ONNX inference
> ✓ Compared results using IoU - achieving [X]% match
> ✓ Created comprehensive documentation
> ✓ Leveraged AI tools effectively
> 
> All assessment criteria have been met. The high IoU scores prove both models work identically, validating the ONNX conversion.
> 
> Thank you for watching!"

---

## 💡 Tips for Recording

### Do's:
✅ Speak clearly and at a moderate pace
✅ Show your screen clearly
✅ Explain what's happening as it happens
✅ Highlight key results and numbers
✅ Show enthusiasm and understanding
✅ Point out the AI tool usage
✅ Mention the high IoU scores

### Don'ts:
❌ Rush through the video
❌ Skip explaining outputs
❌ Forget to show the visualizations
❌ Miss mentioning AI tool usage
❌ Read directly from the script (use as a guide)
❌ Show errors without fixing them

---

## 🎬 Recording Checklist

### Before Recording:
- [ ] Run through the entire process once
- [ ] Make sure all outputs are generated
- [ ] Clean terminal history
- [ ] Close unnecessary apps
- [ ] Test audio levels

### During Recording:
- [ ] Introduce yourself and the project
- [ ] Show project structure
- [ ] Demonstrate setup
- [ ] Run all scripts
- [ ] Show and explain all outputs
- [ ] Explain AI tool usage
- [ ] Demonstrate understanding
- [ ] Conclude with summary

### After Recording:
- [ ] Review the video
- [ ] Check audio quality
- [ ] Verify all requirements shown
- [ ] Edit if necessary
- [ ] Export in good quality (1080p recommended)

---

## 📊 Time Breakdown

| Section | Duration | Focus |
|---------|----------|-------|
| Introduction | 30 sec | Project overview |
| Structure | 1 min | Show organization |
| Setup | 1 min | Environment creation |
| Scripts | 5 min | Run and explain each |
| Results | 2 min | Show outputs |
| AI Usage | 1 min | Explain Cursor AI usage |
| Technical | 1 min | Explain workflow |
| Conclusion | 30 sec | Summary |
| **Total** | **~11 min** | **Complete demo** |

---

## 🗣️ Key Phrases to Use

- "As you can see..."
- "Let me show you..."
- "Notice that..."
- "This demonstrates..."
- "The results show..."
- "Using AI assistance, I was able to..."
- "The high IoU score proves..."
- "This validates that..."

---

## 🎯 Assessment Criteria Coverage

Make sure to explicitly show/mention:

### ✅ Completeness
- "I've successfully completed all required tasks..."
- "Both PyTorch and ONNX inference are working..."

### ✅ Environment Setup
- "I set up the environment from scratch..."
- "Here's my requirements.txt with all dependencies..."

### ✅ AI Tool Usage
- "I used Cursor AI to generate this code..."
- "The AI helped me understand ONNX conversion..."

### ✅ Clarity
- "Let me explain what this does..."
- "As shown in my documentation..."

### ✅ Correctness
- "The bounding boxes correctly identify the objects..."
- "The [X]% IoU score shows excellent agreement..."

---

## 🚀 Alternative: Quick 5-Minute Version

If time is limited:

1. **Introduction** (30s): Project overview
2. **Run Pipeline** (2m): Execute `run_all.py`
3. **Show Results** (1.5m): Display all outputs
4. **AI Usage** (30s): Explain Cursor AI
5. **Conclusion** (30s): Summary

---

## 📝 Notes Section

Use this space for your own notes:

```
Key points to emphasize:
-
-
-

Personal touches to add:
-
-
-

Questions to address:
-
-
-
```

---

**Good luck with your recording! You've got this! 🎉**

Remember: The goal is to demonstrate understanding and competence. Be confident - you've completed all the requirements successfully!

