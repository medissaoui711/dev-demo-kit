#!/bin/bash

echo "🔧 Setting up dev-demo-kit project..."

Install dependencies
pip install -e ".[dev]"

Create example images
python create_examples.py

Run tests
pytest tests/ -v

echo "✅ Setup complete!"
echo ""
echo "Try it out:"
echo " demo-maker -i examples/before.jpg -a examples/after.jpg -n test"
