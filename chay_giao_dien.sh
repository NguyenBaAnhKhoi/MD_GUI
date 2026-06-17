#!/bin/bash
echo "Dang khoi dong Giao dien nguoi dung (GUI)..."
if [ -f ".venv/bin/python" ]; then
    .venv/bin/python gui.py
else
    python3 gui.py
fi
