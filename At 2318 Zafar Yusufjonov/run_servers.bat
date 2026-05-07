@echo off
chcp 65001 >nul
echo ================================
echo   BookWorld - Real vs CGI
echo ================================
echo.

echo [1/2] Django serverni ishga tushirish...
start "Django Server" cmd /k "python manage.py runserver 8000"

timeout /t 3 /nobreak >nul

echo [2/2] CGI serverni ishga tushirish...
start "CGI Server" cmd /k "python cgi_server.py"

timeout /t 3 /nobreak >nul

echo.
echo ================================
echo   Servers are running!
echo ================================
echo.
echo Django: http://127.0.0.1:8000
echo CGI:   http://127.0.0.1:8001/cgi-bin/cgi_app.py
echo.
echo Comparison page: comparison.html
echo.
start comparison.html
