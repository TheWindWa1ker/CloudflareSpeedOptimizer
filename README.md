# Cloudflare CDN Speed Optimizer

[![Python Version](https://img.shields.io/badge/python-3.7+-blue.svg)](https://www.python.org/)
[![License](https://img.shields.io/badge/license-GPL--3.0-green.svg)](LICENSE)
[![GitHub](https://img.shields.io/badge/github-TheWindWa1ker-blue.svg)](https://github.com/TheWindWa1ker)

[简体中文](README_CN.md) | [English](README_EN.md)

基于 CloudflareSpeedTest 开发的 Cloudflare CDN 速度优化工具

## 项目简介

这是一个通用的 Cloudflare CDN 优化工具，可以为**任何使用 Cloudflare CDN 的域名**找到最快的 IP 并自动更新 Hosts 文件。

- ✅ 支持所有使用 Cloudflare CDN 的网站
- ✅ 默认优化 keyauth.cc（可自定义）
- ✅ 自动测试并找到最快 IP
- ✅ 一键应用到 Hosts 文件

## 作者信息

- **作者**: TheWindWa1ker
- **GitHub**: [https://github.com/TheWindWa1ker](https://github.com/TheWindWa1ker)
- **基于项目**: [CloudflareSpeedTest](https://github.com/XIU2/CloudflareSpeedTest)

## 功能特性

- 🚀 自动测试 Cloudflare CDN 最快 IP
- 🌐 支持任何使用 Cloudflare CDN 的域名
- ⚙️ 可自定义目标域名（默认 keyauth.cc）
- 📝 自动管理 hosts 文件
- 🌍 支持中英文语言切换
- 💾 保存用户配置
- 🎨 友好的图形界面

## 安装说明

### 前置要求

- Python 3.7+
- Windows/Linux/macOS

### 安装步骤

1. 克隆或下载此项目
2. 安装依赖：

```bash
pip install -r requirements.txt
```

### 运行程序

```bash
python main.py
```

**注意**：修改 hosts 文件需要管理员权限！

## 使用说明

1. 启动程序（默认测试 keyauth.cc）
2. 可在配置文件中修改 `domain` 为其他 Cloudflare CDN 域名
3. 点击"开始测试"自动测速并找到最快 IP
4. 点击"应用到 Hosts"按钮自动更新 hosts 文件
5. 可在设置中切换语言（中文/English）

## 支持的域名

本工具支持所有使用 **Cloudflare CDN** 的域名，包括但不限于：
- keyauth.cc（默认）
- discord.com
- cloudflare.com
- 任何使用 Cloudflare CDN 的网站

**如何判断网站是否使用 Cloudflare CDN？**
- 访问网站查看响应头中是否有 `server: cloudflare`
- 或使用在线工具检测：https://www.cdnplanet.com/tools/cdnfinder/

## 自定义域名

编辑 `config.json` 文件（首次运行后生成）：
```json
{
  "domain": "your-domain.com",  // 修改为你要优化的域名
  "port": 443,
  "timeout": 2,
  ...
}
```

或者在程序设置中修改配置。

## 打包为 EXE

如果需要打包成独立的 exe 文件（无需 Python 环境）：

### 快速打包

```bash
# Windows 用户：双击运行
build_exe.bat

# 或使用 Python
python build_exe.py
```

### 详细说明

查看 [打包说明.md](打包说明.md) 了解详细的打包步骤、参数说明和常见问题。

打包后的文件将在 `dist` 目录中：
- `KeyAuthSpeedOptimizer.exe` - 主程序
- `KeyAuthSpeedOptimizer_v1.0.0_Windows.zip` - 发布压缩包

## Hosts 文件位置

- Windows: `C:\Windows\System32\drivers\etc\hosts`
- Linux/macOS: `/etc/hosts`

## 许可证

GPL-3.0 License

## 作者

**TheWindWa1ker**
- GitHub: [https://github.com/TheWindWa1ker](https://github.com/TheWindWa1ker)

## 致谢

本项目基于 [CloudflareSpeedTest](https://github.com/XIU2/CloudflareSpeedTest) 项目开发

特别感谢 [XIU2](https://github.com/XIU2) 提供的优秀开源项目！

