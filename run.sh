#!/bin/bash

echo "========================================="
echo "KeyAuth Speed Optimizer"
echo "========================================="
echo ""

# 检查Python是否安装
if ! command -v python3 &> /dev/null; then
    echo "错误：未检测到Python3环境"
    echo "请先安装Python 3.7或更高版本"
    exit 1
fi

# 检查是否安装了依赖
echo "正在检查依赖..."
python3 -c "import requests; import tkinter" 2>/dev/null
if [ $? -ne 0 ]; then
    echo "正在安装依赖..."
    pip3 install -r requirements.txt
    if [ $? -ne 0 ]; then
        echo "依赖安装失败，请手动运行: pip3 install -r requirements.txt"
        exit 1
    fi
fi

echo ""
echo "正在启动程序..."
echo ""

# 检查是否有root权限
if [ "$EUID" -ne 0 ]; then
    echo "提示：程序未以root权限运行，修改hosts文件可能会失败"
    echo "建议使用 sudo ./run.sh 运行"
    echo ""
fi

python3 main.py

if [ $? -ne 0 ]; then
    echo ""
    echo "程序异常退出"
    read -p "按回车键退出..."
fi

