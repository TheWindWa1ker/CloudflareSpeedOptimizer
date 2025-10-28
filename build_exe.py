#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
打包脚本 - 将项目打包为 exe 可执行文件
使用 PyInstaller
"""

import os
import sys
import shutil
import subprocess


def check_pyinstaller():
    """检查 PyInstaller 是否安装"""
    try:
        import PyInstaller
        print(f"✓ PyInstaller 已安装 (版本: {PyInstaller.__version__})")
        return True
    except ImportError:
        print("✗ PyInstaller 未安装")
        print("\n正在安装 PyInstaller...")
        try:
            subprocess.check_call([sys.executable, "-m", "pip", "install", "pyinstaller"])
            print("✓ PyInstaller 安装成功")
            return True
        except Exception as e:
            print(f"✗ PyInstaller 安装失败: {e}")
            return False


def clean_build_dirs():
    """清理之前的构建目录"""
    dirs_to_clean = ['build', 'dist', '__pycache__']
    files_to_clean = ['*.spec']
    
    print("\n清理构建目录...")
    for dir_name in dirs_to_clean:
        if os.path.exists(dir_name):
            shutil.rmtree(dir_name)
            print(f"  已删除: {dir_name}/")
    
    for file_pattern in files_to_clean:
        import glob
        for file in glob.glob(file_pattern):
            os.remove(file)
            print(f"  已删除: {file}")


def build_exe():
    """构建 exe 文件"""
    print("\n开始构建 exe 文件...")
    print("=" * 60)
    
    # 检查是否存在 spec 文件
    spec_file = 'CloudflareSpeedOptimizer.spec'
    if os.path.exists(spec_file):
        print(f"✓ 使用 spec 文件: {spec_file}")
        cmd = ['pyinstaller', spec_file]
    else:
        print("⚠ 未找到 spec 文件，使用命令行参数")
        # 检查图标文件
        icon_file = 'icon.ico'
        has_icon = os.path.exists(icon_file)
        
        # PyInstaller 命令参数
        cmd = [
            'pyinstaller',
            '--name=CloudflareSpeedOptimizer',
            '--onefile',
            '--windowed',
            '--clean',
            '--noconfirm',
            '--paths=.',  # 添加当前目录到Python路径
            
            # 隐藏导入
            '--hidden-import=tkinter',
            '--hidden-import=tkinter.ttk',
            '--hidden-import=tkinter.scrolledtext',
            '--hidden-import=requests',
            '--hidden-import=urllib3',
            '--hidden-import=gui',
            '--hidden-import=speed_test',
            '--hidden-import=hosts_manager',
            '--hidden-import=language',
            '--hidden-import=config',
        ]
        
        if has_icon:
            cmd.append(f'--icon={icon_file}')
        
        cmd.append('main.py')
    
    print(f"执行命令: {' '.join(cmd)}")
    print("=" * 60)
    
    try:
        result = subprocess.run(cmd, check=True, capture_output=False)
        print("\n" + "=" * 60)
        print("✓ 构建成功！")
        print("=" * 60)
        return True
    except subprocess.CalledProcessError as e:
        print("\n" + "=" * 60)
        print(f"✗ 构建失败: {e}")
        print("=" * 60)
        return False

def create_zip():
    """创建发布压缩包"""
    print("\n创建发布压缩包...")
    
    try:
        import zipfile
        
        # 获取版本号
        version = "1.0.0"
        try:
            with open('__init__.py', 'r', encoding='utf-8') as f:
                for line in f:
                    if '__version__' in line:
                        version = line.split('=')[1].strip().strip('"').strip("'")
                        break
        except:
            pass
        
        zip_name = f'CloudflareSpeedOptimizer_v{version}_Windows.zip'
        zip_path = os.path.join('dist', zip_name)
        
        with zipfile.ZipFile(zip_path, 'w', zipfile.ZIP_DEFLATED) as zipf:
            # 添加 exe 文件
            exe_file = os.path.join('dist', 'CloudflareSpeedOptimizer.exe')
            if os.path.exists(exe_file):
                zipf.write(exe_file, 'CloudflareSpeedOptimizer.exe')
            
            # 添加文档
            docs = ['README_发布说明.txt', 'README.md', 'README_CN.md', 
                   'README_EN.md', 'USAGE.md', 'config.example.json']
            for doc in docs:
                doc_path = os.path.join('dist', doc)
                if os.path.exists(doc_path):
                    zipf.write(doc_path, doc)
        
        print(f"  ✓ 已创建: {zip_path}")
        return True
    except Exception as e:
        print(f"  ✗ 创建压缩包失败: {e}")
        return False


def main():
    """主函数"""
    print("=" * 60)
    print("Cloudflare CDN Speed Optimizer - 打包工具")
    print("作者: TheWindWa1ker")
    print("=" * 60)
    
    # 检查 PyInstaller
    if not check_pyinstaller():
        print("\n请先安装 PyInstaller:")
        print("  pip install pyinstaller")
        return False
    
    # 清理构建目录
    clean_build_dirs()
    
    # 构建 exe
    if not build_exe():
        return False
    
    # 创建压缩包
    create_zip()
    
    print("\n" + "=" * 60)
    print("🎉 打包完成！")
    print("=" * 60)
    print("\n发布文件位置:")
    print(f"  📁 dist/CloudflareSpeedOptimizer.exe")
    print(f"  📦 dist/CloudflareSpeedOptimizer_v*.zip")
    print("\n请在 dist 目录中查看打包结果")
    print("\n⚠️  建议测试:")
    print("  1. 在干净的 Windows 系统上测试")
    print("  2. 确保以管理员身份运行")
    print("  3. 检查所有功能是否正常")
    
    return True


if __name__ == "__main__":
    try:
        success = main()
        sys.exit(0 if success else 1)
    except KeyboardInterrupt:
        print("\n\n用户中断")
        sys.exit(1)
    except Exception as e:
        print(f"\n错误: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

