# 学习通作业图片爬虫 (XueXiTong Image Spider)

专为学习通（超星学习通）平台设计的作业图片批量下载工具，帮助学生快速保存和整理作业相关图片资源。

## 🚀 功能特性

- 📚 **学习通专用** - 专门针对学习通平台的图片URL格式优化
- ✅ **作业图片批量下载** - 快速下载作业中的所有图片资源
- ✅ **连续编号识别** - 自动识别学习通图片的编号规律（如1.png, 2.png...）
- ✅ **智能重试机制** - 网络失败时自动重试，应对学习通服务器不稳定
- ✅ **多种文件格式** - 支持PNG、JPG、GIF等学习通常用图片格式
- ✅ **进度显示** - 实时显示下载进度，方便跟踪作业图片下载状态
- ✅ **本地整理** - 自动创建文件夹，按作业分类保存图片
- ✅ **防封机制** - 模拟真实浏览器访问，避免被学习通服务器限制

## 📦 安装依赖

```bash
pip install -r requirements.txt
```

或手动安装：

```bash
pip install requests pathlib
```

## 🎯 使用方法

### 📖 学习通作业图片URL获取步骤

#### 方法一：开发者工具获取（推荐）

1. **打开开发者工具**：
   - 在学习通作业页面按 `F12` 或右键 → "检查"
   - 切换到 `Network`（网络）选项卡
   - 在过滤器中选择 `Img`（图片）

2. **刷新页面加载图片**：
   - 按 `Ctrl+F5` 刷新页面
   - 观察Network面板中加载的图片文件

3. **找到目标图片**：
   - 在图片列表中找到作业相关的图片（通常文件名为 `1.png`, `2.png` 等）
   - 右键点击图片文件 → "Copy" → "Copy link address"
   - 获得完整URL格式：`http://d.istudy.szpu.edu.cn/doc/48/ccec74621b34d5651bf5eb7f5dc804f9/thumb/1.png`

#### 方法二：直接右键获取（简单但可能不完整）

1. **直接获取图片URL**：
   - 在学习通中打开作业页面
   - 右键点击图片 → "在新标签页中打开图片"
   - 复制浏览器地址栏中的URL

⚠️ **注意**：方法二获取的URL可能经过重定向，建议使用方法一获取原始URL。

2. **运行爬虫程序**：

```bash
python image_spider.py
```

运行后会显示菜单：

```
=== 图片批量下载器 ===
1. 单张图片下载      # 下载单个作业图片
2. 批量范围下载      # 下载整套作业的所有图片（推荐）
3. 自定义URL列表下载  # 下载多个不同作业的图片

请选择下载模式 (1/2/3):
```

### 💡 推荐使用方式（批量下载作业）

选择模式2，然后：
- 输入第一张图片的URL（包含1.png）
- 输入开始编号：1
- 输入结束编号：根据作业图片数量+1（如有10张图片，输入11）

程序会自动下载该作业的所有图片！

### 方式二：直接调用函数（适合程序员）

```python
from image_spider import ImageSpider, range_spider

# 下载单张学习通作业图片
spider = ImageSpider(save_directory="作业图片")
spider.download_image(
    "http://d.istudy.szpu.edu.cn/doc/48/ccec74621b34d5651bf5eb7f5dc804f9/thumb/1.png",
    "数学作业_第1题.png"
)

# 批量下载整套作业图片（推荐）
range_spider(
    "http://d.istudy.szpu.edu.cn/doc/48/ccec74621b34d5651bf5eb7f5dc804f9/thumb/1.png", 
    1, 11  # 下载1-10题的图片
)
```

## 📋 学习通作业场景详解

### 🎯 场景1：下载单题作业图片

当你只需要保存某一道题的图片时使用。

**操作步骤：**
1. 在学习通作业中右键图片 → "在新标签页中打开"
2. 复制URL
3. 选择模式1，粘贴URL

**代码示例：**
```python
spider = ImageSpider(save_directory="数学作业")
success = spider.download_image(
    "http://d.istudy.szpu.edu.cn/doc/48/ccec74621b34d5651bf5eb7f5dc804f9/thumb/1.png",
    "第1题.png"
)
```

### 🎯 场景2：批量下载整套作业（最常用）

学习通的作业图片通常按连续编号存储，如：
- `http://d.istudy.szpu.edu.cn/.../thumb/1.png` （第1题）
- `http://d.istudy.szpu.edu.cn/.../thumb/2.png` （第2题）
- `http://d.istudy.szpu.edu.cn/.../thumb/3.png` （第3题）

**操作步骤：**
1. 获取第1题的图片URL
2. 选择模式2
3. 输入URL和题目数量范围

**代码示例：**
```python
# 下载1-10题的作业图片
range_spider("http://d.istudy.szpu.edu.cn/.../thumb/1.png", 1, 11)
```

### 🎯 场景3：下载多个不同作业

当你需要下载来自不同章节或不同课程的作业图片时。

**操作步骤：**
1. 收集各个作业的图片URL
2. 选择模式3
3. 逐个输入URL

**代码示例：**
```python
urls = [
    "http://d.istudy.szpu.edu.cn/.../数学作业/1.png",
    "http://d.istudy.szpu.edu.cn/.../物理作业/1.png", 
    "http://d.istudy.szpu.edu.cn/.../化学作业/1.png"
]

spider = ImageSpider(save_directory="所有作业")
results = spider.download_images(urls)
print(f"成功下载: {results['success']}/{results['total']} 个作业")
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

## 🔍 开发者工具使用技巧

### 浏览器开发者工具详细操作

1. **Chrome/Edge 开发者工具**：
   ```
   快捷键：F12 或 Ctrl+Shift+I
   路径：右键 → 检查 → Network → Img
   ```

2. **Firefox 开发者工具**：
   ```
   快捷键：F12 或 Ctrl+Shift+I  
   路径：右键 → 检查元素 → 网络 → 图像
   ```

### 识别学习通图片URL特征

✅ **正确的URL格式**：
```
http://d.istudy.szpu.edu.cn/doc/48/ccec74621b34d5651bf5eb7f5dc804f9/thumb/1.png
http://d.istudy.szpu.edu.cn/doc/[文档ID]/thumb/[编号].png
```

❌ **错误的URL格式**：
```
https://mooc1-1.chaoxing.com/... (重定向URL)
blob:https://... (临时URL)
data:image/... (base64编码)
```

### 快速批量获取技巧

1. **确定图片数量**：在Network面板搜索 `.png` 或 `thumb`
2. **查看编号规律**：观察文件名是否为 1.png, 2.png, 3.png...
3. **复制基础URL**：选择编号为1的图片URL作为基础模板

## 🚨 学习通使用注意事项

1. **仅限学习用途** - 本工具仅用于下载自己的作业图片，方便离线学习和复习
2. **网络环境要求** - 确保能正常访问学习通平台（校园网环境最佳）
3. **合理使用频率** - 程序默认每次下载间隔1秒，避免对学习通服务器造成压力
4. **URL有效性** - 学习通的图片URL可能有时效性，建议及时下载
5. **存储空间** - 作业图片较多时，请确保有足够的磁盘空间
6. **文件整理** - 建议为不同课程/章节创建不同的保存目录

## 🐛 常见问题

### Q: 如何确定作业有多少张图片？
A: 
1. 使用开发者工具的Network面板，查看加载了多少张图片
2. 或者先用程序尝试下载较大范围（如1-50），程序会自动跳过不存在的图片
3. 观察图片文件名的编号规律

### Q: 获取的URL格式不对怎么办？
A: 确保URL格式类似：`http://d.istudy.szpu.edu.cn/doc/.../thumb/1.png`
- 必须包含 `1.png` 这样的编号
- 如果URL中是 `2.png` 或其他编号，请手动改为 `1.png`
- 避免使用经过重定向的URL

### Q: 开发者工具找不到图片怎么办？
A: 
1. 确保在Network面板中选择了 `Img` 过滤器
2. 刷新页面时确保图片完全加载
3. 有些图片可能在 `XHR` 或 `All` 类别中，可以尝试查看
4. 检查是否有懒加载，需要滚动页面触发图片加载

### Q: 下载失败，显示502错误
A: 这通常是学习通服务器临时不可用，程序会自动重试。如果持续失败，可能是：
- 学习通服务器维护中
- URL已失效或过期
- 网络连接问题
- 需要在校园网环境下访问

### Q: 批量下载时如何暂停？
A: 使用 `Ctrl+C` 可以中断程序运行。

### Q: 下载的图片文件名乱码怎么办？
A: 程序会自动按编号命名（如 `image_1.png`），避免中文乱码问题。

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
