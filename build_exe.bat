@echo off
chcp 65001 >nul
echo =========================================
echo Cloudflare CDN Speed Optimizer - 打包工具
echo 作者: TheWindWa1ker
echo =========================================
echo.

REM 检查Python
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo 错误：未检测到Python环境
    echo 请先安装Python 3.7或更高版本
    pause
    exit /b 1
)

echo 正在检查并安装依赖...
pip install pyinstaller requests urllib3
if %errorlevel% neq 0 (
    echo 依赖安装失败
    pause
    exit /b 1
)

echo.
echo 提示：打包脚本已更新，修复了模块导入问题
echo.
echo 开始打包...
echo.

python build_exe.py

if %errorlevel% equ 0 (
    echo.
    echo =========================================
    echo 打包完成！
    echo =========================================
    echo.
    echo 发布文件在 dist 目录中：
    dir dist\*.exe
    echo.
    echo 压缩包：
    dir dist\*.zip
    echo.
) else (
    echo.
    echo 打包失败，请查看错误信息
)

pause

