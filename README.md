# 图片爬虫工具 (Image Spider)

一个功能强大的Python图片下载工具，支持单张图片下载、批量范围下载和自定义URL列表下载。

## 🚀 功能特性

- ✅ **单张图片下载** - 下载指定URL的单张图片
- ✅ **批量范围下载** - 自动下载连续编号的图片文件
- ✅ **自定义列表下载** - 批量下载用户指定的多个URL
- ✅ **智能重试机制** - 网络失败时自动重试，支持指数退避
- ✅ **多种文件格式** - 支持PNG、JPG、GIF等常见图片格式
- ✅ **进度显示** - 实时显示下载进度和统计信息
- ✅ **错误处理** - 完善的异常处理和错误提示
- ✅ **防封机制** - 随机User-Agent和请求间隔，避免被服务器限制

## 📦 安装依赖

```bash
pip install -r requirements.txt
```

或手动安装：

```bash
pip install requests pathlib
```

## 🎯 使用方法

### 方式一：交互式运行

```bash
python image_spider.py
```

运行后会显示菜单：

```
=== 图片批量下载器 ===
1. 单张图片下载
2. 批量范围下载  
3. 自定义URL列表下载

请选择下载模式 (1/2/3):
```

### 方式二：直接调用函数

```python
from image_spider import ImageSpider, range_spider

# 单张图片下载
spider = ImageSpider(save_directory="my_images")
spider.download_image("http://example.com/image.png", "my_image.png")

# 批量范围下载
range_spider("http://example.com/thumb/1.png", 1, 10)
```

## 📋 详细功能说明

### 1. 单张图片下载

下载指定URL的单张图片，支持自定义文件名。

**示例：**
```python
spider = ImageSpider(save_directory="downloaded_images")
success = spider.download_image(
    "http://d.istudy.szpu.edu.cn/doc/48/ccec74621b34d5651bf5eb7f5dc804f9/thumb/1.png",
    "szpu_thumb_1.png"
)
```

### 2. 批量范围下载

适用于有连续编号的图片文件，如：
- `http://example.com/images/1.png`
- `http://example.com/images/2.png`
- `http://example.com/images/3.png`

**示例：**
```python
# 下载编号1-9的图片
range_spider("http://example.com/images/1.png", 1, 10)
```

### 3. 自定义URL列表下载

批量下载多个不同的URL。

**示例：**
```python
urls = [
    "http://example.com/image1.jpg",
    "http://example.com/image2.png",
    "http://example.com/image3.gif"
]

spider = ImageSpider()
results = spider.download_images(urls)
print(f"成功下载: {results['success']}/{results['total']} 张图片")
```

## ⚙️ 配置选项

### ImageSpider 类参数

```python
spider = ImageSpider(
    save_directory="images"  # 保存目录，默认为"images"
)
```

### download_image 方法参数

```python
spider.download_image(
    url,                    # 图片URL（必需）
    filename=None,          # 保存文件名，None时自动生成
    max_retries=3          # 最大重试次数，默认3次
)
```

### range_spider 函数参数

```python
range_spider(
    base_url,              # 基础URL，包含需要替换的编号部分
    start,                 # 开始编号
    end,                   # 结束编号（不包含）
    save_directory="downloaded_images"  # 保存目录
)
```

## 📁 文件结构

```
spider_for_xxt/
├── image_spider.py      # 主程序文件
├── requirements.txt     # 依赖包列表
├── README.md           # 说明文档
└── downloaded_images/  # 默认下载目录（运行后自动创建）
```

## 🔧 高级功能

### 自定义请求头

程序内置了多种User-Agent，会随机选择以避免被服务器识别：

```python
user_agents = [
    'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36...',
    'Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:89.0) Gecko/20100101...',
    # ... 更多
]
```

### 重试机制

- 默认最大重试3次
- 使用指数退避算法（1秒、2秒、4秒）
- 针对502、503、504服务器错误特别处理

### 文件命名规则

1. 如果指定了文件名，直接使用
2. 如果未指定，从URL中提取文件名
3. 如果URL中无文件扩展名，根据Content-Type自动判断
4. 默认使用时间戳命名：`image_1633024800.png`

## 🚨 注意事项

1. **遵守网站robots.txt** - 请确保你有权限下载目标网站的图片
2. **合理设置间隔** - 程序默认每次下载间隔1秒，避免对服务器造成压力
3. **网络环境** - 某些网站可能需要特殊的网络环境或代理
4. **文件大小** - 大文件下载时请耐心等待
5. **存储空间** - 批量下载前请确保有足够的磁盘空间

## 🐛 常见问题

### Q: 下载失败，显示502错误
A: 这通常是服务器临时不可用，程序会自动重试。如果持续失败，可能是：
- 服务器维护中
- URL已失效
- 需要特殊的访问权限

### Q: 如何下载需要登录的网站图片？
A: 可以手动添加cookies或session信息到请求头中。

### Q: 批量下载时如何暂停？
A: 使用 `Ctrl+C` 可以中断程序运行。

## 📈 更新日志

### v1.0.0 (2024-10-08)
- ✨ 初始版本发布
- ✅ 支持单张图片下载
- ✅ 支持批量范围下载
- ✅ 支持自定义URL列表下载
- ✅ 完善的错误处理和重试机制

## 📄 许可证

本项目采用 MIT 许可证 - 详见 [LICENSE](LICENSE) 文件

## 🤝 贡献

欢迎提交 Issue 和 Pull Request！

## 📞 联系方式

如有问题或建议，请通过以下方式联系：
- 提交 GitHub Issue
- 发送邮件至：[your-email@example.com]

---

**⚠️ 免责声明：请合法合规使用本工具，尊重网站的版权和使用条款。**
