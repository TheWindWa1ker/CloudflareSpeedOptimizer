# Cloudflare CDN Speed Optimizer

[![Python Version](https://img.shields.io/badge/python-3.7+-blue.svg)](https://www.python.org/)
[![License](https://img.shields.io/badge/license-GPL--3.0-green.svg)](LICENSE)
[![GitHub](https://img.shields.io/badge/github-TheWindWa1ker-blue.svg)](https://github.com/TheWindWa1ker)

[English](README_EN.md) | 简体中文

## 📖 项目简介

Cloudflare CDN Speed Optimizer 是一个基于 [CloudflareSpeedTest](https://github.com/XIU2/CloudflareSpeedTest) 开发的通用 CDN 速度优化工具。

**本工具可以为任何使用 Cloudflare CDN 的域名优化访问速度**，默认配置为 `keyauth.cc`，但你可以轻松修改为其他任何使用 Cloudflare CDN 的网站。

### 工作原理

通过测试 Cloudflare CDN 的所有可用 IP，自动找出延迟最低、最稳定的 IP 地址，并自动更新系统 hosts 文件，从而显著提升访问速度。

### 适用场景

- ✅ 优化任何使用 Cloudflare CDN 的网站访问速度
- ✅ 解决 Cloudflare CDN 在中国大陆访问慢的问题
- ✅ 自动化测速和 Hosts 管理
- ✅ 支持批量优化多个域名（通过修改配置）

## ✨ 功能特性

- 🚀 **智能测速** - 自动测试 Cloudflare CDN 最快 IP
- 🌐 **通用工具** - 支持任何使用 Cloudflare CDN 的域名
- ⚙️ **灵活配置** - 可自定义目标域名、端口、测试参数
- 📝 **Hosts 管理** - 自动备份、更新和管理系统 hosts 文件
- 🌍 **多语言支持** - 完整的中英文界面切换
- 💾 **配置保存** - 自动保存用户设置和窗口布局
- 🎨 **友好界面** - 基于 Tkinter 的现代化图形界面
- 🔒 **安全可靠** - 开源透明，每次修改前自动备份
- ⚡ **高效并发** - 支持多线程并发测试，快速得出结果
- 📊 **详细报告** - 显示延迟、丢包率、成功率等详细信息

## 🖥️ 系统要求

- **操作系统**: Windows 7+ / Linux / macOS
- **Python**: 3.7 或更高版本
- **权限**: 管理员/root 权限（用于修改 hosts 文件）

## 💿 下载

### 方式一：独立 EXE 版本（无需 Python 环境）

适合没有 Python 环境的用户：

1. 下载 Release 中的 `KeyAuthSpeedOptimizer_vX.X.X_Windows.zip`
2. 解压后右键以管理员身份运行 `KeyAuthSpeedOptimizer.exe`
3. 开始使用

### 方式二：Python 源码版本

需要 Python 3.7+ 环境，适合开发者：

## 📦 安装说明

### 方式一：使用启动脚本（推荐）

#### Windows 系统

1. 下载或克隆本项目
2. 右键点击 `run.bat`，选择 **"以管理员身份运行"**
3. 脚本会自动检查并安装依赖
4. 程序启动后显示图形界面

#### Linux / macOS 系统

```bash
# 1. 进入项目目录
cd keyauth_speed_optimizer

# 2. 添加执行权限
chmod +x run.sh

# 3. 以 root 权限运行
sudo ./run.sh
```

### 方式二：手动安装

```bash
# 1. 克隆项目
git clone https://github.com/TheWindWa1ker/keyauth-speed-optimizer.git
cd keyauth-speed-optimizer/keyauth_speed_optimizer

# 2. 安装依赖
pip install -r requirements.txt

# 3. 运行程序（Windows）
python main.py

# 3. 运行程序（Linux/macOS）
sudo python3 main.py
```

## 🎯 使用指南

### 快速开始

1. **启动程序**
   - Windows: 右键 `run.bat` → "以管理员身份运行"
   - Linux/macOS: `sudo ./run.sh`

2. **配置域名（可选）**
   - 程序默认优化 `keyauth.cc`
   - 如需优化其他域名，编辑 `config.json` 修改 `domain` 字段
   - 确保目标域名使用 Cloudflare CDN

3. **开始测速**
   - 点击 "开始测试" 按钮
   - 等待测试完成（通常 1-2 分钟）
   - 查看测试结果

4. **应用结果**
   - 点击 "应用到 Hosts" 按钮
   - 确认修改
   - 完成！

### 测试模式

#### TCP Ping 模式（默认）
- ✅ 速度快，资源消耗少
- ✅ 适合快速筛选可用 IP
- 推荐日常使用

#### HTTP Ping 模式
- ✅ 更准确模拟实际访问
- ✅ 可以获取服务器地区信息
- ✅ 适合精确测试

### 主要功能

#### 1. IP 速度测试

程序会从 Cloudflare IP 段中随机选择多个 IP 进行测试：

- 测试连接延迟（毫秒）
- 计算丢包率
- 评估连接稳定性
- 综合排序找出最优 IP

#### 2. Hosts 文件管理

- **自动备份**: 每次修改前自动备份当前 hosts 文件
- **智能更新**: 检查是否已存在配置，自动添加或更新
- **备份管理**: 所有备份保存在 `hosts_backup` 目录
- **DNS 刷新**: 修改后自动刷新系统 DNS 缓存

#### 3. 工具菜单

- **刷新 DNS 缓存**: 清除系统 DNS 缓存，使配置立即生效
- **打开 Hosts 文件**: 使用系统默认编辑器打开 hosts 文件
- **备份 Hosts 文件**: 手动创建 hosts 文件备份

## 🌐 支持的域名

本工具支持所有使用 **Cloudflare CDN** 的域名，包括但不限于：

### 常见使用 Cloudflare CDN 的网站
- keyauth.cc（默认配置）
- discord.com
- cloudflare.com
- jsdelivr.net
- 等等...

### 如何判断网站是否使用 Cloudflare CDN？

**方法 1：检查响应头**
```bash
curl -I https://example.com
# 查看响应头中是否有 "server: cloudflare"
```

**方法 2：使用在线工具**
- https://www.cdnplanet.com/tools/cdnfinder/
- https://www.whatsmydns.net/

**方法 3：查看 IP 归属**
访问网站后，查看 IP 是否属于 Cloudflare IP 段

## ⚙️ 自定义配置

### 修改目标域名

编辑 `config.json` 文件（首次运行后生成）：

```json
{
  "language": "zh_CN",              // 界面语言
  "domain": "your-domain.com",      // ⭐ 修改为你要优化的域名
  "port": 443,                      // 测试端口（HTTPS 为 443）
  "timeout": 2,                     // 超时时间（秒）
  "ping_times": 4,                  // 每个IP测试次数
  "max_delay": 200,                 // 最大延迟（毫秒）
  "max_loss_rate": 0.25,            // 最大丢包率
  "use_http": false,                // 是否使用HTTP模式
  "use_cloudflare_ips": true,       // 是否使用Cloudflare IP段
  "max_workers": 50,                // 并发测试数量
  "window_width": 800,              // 窗口宽度
  "window_height": 600              // 窗口高度
}
```

### 配置示例

**优化 Discord**
```json
{
  "domain": "discord.com",
  "port": 443,
  "use_http": false
}
```

**优化 HTTP 网站**
```json
{
  "domain": "example.com",
  "port": 80,
  "use_http": true
}
```

## 📋 Hosts 文件位置

- **Windows**: `C:\Windows\System32\drivers\etc\hosts`
- **Linux**: `/etc/hosts`
- **macOS**: `/etc/hosts`

## ❓ 常见问题

### Q1: 提示"没有权限修改 hosts 文件"

**Windows 系统**:
- 右键程序，选择 "以管理员身份运行"
- 或者右键 `run.bat`，选择 "以管理员身份运行"

**Linux/macOS 系统**:
```bash
sudo ./run.sh
# 或
sudo python3 main.py
```

### Q2: 测试速度很慢或找不到可用 IP

**可能的原因**:
1. 网络连接不稳定
2. 代理软件影响测试结果
3. 防火墙拦截连接

**解决方法**:
1. 检查网络连接是否正常
2. 暂时关闭代理软件后再测试
3. 尝试切换 TCP/HTTP 测试模式
4. 检查防火墙设置

### Q3: 修改 hosts 后访问还是很慢

**解决步骤**:
1. 点击 "工具" → "刷新 DNS 缓存"
2. 重启浏览器
3. 清除浏览器缓存
4. 如果还是慢，IP 路由可能发生变化，重新测试

### Q4: 语言切换不生效

语言切换需要重启程序才能完全生效。

### Q5: 缺少依赖模块

```bash
# 安装所有依赖
pip install -r requirements.txt

# 或单独安装
pip install requests urllib3
```

### Q6: macOS 上 tkinter 导入失败

```bash
# 使用 Homebrew 安装 Python 和 tkinter
brew install python-tk@3.9
```

## 📦 打包为 EXE

如果你想将项目打包成独立的 exe 文件分享给没有 Python 环境的用户：

### 快速打包

**Windows 用户**：
```bash
# 方法一：双击运行批处理文件
双击: build_exe.bat

# 方法二：使用 Python 脚本
python build_exe.py
```

**Linux/macOS 用户**：
```bash
python3 build_exe.py
```

### 打包结果

打包完成后，在 `dist` 目录中会生成：
- `KeyAuthSpeedOptimizer.exe` - 独立可执行文件
- `KeyAuthSpeedOptimizer_v1.0.0_Windows.zip` - 发布压缩包

### 详细打包说明

查看 [打包说明.md](打包说明.md) 了解：
- 详细的打包步骤
- PyInstaller 参数说明
- 如何添加程序图标
- 如何优化打包大小
- 常见问题解决方案
- 版本信息配置
- 发布建议

### 打包要求

- Python 3.7+
- PyInstaller 5.0+（脚本会自动安装）
- Windows 系统（打包 Windows 版）

### 常见问题

**Q: 打包后的文件很大？**  
A: 正常情况 20-50MB，可以使用虚拟环境或 UPX 压缩优化

**Q: 杀毒软件报警？**  
A: 这是误报，可以添加到白名单

**Q: 如何添加图标？**  
A: 准备 icon.ico 文件，在打包脚本中取消注释 `--icon=icon.ico`

更多问题请查看 [打包说明.md](打包说明.md)

## 🔧 高级用法

### 命令行模式

可以直接调用各个模块进行测试：

```bash
# 测试 IP 速度
python speed_test.py

# 管理 hosts 文件
python hosts_manager.py

# 测试多语言功能
python language.py

# 测试配置管理
python config.py
```

### 自定义 IP 段

编辑 `speed_test.py` 中的 `get_cloudflare_ips()` 方法，添加自定义 IP 段：

```python
ip_ranges = [
    "104.16.0.0/24",
    "你的自定义IP段",
    # ...
]
```

### 批量测试

可以修改 `config.json` 中的参数进行批量测试：

```json
{
  "ping_times": 10,      // 增加测试次数以提高准确性
  "max_workers": 100,    // 增加并发数以加快测试速度
  "max_delay": 150       // 降低延迟要求以找到更多可用IP
}
```

## 🔍 工作原理

1. **IP 选择**: 从 Cloudflare 公开的 IP 段中随机选择多个 IP
2. **并发测试**: 使用线程池并发测试所有 IP 的延迟和稳定性
3. **智能排序**: 综合考虑延迟、丢包率、成功率等因素进行排序
4. **Hosts 管理**: 自动备份原文件，更新 IP 映射，刷新 DNS 缓存
5. **结果展示**: 在界面上显示详细的测试结果和统计信息

## 🛡️ 安全说明

- ✅ 完全开源，代码透明可审查
- ✅ 仅修改 hosts 文件，不改动其他系统配置
- ✅ 每次修改前自动备份，可随时恢复
- ✅ 不会收集或上传任何用户数据
- ✅ 所有测试都在本地进行

## 📸 界面截图

（待添加截图）

## 🤝 贡献指南

欢迎提交 Issue 和 Pull Request！

1. Fork 本项目
2. 创建特性分支 (`git checkout -b feature/AmazingFeature`)
3. 提交更改 (`git commit -m 'Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 开启 Pull Request

## 📝 更新日志

### v1.0.0 (2024)
- ✨ 初始版本发布
- ✨ 支持 TCP/HTTP 双模式测试
- ✨ 完整的 Hosts 文件管理功能
- ✨ 中英文界面支持
- ✨ 配置文件保存和恢复
- ✨ 自动备份和 DNS 刷新

## 📄 许可证

本项目采用 GPL-3.0 许可证 - 详见 [LICENSE](LICENSE) 文件

## 👤 作者

**TheWindWa1ker**

- GitHub: [@TheWindWa1ker](https://github.com/TheWindWa1ker)

## 🙏 致谢

- 感谢 [XIU2](https://github.com/XIU2) 开发的 [CloudflareSpeedTest](https://github.com/XIU2/CloudflareSpeedTest) 项目
- 感谢所有为开源社区做出贡献的开发者

## 📮 联系方式

如有问题或建议，欢迎：
- 提交 [Issue](https://github.com/TheWindWa1ker/keyauth-speed-optimizer/issues)
- 发起 [Discussion](https://github.com/TheWindWa1ker/keyauth-speed-optimizer/discussions)

---

⭐ 如果这个项目对你有帮助，请给个 Star 支持一下！

