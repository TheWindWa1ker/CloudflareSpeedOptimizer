@echo off
chcp 65001 >nul
echo =========================================
echo KeyAuth Speed Optimizer
echo =========================================
echo.

REM 检查Python是否安装
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo 错误：未检测到Python环境
    echo 请先安装Python 3.7或更高版本
    echo.
    pause
    exit /b 1
)

REM 检查是否安装了依赖
echo 正在检查依赖...
python -c "import requests; import tkinter" >nul 2>&1
if %errorlevel% neq 0 (
    echo 正在安装依赖...
    pip install -r requirements.txt
    if %errorlevel% neq 0 (
        echo 依赖安装失败，请手动运行: pip install -r requirements.txt
        pause
        exit /b 1
    )
)

echo.
echo 正在启动程序...
echo.
python main.py

if %errorlevel% neq 0 (
    echo.
    echo 程序异常退出
    pause
)

