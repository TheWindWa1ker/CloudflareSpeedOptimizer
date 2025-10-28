#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
IP速度测试模块
基于CloudflareSpeedTest项目的逻辑实现
"""

import socket
import time
import requests
from typing import List, Tuple, Optional
import concurrent.futures
import threading
import urllib3

# 禁用SSL警告
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)


class SpeedTest:
    """IP速度测试类"""
    
    def __init__(self, domain: str = "keyauth.cc", port: int = 443, timeout: int = 2, ping_times: int = 4):
        """
        初始化速度测试
        
        Args:
            domain: 要测试的域名
            port: 测试端口
            timeout: 超时时间(秒)
            ping_times: 每个IP的测试次数
        """
        self.domain = domain
        self.port = port
        self.timeout = timeout
        self.ping_times = ping_times
        self.results = []
        self.lock = threading.Lock()
        
    def resolve_domain_ips(self) -> List[str]:
        """
        解析域名获取所有可能的IP地址
        
        Returns:
            IP地址列表
        """
        try:
            # 获取域名的所有IP地址
            addr_info = socket.getaddrinfo(self.domain, None)
            ips = list(set([info[4][0] for info in addr_info]))
            return ips
        except Exception as e:
            print(f"解析域名失败: {e}")
            return []
    
    def get_cloudflare_ips(self) -> List[str]:
        """
        获取Cloudflare的IP段
        从项目的ip.txt中获取常用IP段
        
        Returns:
            IP地址列表
        """
        # 这里使用一些常见的Cloudflare IP段
        # 实际使用时可以从ip.txt文件读取
        ip_ranges = [
            "104.16.0.0/24",
            "104.17.0.0/24", 
            "104.18.0.0/24",
            "104.19.0.0/24",
            "104.20.0.0/24",
            "104.21.0.0/24",
            "104.22.0.0/24",
            "104.23.0.0/24",
            "104.24.0.0/24",
            "104.25.0.0/24",
            "104.26.0.0/24",
            "104.27.0.0/24",
            "172.64.0.0/24",
            "172.65.0.0/24",
            "172.66.0.0/24",
            "172.67.0.0/24",
        ]
        
        # 从每个IP段中随机选择一些IP进行测试
        import random
        test_ips = []
        for ip_range in ip_ranges:
            base_ip = ip_range.split('/')[0]
            parts = base_ip.split('.')
            # 随机生成几个IP
            for _ in range(3):  # 每个段测试3个IP
                last_octet = random.randint(1, 254)
                test_ip = f"{parts[0]}.{parts[1]}.{parts[2]}.{last_octet}"
                test_ips.append(test_ip)
        
        return test_ips
    
    def tcp_ping(self, ip: str) -> Tuple[bool, float]:
        """
        TCP Ping测试
        
        Args:
            ip: IP地址
            
        Returns:
            (连接成功, 延迟时间ms)
        """
        try:
            start_time = time.time()
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(self.timeout)
            sock.connect((ip, self.port))
            sock.close()
            delay = (time.time() - start_time) * 1000  # 转换为毫秒
            return True, delay
        except Exception:
            return False, 0
    
    def http_ping(self, ip: str) -> Tuple[bool, float, int]:
        """
        HTTP Ping测试
        
        Args:
            ip: IP地址
            
        Returns:
            (连接成功, 延迟时间ms, HTTP状态码)
        """
        try:
            start_time = time.time()
            headers = {
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
                'Host': self.domain
            }
            # 使用IP地址访问，但设置Host头为域名
            url = f"https://{ip}/"
            response = requests.head(
                url,
                headers=headers,
                timeout=self.timeout,
                verify=False,  # 跳过SSL证书验证
                allow_redirects=False
            )
            delay = (time.time() - start_time) * 1000
            return True, delay, response.status_code
        except Exception:
            return False, 0, 0
    
    def test_ip(self, ip: str, use_http: bool = False) -> Optional[dict]:
        """
        测试单个IP
        
        Args:
            ip: IP地址
            use_http: 是否使用HTTP模式
            
        Returns:
            测试结果字典
        """
        success_count = 0
        total_delay = 0
        status_code = 0
        
        for _ in range(self.ping_times):
            if use_http:
                success, delay, code = self.http_ping(ip)
                if success:
                    status_code = code
            else:
                success, delay = self.tcp_ping(ip)
            
            if success:
                success_count += 1
                total_delay += delay
        
        if success_count == 0:
            return None
        
        avg_delay = total_delay / success_count
        loss_rate = (self.ping_times - success_count) / self.ping_times
        
        result = {
            'ip': ip,
            'success_count': success_count,
            'total_tests': self.ping_times,
            'avg_delay': avg_delay,
            'loss_rate': loss_rate,
            'status_code': status_code if use_http else None
        }
        
        return result
    
    def test_multiple_ips(self, ips: List[str], use_http: bool = False, 
                         max_workers: int = 50, progress_callback=None) -> List[dict]:
        """
        并发测试多个IP
        
        Args:
            ips: IP地址列表
            use_http: 是否使用HTTP模式
            max_workers: 最大并发数
            progress_callback: 进度回调函数
            
        Returns:
            测试结果列表(按延迟排序)
        """
        self.results = []
        total = len(ips)
        completed = 0
        
        with concurrent.futures.ThreadPoolExecutor(max_workers=max_workers) as executor:
            future_to_ip = {executor.submit(self.test_ip, ip, use_http): ip for ip in ips}
            
            for future in concurrent.futures.as_completed(future_to_ip):
                completed += 1
                if progress_callback:
                    progress_callback(completed, total)
                
                result = future.result()
                if result:
                    with self.lock:
                        self.results.append(result)
        
        # 按平均延迟排序
        self.results.sort(key=lambda x: x['avg_delay'])
        return self.results
    
    def get_fastest_ip(self, max_delay: float = 200, max_loss_rate: float = 0.25) -> Optional[dict]:
        """
        获取最快的IP
        
        Args:
            max_delay: 最大延迟限制(ms)
            max_loss_rate: 最大丢包率
            
        Returns:
            最快IP的测试结果
        """
        for result in self.results:
            if result['avg_delay'] <= max_delay and result['loss_rate'] <= max_loss_rate:
                return result
        
        # 如果没有符合条件的，返回延迟最低的
        return self.results[0] if self.results else None
    
    def run_test(self, use_http: bool = False, use_cloudflare_ips: bool = True,
                progress_callback=None) -> Optional[dict]:
        """
        运行完整测试流程
        
        Args:
            use_http: 是否使用HTTP模式
            use_cloudflare_ips: 是否测试Cloudflare IP段
            progress_callback: 进度回调函数
            
        Returns:
            最快IP的测试结果
        """
        print(f"开始测试 {self.domain}...")
        
        # 获取要测试的IP列表
        if use_cloudflare_ips:
            test_ips = self.get_cloudflare_ips()
            print(f"从Cloudflare IP段中选择 {len(test_ips)} 个IP进行测试")
        else:
            test_ips = self.resolve_domain_ips()
            print(f"解析到 {len(test_ips)} 个IP地址")
        
        if not test_ips:
            print("未找到可测试的IP")
            return None
        
        # 测试所有IP
        mode = "HTTP" if use_http else "TCP"
        print(f"使用 {mode} 模式进行延迟测试...")
        self.test_multiple_ips(test_ips, use_http, progress_callback=progress_callback)
        
        # 获取最快的IP
        fastest = self.get_fastest_ip()
        
        if fastest:
            print(f"\n找到最快IP: {fastest['ip']}")
            print(f"平均延迟: {fastest['avg_delay']:.2f} ms")
            print(f"丢包率: {fastest['loss_rate']:.2%}")
        else:
            print("未找到可用的IP")
        
        return fastest


def main():
    """测试函数"""
    tester = SpeedTest(domain="keyauth.cc", port=443, timeout=2, ping_times=4)
    
    def progress(completed, total):
        print(f"\r进度: {completed}/{total} ({completed*100//total}%)", end='')
    
    result = tester.run_test(use_http=False, use_cloudflare_ips=True, progress_callback=progress)
    
    if result:
        print(f"\n\n测试完成！")
        print(f"最佳IP: {result['ip']}")
        print(f"平均延迟: {result['avg_delay']:.2f} ms")
        print(f"成功率: {result['success_count']}/{result['total_tests']}")


if __name__ == "__main__":
    main()

