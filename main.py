#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Cloudflare CDN Speed Optimizer
基于 CloudflareSpeedTest 开发的 Cloudflare CDN 速度优化工具
支持任何使用 Cloudflare CDN 的域名

主程序入口文件
"""

import sys
import os
import platform
import ctypes

from gui import MainWindow


def is_admin():
    """
    检查是否以管理员权限运行
    
    Returns:
        是否为管理员
    """
    try:
        if platform.system() == 'Windows':
            return ctypes.windll.shell32.IsUserAnAdmin()
        else:
            return os.geteuid() == 0
    except:
        return False


def run_as_admin():
    """
    请求以管理员权限运行
    """
    if platform.system() == 'Windows':
        try:
            # 在Windows上请求管理员权限
            if not is_admin():
                # 重新运行程序并请求管理员权限
                ctypes.windll.shell32.ShellExecuteW(
                    None, "runas", sys.executable, " ".join(sys.argv), None, 1
                )
                sys.exit(0)
        except Exception as e:
            print(f"请求管理员权限失败: {e}")
            print("注意：修改hosts文件需要管理员权限")
    else:
        print("注意：修改hosts文件需要root权限，请使用 sudo 运行程序")


def print_banner():
    """打印程序横幅"""
    banner = """
    ╔═══════════════════════════════════════════════════════════╗
    ║                                                           ║
    ║     Cloudflare CDN Speed Optimizer v1.0                   ║
    ║     基于 CloudflareSpeedTest 开发                         ║
    ║                                                           ║
    ║     优化 Cloudflare CDN 域名访问速度                      ║
    ║     支持所有使用 Cloudflare CDN 的网站                    ║
    ║     自动测试最快IP并更新Hosts文件                         ║
    ║                                                           ║
    ╚═══════════════════════════════════════════════════════════╝
    """
    print(banner)


def check_dependencies():
    """
    检查依赖是否安装
    
    Returns:
        是否所有依赖都已安装
    """
    required_modules = ['tkinter', 'requests']
    missing_modules = []
    
    for module in required_modules:
        try:
            if module == 'tkinter':
                import tkinter
            elif module == 'requests':
                import requests
        except ImportError:
            missing_modules.append(module)
    
    if missing_modules:
        print("错误：缺少以下依赖模块:")
        for module in missing_modules:
            print(f"  - {module}")
        print("\n请运行以下命令安装依赖:")
        print("  pip install -r requirements.txt")
        return False
    
    return True


def main():
    """主函数"""
    print_banner()
    
    # 检查依赖
    if not check_dependencies():
        input("按回车键退出...")
        sys.exit(1)
    
    # 检查管理员权限（仅提示，不强制）
    if not is_admin():
        print("提示：程序未以管理员权限运行")
        print("修改hosts文件时可能会失败，建议以管理员权限运行程序\n")
        
        # 在Windows上询问是否要以管理员权限重新运行
        if platform.system() == 'Windows':
            choice = input("是否要以管理员权限重新运行? (y/n): ")
            if choice.lower() == 'y':
                run_as_admin()
                return
    else:
        print("✓ 程序正在以管理员权限运行\n")
    
    # 启动GUI
    print("正在启动图形界面...\n")
    try:
        app = MainWindow()
        app.run()
    except KeyboardInterrupt:
        print("\n程序被用户中断")
    except Exception as e:
        print(f"\n程序运行出错: {e}")
        import traceback
        traceback.print_exc()
        input("按回车键退出...")


if __name__ == "__main__":
    main()

