@echo off
echo Starting QR Orders Application with Ngrok
echo ========================================
echo.
echo IMPORTANT: You need to set up ngrok authentication first!
echo.
echo 1. Sign up for a free ngrok account at: https://dashboard.ngrok.com/signup
echo 2. Get your authtoken from: https://dashboard.ngrok.com/get-started/your-authtoken
echo 3. Run this command with your actual token:
echo    ngrok config add-authtoken YOUR_ACTUAL_TOKEN_HERE
echo.
echo After setting up your token, this script will work properly.
echo.
echo Starting local server on port 8000...
echo.
start "" python run_server.py
timeout /t 3 /nobreak >nul
echo.
echo Starting ngrok tunnel...
echo.
ngrok http 8000