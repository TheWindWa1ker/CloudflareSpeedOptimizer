#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
GUI界面模块
基于Tkinter实现的图形界面
"""

import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
import threading
import os
import sys

from speed_test import SpeedTest
from hosts_manager import HostsManager
from language import LanguageManager
from config import ConfigManager


class MainWindow:
    """主窗口类"""
    
    def __init__(self):
        """初始化主窗口"""
        self.root = tk.Tk()
        self.lang = LanguageManager()
        self.config = ConfigManager()
        self.hosts_manager = HostsManager()
        self.speed_test = None
        self.test_result = None
        self.is_testing = False
        
        self.setup_window()
        self.create_menu()
        self.create_widgets()
        self.update_ui_text()
        self.load_hosts_status()
        
    def setup_window(self):
        """设置窗口属性"""
        self.root.title(self.lang.get('app_title'))
        
        # 设置窗口大小和位置
        width = self.config.get('window_width', 800)
        height = self.config.get('window_height', 600)
        screen_width = self.root.winfo_screenwidth()
        screen_height = self.root.winfo_screenheight()
        x = (screen_width - width) // 2
        y = (screen_height - height) // 2
        self.root.geometry(f'{width}x{height}+{x}+{y}')
        
        # 设置窗口图标（如果有）
        # self.root.iconbitmap('icon.ico')
        
        # 设置窗口关闭事件
        self.root.protocol("WM_DELETE_WINDOW", self.on_closing)
        
    def create_menu(self):
        """创建菜单栏"""
        menubar = tk.Menu(self.root)
        self.root.config(menu=menubar)
        
        # 文件菜单
        file_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label=self.lang.get('menu_file'), menu=file_menu)
        file_menu.add_command(label=self.lang.get('menu_exit'), command=self.on_closing)
        
        # 工具菜单
        tools_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label=self.lang.get('menu_tools'), menu=tools_menu)
        tools_menu.add_command(label=self.lang.get('menu_flush_dns'), command=self.flush_dns)
        tools_menu.add_command(label=self.lang.get('menu_open_hosts'), command=self.open_hosts_file)
        tools_menu.add_command(label=self.lang.get('menu_backup_hosts'), command=self.backup_hosts)
        
        # 帮助菜单
        help_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label=self.lang.get('menu_help'), menu=help_menu)
        help_menu.add_command(label=self.lang.get('menu_about'), command=self.show_about)
        
    def create_widgets(self):
        """创建界面组件"""
        # 主框架
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # 配置网格权重
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(0, weight=1)
        main_frame.rowconfigure(3, weight=1)
        
        # === 状态栏 ===
        status_frame = ttk.LabelFrame(main_frame, text=self.lang.get('status_label'), padding="5")
        status_frame.grid(row=0, column=0, sticky=(tk.W, tk.E), pady=(0, 10))
        status_frame.columnconfigure(1, weight=1)
        
        self.status_var = tk.StringVar(value=self.lang.get('status_idle'))
        status_label = ttk.Label(status_frame, textvariable=self.status_var, font=('', 10, 'bold'))
        status_label.grid(row=0, column=0, sticky=tk.W, padx=5)
        
        self.progress_var = tk.DoubleVar()
        self.progress_bar = ttk.Progressbar(status_frame, variable=self.progress_var, maximum=100)
        self.progress_bar.grid(row=0, column=1, sticky=(tk.W, tk.E), padx=5)
        
        # === 控制按钮 ===
        button_frame = ttk.Frame(main_frame)
        button_frame.grid(row=1, column=0, sticky=(tk.W, tk.E), pady=(0, 10))
        button_frame.columnconfigure(0, weight=1)
        button_frame.columnconfigure(1, weight=1)
        
        self.start_button = ttk.Button(button_frame, text=self.lang.get('start_test'), 
                                       command=self.start_test, width=20)
        self.start_button.grid(row=0, column=0, padx=5)
        
        self.apply_button = ttk.Button(button_frame, text=self.lang.get('apply_to_hosts'), 
                                       command=self.apply_to_hosts, width=20, state=tk.DISABLED)
        self.apply_button.grid(row=0, column=1, padx=5)
        
        # === Hosts 状态 ===
        hosts_frame = ttk.LabelFrame(main_frame, text=self.lang.get('hosts_status_label'), padding="10")
        hosts_frame.grid(row=2, column=0, sticky=(tk.W, tk.E), pady=(0, 10))
        hosts_frame.columnconfigure(1, weight=1)
        
        # 域名
        ttk.Label(hosts_frame, text=self.lang.get('domain')).grid(row=0, column=0, sticky=tk.W, pady=2)
        self.domain_var = tk.StringVar(value=self.config.get('domain'))
        ttk.Label(hosts_frame, textvariable=self.domain_var, font=('', 9, 'bold')).grid(row=0, column=1, sticky=tk.W, pady=2)
        
        # 当前IP
        ttk.Label(hosts_frame, text=self.lang.get('current_ip')).grid(row=1, column=0, sticky=tk.W, pady=2)
        self.current_ip_var = tk.StringVar(value=self.lang.get('not_set'))
        ttk.Label(hosts_frame, textvariable=self.current_ip_var).grid(row=1, column=1, sticky=tk.W, pady=2)
        
        # 权限
        ttk.Label(hosts_frame, text=self.lang.get('permission')).grid(row=2, column=0, sticky=tk.W, pady=2)
        self.permission_var = tk.StringVar()
        self.permission_label = ttk.Label(hosts_frame, textvariable=self.permission_var)
        self.permission_label.grid(row=2, column=1, sticky=tk.W, pady=2)
        
        # === 测试结果 ===
        result_frame = ttk.LabelFrame(main_frame, text=self.lang.get('result_label'), padding="10")
        result_frame.grid(row=3, column=0, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(0, 10))
        result_frame.columnconfigure(0, weight=1)
        result_frame.rowconfigure(0, weight=1)
        
        # 使用滚动文本框显示结果
        self.result_text = scrolledtext.ScrolledText(result_frame, height=10, wrap=tk.WORD)
        self.result_text.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # === 设置面板 ===
        settings_frame = ttk.LabelFrame(main_frame, text=self.lang.get('settings'), padding="10")
        settings_frame.grid(row=4, column=0, sticky=(tk.W, tk.E))
        settings_frame.columnconfigure(1, weight=1)
        
        row = 0
        
        # 语言选择
        ttk.Label(settings_frame, text=self.lang.get('language')).grid(row=row, column=0, sticky=tk.W, pady=2)
        self.language_var = tk.StringVar(value=self.lang.get_current_language())
        language_combo = ttk.Combobox(settings_frame, textvariable=self.language_var, 
                                     values=['zh_CN', 'en_US'], state='readonly', width=15)
        language_combo.grid(row=row, column=1, sticky=tk.W, pady=2, padx=5)
        language_combo.bind('<<ComboboxSelected>>', self.on_language_change)
        row += 1
        
        # 测试模式
        ttk.Label(settings_frame, text=self.lang.get('test_mode')).grid(row=row, column=0, sticky=tk.W, pady=2)
        self.test_mode_var = tk.BooleanVar(value=self.config.get('use_http'))
        mode_frame = ttk.Frame(settings_frame)
        mode_frame.grid(row=row, column=1, sticky=tk.W, pady=2, padx=5)
        ttk.Radiobutton(mode_frame, text=self.lang.get('tcp_mode'), variable=self.test_mode_var, 
                       value=False).pack(side=tk.LEFT, padx=5)
        ttk.Radiobutton(mode_frame, text=self.lang.get('http_mode'), variable=self.test_mode_var, 
                       value=True).pack(side=tk.LEFT, padx=5)
        row += 1
        
        # 使用Cloudflare IP段
        self.use_cf_ips_var = tk.BooleanVar(value=self.config.get('use_cloudflare_ips'))
        ttk.Checkbutton(settings_frame, text=self.lang.get('use_cf_ips'), 
                       variable=self.use_cf_ips_var).grid(row=row, column=1, sticky=tk.W, pady=2, padx=5)
        
    def update_ui_text(self):
        """更新UI文本(用于语言切换)"""
        self.root.title(self.lang.get('app_title'))
        
    def load_hosts_status(self):
        """加载Hosts文件状态"""
        domain = self.config.get('domain')
        status = self.hosts_manager.get_status(domain)
        
        if status['current_ip']:
            self.current_ip_var.set(status['current_ip'])
        else:
            self.current_ip_var.set(self.lang.get('not_set'))
        
        if status['has_permission']:
            self.permission_var.set(self.lang.get('permission_ok'))
            self.permission_label.config(foreground='green')
        else:
            self.permission_var.set(self.lang.get('permission_denied'))
            self.permission_label.config(foreground='red')
    
    def log_message(self, message: str):
        """在结果框中显示消息"""
        self.result_text.insert(tk.END, message + '\n')
        self.result_text.see(tk.END)
        self.root.update()
    
    def start_test(self):
        """开始测试"""
        if self.is_testing:
            return
        
        # 保存配置
        self.config.set('use_http', self.test_mode_var.get())
        self.config.set('use_cloudflare_ips', self.use_cf_ips_var.get())
        self.config.save()
        
        self.is_testing = True
        self.start_button.config(state=tk.DISABLED)
        self.apply_button.config(state=tk.DISABLED)
        self.status_var.set(self.lang.get('status_testing'))
        self.progress_var.set(0)
        self.result_text.delete(1.0, tk.END)
        
        # 在新线程中运行测试
        thread = threading.Thread(target=self.run_test_thread)
        thread.daemon = True
        thread.start()
    
    def run_test_thread(self):
        """在后台线程中运行测试"""
        try:
            domain = self.config.get('domain')
            port = self.config.get('port')
            timeout = self.config.get('timeout')
            ping_times = self.config.get('ping_times')
            use_http = self.test_mode_var.get()
            use_cf_ips = self.use_cf_ips_var.get()
            
            self.log_message(self.lang.get('msg_test_start', domain=domain))
            self.log_message("=" * 50)
            
            # 创建测试器
            self.speed_test = SpeedTest(domain=domain, port=port, timeout=timeout, ping_times=ping_times)
            
            # 进度回调
            def progress_callback(current, total):
                percent = int(current * 100 / total) if total > 0 else 0
                self.progress_var.set(percent)
                msg = self.lang.get('msg_test_progress', current=current, total=total, percent=percent)
                self.root.after(0, lambda: self.status_var.set(msg))
            
            # 运行测试
            self.test_result = self.speed_test.run_test(
                use_http=use_http,
                use_cloudflare_ips=use_cf_ips,
                progress_callback=progress_callback
            )
            
            # 显示结果
            self.root.after(0, self.show_test_result)
            
        except Exception as e:
            error_msg = self.lang.get('msg_test_error', error=str(e))
            self.root.after(0, lambda: self.log_message(f"\n❌ {error_msg}"))
            self.root.after(0, lambda: self.status_var.set(self.lang.get('status_error')))
        finally:
            self.is_testing = False
            self.root.after(0, lambda: self.start_button.config(state=tk.NORMAL))
    
    def show_test_result(self):
        """显示测试结果"""
        if self.test_result:
            self.log_message("")
            self.log_message("=" * 50)
            self.log_message(f"✓ {self.lang.get('msg_test_complete', ip=self.test_result['ip'])}")
            self.log_message("")
            self.log_message(f"{self.lang.get('fastest_ip')} {self.test_result['ip']}")
            self.log_message(f"{self.lang.get('avg_delay')} {self.test_result['avg_delay']:.2f} ms")
            self.log_message(f"{self.lang.get('loss_rate')} {self.test_result['loss_rate']:.2%}")
            self.log_message(f"{self.lang.get('success_rate')} {self.test_result['success_count']}/{self.test_result['total_tests']}")
            
            if self.test_result.get('status_code'):
                self.log_message(f"HTTP Status: {self.test_result['status_code']}")
            
            self.status_var.set(self.lang.get('status_completed'))
            self.apply_button.config(state=tk.NORMAL)
        else:
            self.log_message(f"\n⚠ {self.lang.get('msg_test_no_result')}")
            self.status_var.set(self.lang.get('status_completed'))
    
    def apply_to_hosts(self):
        """应用到Hosts文件"""
        if not self.test_result:
            messagebox.showwarning(self.lang.get('warning'), self.lang.get('no_result'))
            return
        
        # 检查权限
        if not self.hosts_manager.check_permission():
            messagebox.showerror(self.lang.get('error'), self.lang.get('msg_hosts_no_permission'))
            return
        
        domain = self.config.get('domain')
        ip = self.test_result['ip']
        
        # 确认对话框
        if messagebox.askyesno(self.lang.get('confirm'), 
                              f"{self.lang.get('domain')} {domain}\n{self.lang.get('fastest_ip')} {ip}\n\n{self.lang.get('confirm')}?"):
            try:
                success = self.hosts_manager.add_or_update_domain(domain, ip)
                if success:
                    messagebox.showinfo(self.lang.get('success'), 
                                      self.lang.get('msg_hosts_updated', domain=domain, ip=ip))
                    self.load_hosts_status()
                    # 刷新DNS
                    self.hosts_manager.flush_dns_cache()
                else:
                    messagebox.showerror(self.lang.get('error'), 
                                       self.lang.get('msg_hosts_update_failed', error='Unknown error'))
            except Exception as e:
                messagebox.showerror(self.lang.get('error'), 
                                   self.lang.get('msg_hosts_update_failed', error=str(e)))
    
    def flush_dns(self):
        """刷新DNS缓存"""
        try:
            self.hosts_manager.flush_dns_cache()
            messagebox.showinfo(self.lang.get('info'), self.lang.get('msg_dns_flushed'))
        except Exception as e:
            messagebox.showerror(self.lang.get('error'), str(e))
    
    def open_hosts_file(self):
        """打开Hosts文件"""
        try:
            hosts_path = self.hosts_manager.hosts_path
            if sys.platform == 'win32':
                os.startfile(hosts_path)
            elif sys.platform == 'darwin':
                os.system(f'open "{hosts_path}"')
            else:
                os.system(f'xdg-open "{hosts_path}"')
        except Exception as e:
            messagebox.showerror(self.lang.get('error'), str(e))
    
    def backup_hosts(self):
        """备份Hosts文件"""
        try:
            if self.hosts_manager.backup_hosts():
                messagebox.showinfo(self.lang.get('success'), 
                                  self.lang.get('msg_backup_success', path=self.hosts_manager.backup_path))
            else:
                messagebox.showerror(self.lang.get('error'), 
                                   self.lang.get('msg_backup_failed', error='Unknown error'))
        except Exception as e:
            messagebox.showerror(self.lang.get('error'), 
                               self.lang.get('msg_backup_failed', error=str(e)))
    
    def show_about(self):
        """显示关于对话框"""
        messagebox.showinfo(self.lang.get('about_title'), self.lang.get('about_content'))
    
    def on_language_change(self, event=None):
        """语言切换事件"""
        new_lang = self.language_var.get()
        self.lang.set_language(new_lang)
        self.config.set('language', new_lang)
        self.config.save()
        
        # 提示需要重启
        messagebox.showinfo(self.lang.get('info'), 
                          'Language changed. Please restart the application.\n语言已更改，请重启应用程序。')
    
    def on_closing(self):
        """窗口关闭事件"""
        # 保存窗口大小
        self.config.set('window_width', self.root.winfo_width())
        self.config.set('window_height', self.root.winfo_height())
        self.config.save()
        
        self.root.destroy()
    
    def run(self):
        """运行主循环"""
        self.root.mainloop()


def main():
    """主函数"""
    app = MainWindow()
    app.run()


if __name__ == "__main__":
    main()

