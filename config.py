#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
配置管理模块
保存和加载用户配置
"""

import json
import os


class ConfigManager:
    """配置管理类"""
    
    DEFAULT_CONFIG = {
        'language': 'zh_CN',
        'domain': 'keyauth.cc',
        'port': 443,
        'timeout': 2,
        'ping_times': 4,
        'max_delay': 200,
        'max_loss_rate': 0.25,
        'use_http': False,
        'use_cloudflare_ips': True,
        'max_workers': 50,
        'window_width': 800,
        'window_height': 600,
    }
    
    def __init__(self, config_file: str = 'config.json'):
        """
        初始化配置管理器
        
        Args:
            config_file: 配置文件路径
        """
        self.config_file = config_file
        self.config = self.DEFAULT_CONFIG.copy()
        self.load()
    
    def load(self):
        """从文件加载配置"""
        try:
            if os.path.exists(self.config_file):
                with open(self.config_file, 'r', encoding='utf-8') as f:
                    loaded_config = json.load(f)
                    # 只更新存在的配置项，保留默认值
                    self.config.update(loaded_config)
                print(f"已加载配置文件: {self.config_file}")
        except Exception as e:
            print(f"加载配置文件失败: {e}，使用默认配置")
    
    def save(self):
        """保存配置到文件"""
        try:
            with open(self.config_file, 'w', encoding='utf-8') as f:
                json.dump(self.config, f, ensure_ascii=False, indent=2)
            print(f"已保存配置到: {self.config_file}")
        except Exception as e:
            print(f"保存配置文件失败: {e}")
    
    def get(self, key: str, default=None):
        """
        获取配置项
        
        Args:
            key: 配置键
            default: 默认值
            
        Returns:
            配置值
        """
        return self.config.get(key, default)
    
    def set(self, key: str, value):
        """
        设置配置项
        
        Args:
            key: 配置键
            value: 配置值
        """
        self.config[key] = value
    
    def update(self, config_dict: dict):
        """
        批量更新配置
        
        Args:
            config_dict: 配置字典
        """
        self.config.update(config_dict)
    
    def reset(self):
        """重置为默认配置"""
        self.config = self.DEFAULT_CONFIG.copy()
    
    def get_all(self) -> dict:
        """获取所有配置"""
        return self.config.copy()


def main():
    """测试函数"""
    config = ConfigManager()
    
    print("当前配置:")
    for key, value in config.get_all().items():
        print(f"  {key}: {value}")
    
    # 修改配置
    config.set('domain', 'test.example.com')
    config.set('ping_times', 10)
    config.save()
    
    # 重新加载
    config2 = ConfigManager()
    print(f"\n重新加载后的域名: {config2.get('domain')}")
    print(f"重新加载后的测试次数: {config2.get('ping_times')}")


if __name__ == "__main__":
    main()

