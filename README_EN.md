# Cloudflare CDN Speed Optimizer

[![Python Version](https://img.shields.io/badge/python-3.7+-blue.svg)](https://www.python.org/)
[![License](https://img.shields.io/badge/license-GPL--3.0-green.svg)](LICENSE)
[![GitHub](https://img.shields.io/badge/github-TheWindWa1ker-blue.svg)](https://github.com/TheWindWa1ker)

English | [简体中文](README_CN.md)

## 📖 Project Description

Cloudflare CDN Speed Optimizer is a universal CDN speed optimization tool based on [CloudflareSpeedTest](https://github.com/XIU2/CloudflareSpeedTest).

**This tool can optimize access speed for any domain using Cloudflare CDN**, with `keyauth.cc` as the default configuration, but you can easily modify it for any other website using Cloudflare CDN.

### How It Works

By testing all available Cloudflare CDN IPs, it automatically finds the IP address with the lowest latency and best stability, then updates the system hosts file to significantly improve access speed.

### Use Cases

- ✅ Optimize access speed for any website using Cloudflare CDN
- ✅ Solve slow Cloudflare CDN access issues in mainland China
- ✅ Automated speed testing and Hosts management
- ✅ Support batch optimization for multiple domains (via configuration)

## ✨ Features

- 🚀 **Smart Speed Test** - Automatically test Cloudflare CDN fastest IP
- 🌐 **Universal Tool** - Support any domain using Cloudflare CDN
- ⚙️ **Flexible Config** - Customize target domain, port, test parameters
- 📝 **Hosts Management** - Auto backup, update and manage system hosts file
- 🌍 **Multi-language** - Full Chinese and English interface support
- 💾 **Config Save** - Auto save user settings and window layout
- 🎨 **Friendly UI** - Modern graphical interface based on Tkinter
- 🔒 **Safe & Secure** - Open source, transparent, auto backup before changes
- ⚡ **High Performance** - Multi-threaded concurrent testing for fast results
- 📊 **Detailed Report** - Show latency, packet loss, success rate and more

## 🖥️ System Requirements

- **OS**: Windows 7+ / Linux / macOS
- **Python**: 3.7 or higher
- **Permission**: Administrator/root (for modifying hosts file)

## 💿 Download

### Option 1: Standalone EXE Version (No Python Required)

For users without Python environment:

1. Download `KeyAuthSpeedOptimizer_vX.X.X_Windows.zip` from Releases
2. Extract and right-click `KeyAuthSpeedOptimizer.exe`, select "Run as administrator"
3. Start using

### Option 2: Python Source Version

Requires Python 3.7+ environment, suitable for developers:

## 📦 Installation

### Method 1: Using Launch Script (Recommended)

#### Windows

1. Download or clone this project
2. Right-click `run.bat`, select **"Run as administrator"**
3. Script will automatically check and install dependencies
4. GUI will appear after startup

#### Linux / macOS

```bash
# 1. Navigate to project directory
cd keyauth_speed_optimizer

# 2. Add execute permission
chmod +x run.sh

# 3. Run with root permission
sudo ./run.sh
```

### Method 2: Manual Installation

```bash
# 1. Clone project
git clone https://github.com/TheWindWa1ker/keyauth-speed-optimizer.git
cd keyauth-speed-optimizer/keyauth_speed_optimizer

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run program (Windows)
python main.py

# 3. Run program (Linux/macOS)
sudo python3 main.py
```

## 🎯 Usage Guide

### Quick Start

1. **Launch Program**
   - Windows: Right-click `run.bat` → "Run as administrator"
   - Linux/macOS: `sudo ./run.sh`

2. **Configure Domain (Optional)**
   - Program defaults to optimize `keyauth.cc`
   - To optimize other domains, edit `config.json` and modify `domain` field
   - Ensure target domain uses Cloudflare CDN

3. **Start Speed Test**
   - Click "Start Test" button
   - Wait for completion (usually 1-2 minutes)
   - View test results

4. **Apply Results**
   - Click "Apply to Hosts" button
   - Confirm changes
   - Done!

### Test Modes

#### TCP Ping Mode (Default)
- ✅ Fast and low resource consumption
- ✅ Suitable for quick IP screening
- Recommended for daily use

#### HTTP Ping Mode
- ✅ More accurate real-world simulation
- ✅ Can obtain server location info
- ✅ Suitable for precise testing

### Main Features

#### 1. IP Speed Test

Program randomly selects multiple IPs from Cloudflare IP ranges for testing:

- Test connection latency (milliseconds)
- Calculate packet loss rate
- Evaluate connection stability
- Comprehensive ranking to find optimal IP

#### 2. Hosts File Management

- **Auto Backup**: Automatically backup current hosts file before changes
- **Smart Update**: Check if config exists, auto add or update
- **Backup Management**: All backups saved in `hosts_backup` directory
- **DNS Refresh**: Auto flush system DNS cache after modification

#### 3. Tools Menu

- **Flush DNS Cache**: Clear system DNS cache for immediate effect
- **Open Hosts File**: Open hosts file with system default editor
- **Backup Hosts File**: Manually create hosts file backup

## 🌐 Supported Domains

This tool supports all domains using **Cloudflare CDN**, including but not limited to:

### Common Websites Using Cloudflare CDN
- keyauth.cc (default configuration)
- discord.com
- cloudflare.com
- jsdelivr.net
- And many more...

### How to Check if a Website Uses Cloudflare CDN?

**Method 1: Check Response Headers**
```bash
curl -I https://example.com
# Look for "server: cloudflare" in response headers
```

**Method 2: Use Online Tools**
- https://www.cdnplanet.com/tools/cdnfinder/
- https://www.whatsmydns.net/

**Method 3: Check IP Ownership**
Visit the website and check if IP belongs to Cloudflare IP ranges

## ⚙️ Custom Configuration

### Modify Target Domain

Edit `config.json` file (generated after first run):

```json
{
  "language": "zh_CN",              // Interface language
  "domain": "your-domain.com",      // ⭐ Modify to your target domain
  "port": 443,                      // Test port (443 for HTTPS)
  "timeout": 2,                     // Timeout (seconds)
  "ping_times": 4,                  // Tests per IP
  "max_delay": 200,                 // Max latency (ms)
  "max_loss_rate": 0.25,            // Max packet loss rate
  "use_http": false,                // Use HTTP mode
  "use_cloudflare_ips": true,       // Use Cloudflare IP ranges
  "max_workers": 50,                // Concurrent test count
  "window_width": 800,              // Window width
  "window_height": 600              // Window height
}
```

### Configuration Examples

**Optimize Discord**
```json
{
  "domain": "discord.com",
  "port": 443,
  "use_http": false
}
```

**Optimize HTTP Website**
```json
{
  "domain": "example.com",
  "port": 80,
  "use_http": true
}
```

## 📋 Hosts File Location

- **Windows**: `C:\Windows\System32\drivers\etc\hosts`
- **Linux**: `/etc/hosts`
- **macOS**: `/etc/hosts`

## ❓ FAQ

### Q1: "No permission to modify hosts file"

**Windows**:
- Right-click program, select "Run as administrator"
- Or right-click `run.bat`, select "Run as administrator"

**Linux/macOS**:
```bash
sudo ./run.sh
# or
sudo python3 main.py
```

### Q2: Test is slow or no available IP found

**Possible causes**:
1. Unstable network connection
2. Proxy software affecting results
3. Firewall blocking connections

**Solutions**:
1. Check if network connection is stable
2. Temporarily disable proxy software
3. Try switching TCP/HTTP test mode
4. Check firewall settings

### Q3: Still slow after modifying hosts

**Steps to resolve**:
1. Click "Tools" → "Flush DNS Cache"
2. Restart browser
3. Clear browser cache
4. If still slow, IP routing may have changed, retest

### Q4: Language switch not effective

Language switch requires program restart to take full effect.

### Q5: Missing dependency modules

```bash
# Install all dependencies
pip install -r requirements.txt

# Or install individually
pip install requests urllib3
```

### Q6: tkinter import failure on macOS

```bash
# Install Python and tkinter using Homebrew
brew install python-tk@3.9
```

## 📦 Building EXE

To build standalone exe file for users without Python:

### Quick Build

**Windows Users**:
```bash
# Method 1: Double-click batch file
Double-click: build_exe.bat

# Method 2: Use Python script
python build_exe.py
```

**Linux/macOS Users**:
```bash
python3 build_exe.py
```

### Build Output

After building, find in `dist` directory:
- `KeyAuthSpeedOptimizer.exe` - Standalone executable
- `KeyAuthSpeedOptimizer_v1.0.0_Windows.zip` - Release package

### Detailed Build Guide

See [打包说明.md](打包说明.md) (Chinese) for:
- Detailed build steps
- PyInstaller parameters
- How to add icon
- Size optimization
- Troubleshooting
- Version info config
- Release suggestions

### Build Requirements

- Python 3.7+
- PyInstaller 5.0+ (auto-installed by script)
- Windows system (for Windows build)

### FAQ

**Q: Build file is too large?**  
A: Normal size is 20-50MB, can optimize with virtual env or UPX

**Q: Antivirus alert?**  
A: False positive, add to whitelist

**Q: How to add icon?**  
A: Prepare icon.ico file, uncomment `--icon=icon.ico` in build script

More questions? See [打包说明.md](打包说明.md)

## 🔧 Advanced Usage

### Command Line Mode

Directly invoke modules for testing:

```bash
# Test IP speed
python speed_test.py

# Manage hosts file
python hosts_manager.py

# Test multi-language
python language.py

# Test config management
python config.py
```

### Custom IP Ranges

Edit `get_cloudflare_ips()` method in `speed_test.py`, add custom IP ranges:

```python
ip_ranges = [
    "104.16.0.0/24",
    "your_custom_ip_range",
    # ...
]
```

### Batch Testing

Modify parameters in `config.json` for batch testing:

```json
{
  "ping_times": 10,      // Increase tests for better accuracy
  "max_workers": 100,    // Increase concurrency for faster testing
  "max_delay": 150       // Lower latency requirement for more IPs
}
```

## 🔍 How It Works

1. **IP Selection**: Randomly select multiple IPs from Cloudflare's public IP ranges
2. **Concurrent Testing**: Use thread pool to concurrently test latency and stability
3. **Smart Ranking**: Comprehensive ranking considering latency, packet loss, success rate
4. **Hosts Management**: Auto backup original file, update IP mapping, flush DNS cache
5. **Result Display**: Show detailed test results and statistics in UI

## 🛡️ Security

- ✅ Fully open source, transparent code
- ✅ Only modifies hosts file, no other system changes
- ✅ Auto backup before changes, can restore anytime
- ✅ No data collection or upload
- ✅ All tests performed locally

## 📸 Screenshots

(Screenshots to be added)

## 🤝 Contributing

Issues and Pull Requests are welcome!

1. Fork this project
2. Create feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to branch (`git push origin feature/AmazingFeature`)
5. Open Pull Request

## 📝 Changelog

### v1.0.0 (2024)
- ✨ Initial release
- ✨ Support TCP/HTTP dual mode testing
- ✨ Complete hosts file management
- ✨ Chinese and English interface
- ✨ Config save and restore
- ✨ Auto backup and DNS flush

## 📄 License

This project is licensed under GPL-3.0 - see [LICENSE](LICENSE) file for details

## 👤 Author

**TheWindWa1ker**

- GitHub: [@TheWindWa1ker](https://github.com/TheWindWa1ker)

## 🙏 Acknowledgments

- Thanks to [XIU2](https://github.com/XIU2) for the [CloudflareSpeedTest](https://github.com/XIU2/CloudflareSpeedTest) project
- Thanks to all developers contributing to open source

## 📮 Contact

For questions or suggestions:
- Submit an [Issue](https://github.com/TheWindWa1ker/keyauth-speed-optimizer/issues)
- Start a [Discussion](https://github.com/TheWindWa1ker/keyauth-speed-optimizer/discussions)

---

⭐ If this project helps you, please give it a Star!

