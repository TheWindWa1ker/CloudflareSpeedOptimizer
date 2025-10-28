#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Hosts文件管理模块
支持读取、检查、添加和更新hosts文件
"""

import os
import platform
import re
import shutil
from typing import Optional, List, Tuple
from datetime import datetime


class HostsManager:
    """Hosts文件管理类"""
    
    def __init__(self):
        """初始化Hosts管理器"""
        self.hosts_path = self._get_hosts_path()
        self.backup_path = None
        
    def _get_hosts_path(self) -> str:
        """
        获取hosts文件路径
        
        Returns:
            hosts文件的完整路径
        """
        system = platform.system()
        if system == "Windows":
            return r"C:\Windows\System32\drivers\etc\hosts"
        else:  # Linux, macOS, etc.
            return "/etc/hosts"
    
    def check_permission(self) -> bool:
        """
        检查是否有权限修改hosts文件
        
        Returns:
            是否有写入权限
        """
        try:
            # 尝试以追加模式打开文件
            with open(self.hosts_path, 'a'):
                pass
            return True
        except PermissionError:
            return False
        except Exception:
            return False
    
    def read_hosts(self) -> Optional[str]:
        """
        读取hosts文件内容
        
        Returns:
            hosts文件内容，失败返回None
        """
        try:
            with open(self.hosts_path, 'r', encoding='utf-8') as f:
                return f.read()
        except Exception as e:
            print(f"读取hosts文件失败: {e}")
            return None
    
    def backup_hosts(self) -> bool:
        """
        备份hosts文件
        
        Returns:
            是否备份成功
        """
        try:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            backup_dir = os.path.join(os.path.dirname(self.hosts_path), "hosts_backup")
            
            # 创建备份目录
            if not os.path.exists(backup_dir):
                os.makedirs(backup_dir)
            
            self.backup_path = os.path.join(backup_dir, f"hosts_backup_{timestamp}.txt")
            shutil.copy2(self.hosts_path, self.backup_path)
            print(f"已备份hosts文件到: {self.backup_path}")
            return True
        except Exception as e:
            print(f"备份hosts文件失败: {e}")
            return False
    
    def find_domain_entries(self, domain: str) -> List[Tuple[int, str]]:
        """
        查找域名在hosts文件中的所有条目
        
        Args:
            domain: 要查找的域名
            
        Returns:
            [(行号, 行内容), ...] 列表
        """
        entries = []
        content = self.read_hosts()
        if not content:
            return entries
        
        lines = content.split('\n')
        # 匹配IP地址和域名的正则表达式
        # 格式: IP地址 + 空白字符 + 域名
        pattern = re.compile(r'^\s*(\d+\.\d+\.\d+\.\d+)\s+' + re.escape(domain) + r'\s*$', re.IGNORECASE)
        
        for i, line in enumerate(lines):
            # 跳过注释行
            stripped = line.strip()
            if stripped.startswith('#'):
                continue
            
            if pattern.match(line):
                entries.append((i, line))
        
        return entries
    
    def check_domain_exists(self, domain: str) -> Tuple[bool, Optional[str]]:
        """
        检查域名是否已存在于hosts文件中
        
        Args:
            domain: 要检查的域名
            
        Returns:
            (是否存在, 对应的IP地址)
        """
        entries = self.find_domain_entries(domain)
        if entries:
            # 提取第一个匹配项的IP地址
            line = entries[0][1]
            ip_match = re.search(r'(\d+\.\d+\.\d+\.\d+)', line)
            if ip_match:
                return True, ip_match.group(1)
        return False, None
    
    def add_or_update_domain(self, domain: str, ip: str, comment: str = None) -> bool:
        """
        添加或更新域名的IP映射
        
        Args:
            domain: 域名
            ip: IP地址
            comment: 可选的注释
            
        Returns:
            是否操作成功
        """
        try:
            # 先备份
            if not self.backup_hosts():
                print("警告: 备份失败，但继续执行...")
            
            content = self.read_hosts()
            if content is None:
                return False
            
            lines = content.split('\n')
            entries = self.find_domain_entries(domain)
            
            # 准备新的条目
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            if comment:
                new_entry = f"{ip}\t{domain}  # {comment} - {timestamp}"
            else:
                new_entry = f"{ip}\t{domain}  # Updated by KeyAuth Speed Optimizer - {timestamp}"
            
            if entries:
                # 域名已存在，更新第一个条目，注释掉其他的
                for idx, (line_num, _) in enumerate(entries):
                    if idx == 0:
                        lines[line_num] = new_entry
                    else:
                        # 注释掉其他旧条目
                        lines[line_num] = "# " + lines[line_num].lstrip('#').strip()
                print(f"已更新 {domain} 的IP映射: {ip}")
            else:
                # 域名不存在，添加新条目
                # 在文件末尾添加
                if lines and lines[-1].strip():
                    lines.append('')  # 添加空行
                lines.append(f"# KeyAuth Speed Optimizer Entry")
                lines.append(new_entry)
                print(f"已添加 {domain} 的IP映射: {ip}")
            
            # 写入文件
            new_content = '\n'.join(lines)
            with open(self.hosts_path, 'w', encoding='utf-8') as f:
                f.write(new_content)
            
            return True
            
        except PermissionError:
            print("错误: 没有权限修改hosts文件，请以管理员身份运行程序")
            return False
        except Exception as e:
            print(f"添加/更新hosts条目失败: {e}")
            return False
    
    def remove_domain(self, domain: str) -> bool:
        """
        从hosts文件中移除域名
        
        Args:
            domain: 要移除的域名
            
        Returns:
            是否操作成功
        """
        try:
            # 先备份
            if not self.backup_hosts():
                print("警告: 备份失败，但继续执行...")
            
            content = self.read_hosts()
            if content is None:
                return False
            
            lines = content.split('\n')
            entries = self.find_domain_entries(domain)
            
            if not entries:
                print(f"未找到 {domain} 的hosts条目")
                return False
            
            # 注释掉所有匹配的条目
            for line_num, _ in entries:
                lines[line_num] = "# " + lines[line_num].lstrip('#').strip() + " (removed)"
            
            # 写入文件
            new_content = '\n'.join(lines)
            with open(self.hosts_path, 'w', encoding='utf-8') as f:
                f.write(new_content)
            
            print(f"已移除 {domain} 的hosts条目")
            return True
            
        except PermissionError:
            print("错误: 没有权限修改hosts文件，请以管理员身份运行程序")
            return False
        except Exception as e:
            print(f"移除hosts条目失败: {e}")
            return False
    
    def flush_dns_cache(self) -> bool:
        """
        刷新DNS缓存
        
        Returns:
            是否刷新成功
        """
        try:
            system = platform.system()
            if system == "Windows":
                os.system("ipconfig /flushdns")
            elif system == "Darwin":  # macOS
                os.system("sudo dscacheutil -flushcache; sudo killall -HUP mDNSResponder")
            elif system == "Linux":
                # Linux的DNS刷新取决于使用的DNS服务
                os.system("sudo systemd-resolve --flush-caches 2>/dev/null || sudo /etc/init.d/nscd restart 2>/dev/null")
            
            print("DNS缓存已刷新")
            return True
        except Exception as e:
            print(f"刷新DNS缓存失败: {e}")
            return False
    
    def get_status(self, domain: str) -> dict:
        """
        获取域名在hosts文件中的状态
        
        Args:
            domain: 域名
            
        Returns:
            状态字典
        """
        exists, current_ip = self.check_domain_exists(domain)
        has_permission = self.check_permission()
        
        return {
            'exists': exists,
            'current_ip': current_ip,
            'has_permission': has_permission,
            'hosts_path': self.hosts_path
        }


def main():
    """测试函数"""
    manager = HostsManager()
    
    print(f"Hosts文件路径: {manager.hosts_path}")
    print(f"是否有写入权限: {manager.check_permission()}")
    
    domain = "keyauth.cc"
    status = manager.get_status(domain)
    
    print(f"\n域名 {domain} 的状态:")
    print(f"  是否存在: {status['exists']}")
    if status['current_ip']:
        print(f"  当前IP: {status['current_ip']}")
    
    # 测试添加/更新
    test_ip = "104.21.34.56"
    print(f"\n尝试设置 {domain} -> {test_ip}")
    if manager.add_or_update_domain(domain, test_ip, "测试条目"):
        print("操作成功！")
        
        # 再次检查
        exists, current_ip = manager.check_domain_exists(domain)
        print(f"\n更新后的状态:")
        print(f"  是否存在: {exists}")
        print(f"  当前IP: {current_ip}")


if __name__ == "__main__":
    main()

