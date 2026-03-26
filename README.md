# 🎬 Demo Maker - Turn ML Results into Shareable Demos in Seconds

[![CI/CD Pipeline](https://github.com/medissaoui711/dev-demo-kit/actions/workflows/ci.yml/badge.svg)](https://github.com/medissaoui711/dev-demo-kit/actions)
[![PyPI version](https://badge.fury.io/py/dev-demo-kit.svg)](https://badge.fury.io/py/dev-demo-kit)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.7+](https://img.shields.io/badge/python-3.7+-blue.svg)](https://www.python.org/downloads/)

**Stop wasting time on manual demos. Generate professional before/after videos and GIFs with one command.**

## ✨ Why?

You built something amazing. Now show it off.

**Demo Maker** transforms your boring before/after images into:
- 🎥 Professional MP4 videos
- 🖼️ Eye-catching GIFs
- 📊 Side-by-side comparisons
- 🏷️ Auto-labeled transitions

Perfect for:
- 🤖 ML/Computer Vision demos
- 🎨 UI before/after
- 📝 OCR results
- 📊 API visualizations
- 🚀 Portfolio projects

## 🚀 Quick Start

```bash
# Install
pip install dev-demo-kit

# Basic demo (video + GIF)
demo-maker -i before.jpg -a after.jpg -n my_demo

# Professional demo with title + side-by-side
demo-maker -i input.png -a output.png --title "Face Recognition v2" --side-by-side

# Quick GIF for social media
demo-maker -i photo.jpg -a enhanced.jpg --gif-only --high-quality
```
📸 Example Output
Run the command above with your own images to see results!

🎯 Features
Feature	Description
🎬 One Command	No coding required. Works in any project
🏷️ Auto Labels	"BEFORE" / "AFTER" overlays
📝 Title Support	Brand your demos with custom titles
📊 Side-by-Side	Ultimate comparison view
🎥 Multiple Formats	MP4 video + GIF
⚡ High Quality	Professional output ready for sharing
🔧 Flexible	Control duration, FPS, and more
🎨 Transitions	Fade or slide effects
📖 Usage
Basic Usage
bash
demo-maker -i original.jpg -a processed.jpg -n project_demo
Advanced Options
bash
# Full control
demo-maker -i input.jpg -a output.jpg \
  --title "My Awesome Project" \
  --side-by-side \
  --duration 3.0 \
  --fps 30 \
  --high-quality \
  --name final_demo
All Options
Category	Option	Description
Required	-i, --input	Before image path
-a, --annotated	After image path
Visual Effects	--title TEXT	Add title overlay
--side-by-side	Add comparison frame
--no-labels	Remove BEFORE/AFTER labels
--high-quality	Better GIF quality (slower)
--border	Add white border around images
--transition	Transition type (fade/slide)
Technical	-d, --duration	Transition duration (default: 2.0)
--fps	Frames per second (default: 24)
--hold-before	Hold before image (default: 1.0)
--hold-after	Hold after image (default: 1.0)
Output	-n, --name	Output name (default: demo)
--gif-only	Generate only GIF
--video-only	Generate only video
🛠️ Development
Setup
bash
git clone https://github.com/medissaoui711/dev-demo-kit.git
cd dev-demo-kit
pip install -e ".[dev]"
Run Tests
bash
pytest tests/ --cov=demo_kit
Build & Publish
bash
python -m build
twine upload dist/*
🤝 Contributing
Contributions are welcome!

Fork the repo

Create feature branch (git checkout -b feature/amazing)

Commit changes (git commit -m 'Add amazing feature')

Push (git push origin feature/amazing)

Open Pull Request

📝 License
MIT - Use it anywhere, for anything.

⭐ Show Support
If this saved you time:

Star this repo 🌟

Share with your network

Tweet your demos

Built with ❤️ for developers who want to show their work.
