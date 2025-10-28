#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
多语言支持模块
支持中文和英文界面
"""

import json
import os


class LanguageManager:
    """语言管理类"""
    
    # 语言字典
    LANGUAGES = {
        'zh_CN': {
            'app_title': 'Cloudflare CDN 速度优化',
            'start_test': '开始测试',
            'stop_test': '停止测试',
            'apply_to_hosts': '应用到 Hosts',
            'testing': '正在测试...',
            'test_complete': '测试完成',
            'test_failed': '测试失败',
            'no_result': '未找到可用IP',
            
            'status_label': '状态:',
            'status_idle': '就绪',
            'status_testing': '测试中...',
            'status_completed': '已完成',
            'status_error': '错误',
            
            'result_label': '测试结果',
            'fastest_ip': '最快IP:',
            'avg_delay': '平均延迟:',
            'loss_rate': '丢包率:',
            'success_rate': '成功率:',
            
            'hosts_status_label': 'Hosts 状态',
            'domain': '域名:',
            'current_ip': '当前IP:',
            'not_set': '未设置',
            'permission': '权限:',
            'permission_ok': '正常',
            'permission_denied': '需要管理员权限',
            
            'settings': '设置',
            'language': '语言:',
            'chinese': '中文',
            'english': 'English',
            'test_mode': '测试模式:',
            'tcp_mode': 'TCP Ping',
            'http_mode': 'HTTP Ping',
            'use_cf_ips': '使用 Cloudflare IP段',
            'ping_times': '测试次数:',
            'timeout': '超时时间(秒):',
            'max_delay': '最大延迟(ms):',
            'max_loss_rate': '最大丢包率:',
            
            'menu_file': '文件',
            'menu_exit': '退出',
            'menu_tools': '工具',
            'menu_flush_dns': '刷新 DNS 缓存',
            'menu_open_hosts': '打开 Hosts 文件',
            'menu_backup_hosts': '备份 Hosts 文件',
            'menu_help': '帮助',
            'menu_about': '关于',
            
            'confirm': '确认',
            'cancel': '取消',
            'ok': '确定',
            'yes': '是',
            'no': '否',
            
            'msg_test_start': '开始测试 {domain}...',
            'msg_test_progress': '进度: {current}/{total} ({percent}%)',
            'msg_test_complete': '测试完成！找到最快IP: {ip}',
            'msg_test_no_result': '测试完成，但未找到可用IP',
            'msg_test_error': '测试出错: {error}',
            
            'msg_hosts_updated': 'Hosts 文件已更新！\n域名: {domain}\nIP: {ip}',
            'msg_hosts_update_failed': '更新 Hosts 文件失败: {error}',
            'msg_hosts_no_permission': '没有权限修改 Hosts 文件！\n请以管理员身份运行程序。',
            
            'msg_dns_flushed': 'DNS 缓存已刷新',
            'msg_backup_success': 'Hosts 文件已备份到:\n{path}',
            'msg_backup_failed': '备份失败: {error}',
            
            'about_title': '关于',
            'about_content': '''Cloudflare CDN 速度优化工具 v1.0

基于 CloudflareSpeedTest 开发
为任何使用 Cloudflare CDN 的域名优化访问速度
默认配置: keyauth.cc（可自定义）

作者: TheWindWa1ker
GitHub: https://github.com/TheWindWa1ker

功能特性:
• 支持所有 Cloudflare CDN 域名
• 自动测试最快 IP
• 自动管理 Hosts 文件
• 支持中英文界面
• 配置保存与恢复

开源许可: GPL-3.0
''',
            
            'warning': '警告',
            'error': '错误',
            'info': '信息',
            'success': '成功',
        },
        
        'en_US': {
            'app_title': 'Cloudflare CDN Speed Optimizer',
            'start_test': 'Start Test',
            'stop_test': 'Stop Test',
            'apply_to_hosts': 'Apply to Hosts',
            'testing': 'Testing...',
            'test_complete': 'Test Complete',
            'test_failed': 'Test Failed',
            'no_result': 'No available IP found',
            
            'status_label': 'Status:',
            'status_idle': 'Ready',
            'status_testing': 'Testing...',
            'status_completed': 'Completed',
            'status_error': 'Error',
            
            'result_label': 'Test Results',
            'fastest_ip': 'Fastest IP:',
            'avg_delay': 'Avg Delay:',
            'loss_rate': 'Loss Rate:',
            'success_rate': 'Success Rate:',
            
            'hosts_status_label': 'Hosts Status',
            'domain': 'Domain:',
            'current_ip': 'Current IP:',
            'not_set': 'Not Set',
            'permission': 'Permission:',
            'permission_ok': 'OK',
            'permission_denied': 'Administrator Required',
            
            'settings': 'Settings',
            'language': 'Language:',
            'chinese': '中文',
            'english': 'English',
            'test_mode': 'Test Mode:',
            'tcp_mode': 'TCP Ping',
            'http_mode': 'HTTP Ping',
            'use_cf_ips': 'Use Cloudflare IPs',
            'ping_times': 'Ping Times:',
            'timeout': 'Timeout (seconds):',
            'max_delay': 'Max Delay (ms):',
            'max_loss_rate': 'Max Loss Rate:',
            
            'menu_file': 'File',
            'menu_exit': 'Exit',
            'menu_tools': 'Tools',
            'menu_flush_dns': 'Flush DNS Cache',
            'menu_open_hosts': 'Open Hosts File',
            'menu_backup_hosts': 'Backup Hosts File',
            'menu_help': 'Help',
            'menu_about': 'About',
            
            'confirm': 'Confirm',
            'cancel': 'Cancel',
            'ok': 'OK',
            'yes': 'Yes',
            'no': 'No',
            
            'msg_test_start': 'Starting test for {domain}...',
            'msg_test_progress': 'Progress: {current}/{total} ({percent}%)',
            'msg_test_complete': 'Test completed! Fastest IP: {ip}',
            'msg_test_no_result': 'Test completed, but no available IP found',
            'msg_test_error': 'Test error: {error}',
            
            'msg_hosts_updated': 'Hosts file updated!\nDomain: {domain}\nIP: {ip}',
            'msg_hosts_update_failed': 'Failed to update hosts file: {error}',
            'msg_hosts_no_permission': 'No permission to modify hosts file!\nPlease run as administrator.',
            
            'msg_dns_flushed': 'DNS cache flushed',
            'msg_backup_success': 'Hosts file backed up to:\n{path}',
            'msg_backup_failed': 'Backup failed: {error}',
            
            'about_title': 'About',
            'about_content': '''Cloudflare CDN Speed Optimizer v1.0

Based on CloudflareSpeedTest
Optimize access speed for any Cloudflare CDN domain
Default: keyauth.cc (customizable)

Author: TheWindWa1ker
GitHub: https://github.com/TheWindWa1ker

Features:
• Support all Cloudflare CDN domains
• Auto test fastest IP
• Auto manage Hosts file
• Bilingual interface
• Save & restore settings

License: GPL-3.0
''',
            
            'warning': 'Warning',
            'error': 'Error',
            'info': 'Information',
            'success': 'Success',
        }
    }
    
    def __init__(self, config_file: str = 'config.json'):
        """
        初始化语言管理器
        
        Args:
            config_file: 配置文件路径
        """
        self.config_file = config_file
        self.current_language = 'zh_CN'  # 默认中文
        self.load_config()
    
    def load_config(self):
        """从配置文件加载语言设置"""
        try:
            if os.path.exists(self.config_file):
                with open(self.config_file, 'r', encoding='utf-8') as f:
                    config = json.load(f)
                    self.current_language = config.get('language', 'zh_CN')
        except Exception as e:
            print(f"加载配置失败: {e}")
    
    def save_config(self):
        """保存语言设置到配置文件"""
        try:
            config = {'language': self.current_language}
            
            # 如果配置文件已存在，先读取其他配置
            if os.path.exists(self.config_file):
                with open(self.config_file, 'r', encoding='utf-8') as f:
                    existing_config = json.load(f)
                    existing_config.update(config)
                    config = existing_config
            
            with open(self.config_file, 'w', encoding='utf-8') as f:
                json.dump(config, f, ensure_ascii=False, indent=2)
        except Exception as e:
            print(f"保存配置失败: {e}")
    
    def set_language(self, language: str):
        """
        设置当前语言
        
        Args:
            language: 语言代码 ('zh_CN' 或 'en_US')
        """
        if language in self.LANGUAGES:
            self.current_language = language
            self.save_config()
    
    def get(self, key: str, **kwargs) -> str:
        """
        获取翻译文本
        
        Args:
            key: 文本键
            **kwargs: 格式化参数
            
        Returns:
            翻译后的文本
        """
        text = self.LANGUAGES.get(self.current_language, {}).get(key, key)
        if kwargs:
            try:
                text = text.format(**kwargs)
            except KeyError:
                pass
        return text
    
    def get_available_languages(self) -> dict:
        """
        获取可用语言列表
        
        Returns:
            {语言代码: 显示名称}
        """
        return {
            'zh_CN': self.LANGUAGES['zh_CN']['chinese'],
            'en_US': self.LANGUAGES['en_US']['english']
        }
    
    def get_current_language(self) -> str:
        """获取当前语言代码"""
        return self.current_language


def main():
    """测试函数"""
    lang = LanguageManager()
    
    print("当前语言:", lang.get_current_language())
    print("应用标题:", lang.get('app_title'))
    print("开始测试:", lang.get('start_test'))
    
    # 切换到英文
    print("\n切换到英文:")
    lang.set_language('en_US')
    print("当前语言:", lang.get_current_language())
    print("应用标题:", lang.get('app_title'))
    print("开始测试:", lang.get('start_test'))
    
    # 测试格式化
    print("\n测试格式化:")
    print(lang.get('msg_test_complete', ip='104.21.34.56'))


if __name__ == "__main__":
    main()

