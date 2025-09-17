# PyTauri Hello World 应用程序

这是一个使用 ![PyTauri](https://github.com/pytauri/pytauri/) 构建的简单桌面应用程序，展示了 Python 后端与 PyTauri 桌面的集成过程，作为一个示例项目，您可以参考本示例项目构建您想要的基于python + tauri 的桌面应用。

![Python](https://img.shields.io/badge/Python-3.13+-blue.svg)
![PyTauri](https://img.shields.io/badge/PyTauri-0.8.0+-green.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

## 功能特性

- 🚀 基于 PyTauri 的现代桌面应用框架
- 🐍 Python 后端逻辑处理
- 🌐 Web 前端界面 (HTML/CSS/JavaScript)
- ⏰ 实时时间显示功能
- 🎨 简洁美观的用户界面
- 📦 一键打包成可执行文件

## 项目结构

```
pytauri-hello/
├── main.py                 # Python 后端主程序
├── dist/                   # 前端文件目录
│   └── index.html         # Web 前端界面
├── icons/                  # 应用图标
│   ├── icon.ico
│   └── icon.png
├── capabilities/          # Tauri 能力配置
│   └── default.toml
├── tauri.conf.json        # Tauri 配置文件
├── pyproject.toml         # Python 项目配置
├── compile.bat            # 打包脚本
├── .gitignore             # Git 忽略文件
└── README.md              # 项目说明文档
```

## 技术栈

### 后端
- **Python 3.13+**: 主要编程语言
- **PyTauri 0.8.0+**: Python Tauri 绑定
- **PyTauri-Wheel 0.8.0+**: Tauri 预编译轮子
- **Asyncio**: 异步编程支持

### 前端
- **HTML5**: 页面结构
- **CSS3**: 样式设计
- **JavaScript (ES6+)**: 交互逻辑
- **Tauri API**: 前后端通信

### 打包工具
- **PyInstaller 6.16.0+**: Python 应用打包
- **UPX**: 可执行文件压缩

## 安装和运行

### 环境要求

- Python 3.13 或更高版本
- Windows 操作系统
- UV 包管理器 (推荐)

### 安装步骤

1. **克隆项目**
   ```bash
   git clone https://github.com/your-username/pytauri-hello02.git
   cd pytauri-hello02
   ```

2. **安装依赖**
   ```bash
   uv sync
   ```

3. **运行应用**
   ```bash
   uv run main.py
   ```

### 开发模式

在开发过程中，你可以直接运行 Python 文件：

```bash
uv run python main.py
```

应用窗口将会打开，你可以点击按钮测试功能。

## 打包发布

### 使用打包脚本

项目提供了便捷的打包脚本 `compile.bat`：

1. **双击运行** `compile.bat` 文件
2. **等待打包完成**
3. **生成的 exe 文件** 位于 `dist/` 目录中

### 手动打包

如果你想手动打包，可以使用以下命令：

```bash
uv run pyinstaller --onefile --windowed --name "hello-pytauri" --icon="icons/icon.ico" --add-data "tauri.conf.json;." --add-data "dist/*;dist" --add-data "icons/*;icons" --add-data "capabilities/*;capabilities" --collect-all pytauri --collect-all pytauri_wheel main.py
```

### 打包选项说明

- `--onefile`: 生成单个可执行文件
- `--windowed`: 无控制台窗口的 GUI 应用
- `--name`: 指定输出文件名
- `--icon`: 指定应用图标
- `--add-data`: 包含资源文件
- `--collect-all`: 收集所有依赖模块

## 使用说明

### 基本功能

1. **启动应用**: 运行 `main.py` 或打包后的 exe 文件
2. **点击按钮**: 点击 "点击我" 按钮
3. **查看结果**: 按钮下方会显示包含当前时间的问候消息

### 界面说明

- **标题**: "Hello PyTauri 应用"
- **按钮**: 蓝色的 "点击我" 按钮
- **消息区域**: 按钮下方显示返回的消息
- **样式**: 简洁的白色卡片设计，带有阴影效果

## API 参考

### 后端命令

#### `say_hello()`
- **描述**: 返回包含当前时间的问候消息
- **参数**: 无
- **返回值**: `str` - 格式化的问候消息
- **示例**: `"hello,来自python! 当前时间: 2025-09-17 09:51:24"`

### 前端 API

#### `window.__TAURI__.pytauri.pyInvoke(command, args?)`
- **描述**: 调用 Python 后端命令
- **参数**:
  - `command` (string): 命令名称
  - `args` (object, 可选): 命令参数
- **返回值**: `Promise<any>` - 命令执行结果

## 开发指南

### 添加新功能

1. **后端**: 在 `main.py` 中添加新的命令函数
   ```python
   @commands.command()
   async def new_command() -> str:
       return "新的功能"
   ```

2. **前端**: 在 `dist/index.html` 中添加新的调用
   ```javascript
   const result = await window.__TAURI__.pytauri.pyInvoke('new_command');
   ```

### 修改界面

- 编辑 `dist/index.html` 文件
- 修改 CSS 样式或 HTML 结构
- 更新 JavaScript 交互逻辑

### 自定义配置

- 修改 `tauri.conf.json` 调整应用设置
- 更新 `icons/` 目录中的图标文件
- 编辑 `capabilities/default.toml` 配置权限

## 故障排除

### 常见问题

1. **模块导入错误**
   ```bash
   # 重新安装依赖
   uv sync
   ```

2. **打包失败**
   ```bash
   # 清理构建文件
   rmdir /s /q build dist
   # 重新打包
   uv run compile.bat
   ```

3. **应用无法启动**
   - 检查 Python 版本是否符合要求
   - 确认所有依赖已正确安装
   - 查看控制台错误信息

### 调试技巧

1. **启用调试模式**: 修改 `tauri.conf.json` 中的配置
2. **查看日志**: 检查控制台输出或日志文件
3. **逐步测试**: 分别测试前端和后端功能

## 贡献指南

我们欢迎所有形式的贡献！请按照以下步骤：

1. **Fork 项目**
2. **创建功能分支** (`git checkout -b feature/AmazingFeature`)
3. **提交更改** (`git commit -m 'Add some AmazingFeature'`)
4. **推送分支** (`git push origin feature/AmazingFeature`)
5. **创建 Pull Request**

### 开发规范

- 遵循 PEP 8 Python 代码风格
- 使用有意义的变量和函数名
- 添加适当的注释和文档字符串
- 确保代码经过测试

## 版本历史

### v0.1.0 (2025-09-17)
- 🎉 初始版本发布
- ✨ 基本的 Hello World 功能
- 📦 支持 PyInstaller 打包
- 🎨 添加自定义图标

## 许可证

本项目采用 MIT 许可证。详情请参阅 [LICENSE](LICENSE) 文件。

## 致谢

- [Tauri](https://tauri.app/) - 现代的桌面应用框架
- [PyTauri](https://github.com/PyTauri/pytauri) - Python Tauri 绑定
- [PyInstaller](https://pyinstaller.org/) - Python 应用打包工具

## 联系方式

- **问题反馈**: [GitHub Issues](https://github.com/your-username/pytauri-hello/issues)
- **功能请求**: [GitHub Discussions](https://github.com/your-username/pytauri-hello/discussions)
- **邮件联系**: youngsun45@gmail.com

---

⭐ 如果这个项目对你有帮助，请考虑给我们一个 Star！
