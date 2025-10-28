# 项目文件结构 / Project Structure

```
keyauth_speed_optimizer/
│
├── README.md                    # 项目主说明文档 (简要版)
├── README_CN.md                 # 详细中文说明文档
├── README_EN.md                 # 详细英文说明文档
├── USAGE.md                     # 详细使用说明
├── PROJECT_STRUCTURE.md         # 本文件 - 项目结构说明
├── 快速开始.txt                  # 快速入门指南
│
├── requirements.txt             # Python 依赖列表
├── config.example.json          # 配置文件示例
├── .gitignore                   # Git 忽略文件
│
├── run.bat                      # Windows 启动脚本
├── run.sh                       # Linux/macOS 启动脚本
│
├── __init__.py                  # 包初始化文件（包含版本和作者信息）
├── main.py                      # 主程序入口
├── gui.py                       # 图形界面模块
├── speed_test.py                # IP 速度测试模块
├── hosts_manager.py             # Hosts 文件管理模块
├── language.py                  # 多语言支持模块
└── config.py                    # 配置管理模块

```

## 核心模块说明 / Core Modules

### 1. main.py
**主程序入口**
- 检查系统权限
- 检查 Python 依赖
- 启动图形界面
- 处理程序异常

### 2. gui.py
**图形界面模块**
- 基于 Tkinter 实现
- 多语言界面支持
- 测试进度显示
- Hosts 状态管理
- 设置面板

### 3. speed_test.py
**IP 速度测试模块**
- TCP Ping 测试
- HTTP Ping 测试
- 并发多线程测试
- IP 段管理
- 结果排序和过滤

### 4. hosts_manager.py
**Hosts 文件管理模块**
- 读取/写入 hosts 文件
- 自动备份功能
- 域名查找和更新
- DNS 缓存刷新
- 权限检查

### 5. language.py
**多语言支持模块**
- 中文/英文语言包
- 语言切换功能
- 配置保存
- 文本格式化

### 6. config.py
**配置管理模块**
- 读取/保存配置
- 默认配置管理
- 配置验证
- 配置重置

## 运行流程 / Workflow

```
1. 启动程序 (main.py)
   ├─ 检查 Python 版本和依赖
   ├─ 检查管理员权限
   └─ 启动 GUI

2. GUI 初始化 (gui.py)
   ├─ 加载配置 (config.py)
   ├─ 加载语言包 (language.py)
   ├─ 初始化 Hosts 管理器 (hosts_manager.py)
   └─ 显示主窗口

3. 用户点击"开始测试"
   ├─ 创建测试器 (speed_test.py)
   ├─ 后台线程执行测试
   ├─ 实时更新进度
   └─ 显示测试结果

4. 用户点击"应用到 Hosts"
   ├─ 检查权限
   ├─ 备份当前 hosts 文件
   ├─ 更新 hosts 条目
   ├─ 刷新 DNS 缓存
   └─ 显示操作结果
```

## 配置文件 / Configuration

### config.json
程序运行时自动创建，保存用户配置：

```json
{
  "language": "zh_CN",           // 界面语言
  "domain": "keyauth.cc",        // 目标域名
  "port": 443,                   // 测试端口
  "timeout": 2,                  // 超时时间
  "ping_times": 4,               // 测试次数
  "max_delay": 200,              // 最大延迟
  "max_loss_rate": 0.25,         // 最大丢包率
  "use_http": false,             // 使用 HTTP 模式
  "use_cloudflare_ips": true,    // 使用 Cloudflare IP 段
  "max_workers": 50,             // 并发数
  "window_width": 800,           // 窗口宽度
  "window_height": 600           // 窗口高度
}
```

## 数据流 / Data Flow

```
[用户输入] → [GUI] → [配置管理]
                ↓
          [速度测试]
                ↓
        [测试结果排序]
                ↓
          [GUI 显示]
                ↓
        [用户确认应用]
                ↓
       [Hosts 管理器]
                ↓
     [备份 → 更新 → 刷新]
```

## 依赖关系 / Dependencies

```
main.py
  └─ gui.py
      ├─ speed_test.py
      │   └─ requests (第三方库)
      ├─ hosts_manager.py
      ├─ language.py
      └─ config.py
```

## 权限要求 / Permissions

| 操作 | Windows | Linux/macOS | 原因 |
|------|---------|-------------|------|
| 读取 hosts | 普通用户 | 普通用户 | 只读操作 |
| 修改 hosts | 管理员 | root | 系统文件 |
| 刷新 DNS | 管理员 | root | 系统命令 |
| 网络测试 | 普通用户 | 普通用户 | 网络访问 |

## 备份机制 / Backup Mechanism

### Hosts 备份
- **位置**: `C:\Windows\System32\drivers\etc\hosts_backup\` (Windows)
- **位置**: `/etc/hosts_backup/` (Linux/macOS)
- **命名**: `hosts_backup_YYYYMMDD_HHMMSS.txt`
- **时机**: 每次修改 hosts 文件前自动备份

## 错误处理 / Error Handling

1. **权限错误**: 提示用户以管理员权限运行
2. **网络错误**: 显示具体错误信息，建议解决方法
3. **配置错误**: 使用默认配置继续运行
4. **文件错误**: 显示错误并提供恢复选项

## 开发规范 / Development Standards

### 代码风格
- 遵循 PEP 8 Python 代码规范
- 使用类型注解 (Type Hints)
- 详细的函数文档字符串
- 中文注释 + 英文文档

### 模块设计
- 单一职责原则
- 低耦合高内聚
- 接口清晰明确
- 易于测试和维护

## 扩展建议 / Extension Ideas

### 功能扩展
- [ ] 支持更多 CDN 服务商
- [ ] 添加定时自动测试功能
- [ ] 支持批量域名优化
- [ ] 添加测试历史记录
- [ ] 支持自定义 IP 段
- [ ] 添加系统托盘图标
- [ ] 支持命令行参数

### 性能优化
- [ ] 优化测试算法
- [ ] 减少内存占用
- [ ] 改进并发机制
- [ ] 添加测试缓存

### 用户体验
- [ ] 添加深色模式
- [ ] 优化界面布局
- [ ] 添加测试可视化
- [ ] 改进错误提示

## 作者信息 / Author

**TheWindWa1ker**
- GitHub: https://github.com/TheWindWa1ker

## 基于项目 / Based On

**CloudflareSpeedTest**
- Author: XIU2
- GitHub: https://github.com/XIU2/CloudflareSpeedTest

## 许可证 / License

GPL-3.0 License

---

更新日期 / Last Updated: 2024

