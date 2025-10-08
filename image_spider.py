#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
图片爬虫脚本
用于下载指定URL的图片并保存到本地
"""

import requests
import os
from urllib.parse import urlparse
import time
from pathlib import Path

class ImageSpider:
    def __init__(self, save_directory="images"):
        """
        初始化图片爬虫
        
        Args:
            save_directory (str): 保存图片的目录
        """
        self.save_directory = save_directory
        self.session = requests.Session()
        # 设置请求头，模拟浏览器访问
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        })
        
        # 创建保存目录
        Path(self.save_directory).mkdir(parents=True, exist_ok=True)
    
    def download_image(self, url, filename=None, max_retries=3):
        """
        下载单张图片
        
        Args:
            url (str): 图片URL
            filename (str): 保存的文件名，如果为None则自动生成
            max_retries (int): 最大重试次数
            
        Returns:
            bool: 下载是否成功
        """
        for attempt in range(max_retries):
            try:
                print(f"正在下载图片: {url} (尝试 {attempt + 1}/{max_retries})")
                
                # 发送请求
                response = self.session.get(url, timeout=30, allow_redirects=True)
                
                # 检查状态码
                if response.status_code == 200:
                    pass  # 成功
                elif response.status_code in [502, 503, 504]:
                    print(f"服务器错误 {response.status_code}，等待重试...")
                    if attempt < max_retries - 1:
                        time.sleep(2 ** attempt)  # 指数退避
                        continue
                else:
                    response.raise_for_status()
                
                # 如果没有指定文件名，从URL中提取
                if filename is None:
                    parsed_url = urlparse(url)
                    filename = os.path.basename(parsed_url.path)
                    
                    # 如果URL中没有文件扩展名，尝试从Content-Type获取
                    if not filename or '.' not in filename:
                        content_type = response.headers.get('content-type', '')
                        if 'image/png' in content_type:
                            filename = f"image_{int(time.time())}.png"
                        elif 'image/jpeg' in content_type or 'image/jpg' in content_type:
                            filename = f"image_{int(time.time())}.jpg"
                        elif 'image/gif' in content_type:
                            filename = f"image_{int(time.time())}.gif"
                        else:
                            filename = f"image_{int(time.time())}.png"  # 默认为png
                
                # 构建完整的保存路径
                save_path = os.path.join(self.save_directory, filename)
                
                # 保存图片
                with open(save_path, 'wb') as f:
                    f.write(response.content)
                
                print(f"图片下载成功: {save_path}")
                print(f"文件大小: {len(response.content)} 字节")
                return True
                
            except requests.exceptions.RequestException as e:
                print(f"尝试 {attempt + 1} 失败 - 网络错误: {e}")
                if attempt < max_retries - 1:
                    print(f"等待 {2 ** attempt} 秒后重试...")
                    time.sleep(2 ** attempt)
                    continue
            except IOError as e:
                print(f"下载失败 - 文件保存错误: {e}")
                return False
            except Exception as e:
                print(f"下载失败 - 未知错误: {e}")
                return False
        
        print(f"所有重试都失败了，无法下载图片: {url}")
        return False
    
    def download_images(self, urls):
        """
        批量下载图片
        
        Args:
            urls (list): 图片URL列表
            
        Returns:
            dict: 下载结果统计
        """
        results = {"success": 0, "failed": 0, "total": len(urls)}
        
        for i, url in enumerate(urls, 1):
            print(f"\n[{i}/{len(urls)}] 处理图片...")
            if self.download_image(url):
                results["success"] += 1
            else:
                results["failed"] += 1
            
            # 添加延时，避免请求过于频繁
            time.sleep(1)
        
        return results

def range_spider(base_url, start, end, save_directory="downloaded_images"):
    """
    范围爬虫 - 批量下载连续编号的图片
    
    Args:
        base_url (str): 基础URL，包含需要替换的编号部分
        start (int): 开始编号
        end (int): 结束编号（不包含）
        save_directory (str): 保存目录
    
    Example:
        range_spider("http://example.com/thumb/1.png", 1, 10)
        # 会下载 1.png, 2.png, ..., 9.png
    """
    spider = ImageSpider(save_directory)
    
    print(f"=== 开始批量下载 {start} 到 {end-1} 编号的图片 ===")
    
    success_count = 0
    for i in range(start, end):
        current_url = base_url.replace("1.png", f"{i}.png")
        print(f"\n[{i-start+1}/{end-start}] 下载编号 {i} 的图片")
        
        if spider.download_image(current_url, f"image_{i}.png"):
            success_count += 1
        
        time.sleep(1)  # 避免请求过于频繁
    
    print(f"\n=== 批量下载完成 ===")
    print(f"成功下载: {success_count}/{end-start} 张图片")

def main():
    """主函数 - 批量下载图片"""
    print("=== 图片批量下载器 ===")
    print("1. 单张图片下载")
    print("2. 批量范围下载")
    print("3. 自定义URL列表下载")
    
    choice = input("\n请选择下载模式 (1/2/3): ").strip()
    
    if choice == "1":
        # 单张图片下载
        url = input("请输入图片URL: ").strip()
        if not url:
            url = "http://d.istudy.szpu.edu.cn/doc/48/ccec74621b34d5651bf5eb7f5dc804f9/thumb/1.png"
            print(f"使用默认URL: {url}")
        
        filename = input("请输入保存文件名 (留空自动生成): ").strip()
        if not filename:
            filename = None
        
        spider = ImageSpider(save_directory="downloaded_images")
        print(f"\n=== 开始下载单张图片 ===")
        success = spider.download_image(url, filename)
        
        if success:
            print("\n✅ 下载完成")
        else:
            print("\n❌ 下载失败")
    
    elif choice == "2":
        # 批量范围下载
        base_url = input("请输入基础URL (包含编号1): ").strip()
        if not base_url:
            base_url = "http://d.istudy.szpu.edu.cn/doc/48/ccec74621b34d5651bf5eb7f5dc804f9/thumb/1.png"
            print(f"使用默认URL: {base_url}")
        
        try:
            start = int(input("请输入开始编号: ").strip())
            end = int(input("请输入结束编号 (不包含): ").strip())
            
            if start >= end:
                print("❌ 开始编号必须小于结束编号")
                return
            
            print(f"\n=== 开始批量下载 {start} 到 {end-1} 编号的图片 ===")
            range_spider(base_url, start, end)
            
        except ValueError:
            print("❌ 请输入有效的数字")
    
    elif choice == "3":
        # 自定义URL列表下载
        print("请输入图片URL列表 (每行一个URL，输入空行结束):")
        urls = []
        while True:
            url = input().strip()
            if not url:
                break
            urls.append(url)
        
        if not urls:
            print("❌ 没有输入任何URL")
            return
        
        spider = ImageSpider(save_directory="downloaded_images")
        print(f"\n=== 开始批量下载 {len(urls)} 张图片 ===")
        results = spider.download_images(urls)
        
        print(f"\n=== 下载统计 ===")
        print(f"总计: {results['total']} 张")
        print(f"成功: {results['success']} 张")
        print(f"失败: {results['failed']} 张")
        print(f"成功率: {results['success']/results['total']*100:.1f}%")
    
    else:
        print("❌ 无效选择，请重新运行程序")

def quick_batch_download():
    """快速批量下载函数 - 用于直接调用"""
    base_url = "http://d.istudy.szpu.edu.cn/doc/48/ccec74621b34d5651bf5eb7f5dc804f9/thumb/1.png"
    start_num = 1
    end_num = 10  # 下载1-9编号的图片
    
    print(f"=== 快速批量下载模式 ===")
    print(f"基础URL: {base_url}")
    print(f"下载范围: {start_num} 到 {end_num-1}")
    
    range_spider(base_url, start_num, end_num)

if __name__ == "__main__":
    main()