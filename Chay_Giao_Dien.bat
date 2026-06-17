@echo off
title MarkItDown Studio - Launcher
echo Dang khoi dong Giao dien nguoi dung (GUI)...

if exist .venv\Scripts\python.exe (
    .venv\Scripts\python.exe gui.py
) else (
    python gui.py
)
if %ERRORLEVEL% neq 0 (
    echo [X] Co loi xay ra khi khoi chay. Vui long kiem tra Python da duoc cai dat chua.
    pause
)
