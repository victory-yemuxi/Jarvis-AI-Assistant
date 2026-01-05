@echo off
echo ==========================================
echo       Jarvis Industrial Installer
echo ==========================================
echo 1. Creating Virtual Environment...
python -m venv venv

echo 2. Activating Environment...
call venv\Scripts\activate

echo 3. Installing Dependencies (This may take a while)...
pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple

echo ==========================================
echo       Installation Complete!
echo ==========================================
echo Starting Jarvis...
python main.py
pause