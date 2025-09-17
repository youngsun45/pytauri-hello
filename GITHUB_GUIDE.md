# GitHub 项目提交指南

## 准备工作

### 1. 安装 Git
如果还没有安装 Git，请先下载安装：
- 下载地址：https://git-scm.com/download/win
- 安装时选择默认选项即可

### 2. 配置 Git 用户信息
打开命令行工具（PowerShell 或 CMD），运行：
```bash
git config --global user.name "你的名字"
git config --global user.email "你的邮箱"
```

### 3. 创建 GitHub 账户
- 访问 https://github.com
- 点击 "Sign up" 创建新账户
- 完成邮箱验证

## 项目提交步骤

### 步骤 1：初始化本地 Git 仓库
在项目根目录（d:\project\py\pytauri-hello02）打开命令行，运行：
```bash
git init
```

### 步骤 2：创建 .gitignore 文件
项目已经有一个 .gitignore 文件，但你可以检查内容是否包含：
```
# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
build/
develop-eggs/
dist/
downloads/
eggs/
.eggs/
lib/
lib64/
parts/
sdist/
var/
wheels/
*.egg-info/
.installed.cfg
*.egg
MANIFEST

# Virtual environments
.venv
venv/
ENV/
env/

# IDE
.vscode/
.idea/
*.swp
*.swo

# OS
.DS_Store
Thumbs.db

# PyInstaller
*.manifest
*.spec

# Tauri
target/
```

### 步骤 3：添加文件到 Git
```bash
git add .
```

### 步骤 4：提交更改
```bash
git commit -m "Initial commit: PyTauri hello world application"
```

### 步骤 5：在 GitHub 创建新仓库
1. 登录 GitHub
2. 点击右上角的 "+" 号，选择 "New repository"
3. 填写仓库信息：
   - Repository name: `pytauri-hello02` (或你喜欢的名称)
   - Description: `A simple PyTauri hello world application`
   - 选择 Public（公开）或 Private（私有）
   - 不要勾选 "Add a README file"（因为我们已经有了）
4. 点击 "Create repository"

### 步骤 6：连接本地仓库到 GitHub
GitHub 会显示仓库地址，选择 HTTPS 地址，类似：
```
https://github.com/你的用户名/pytauri-hello02.git
```

在命令行中运行：
```bash
git remote add origin https://github.com/你的用户名/pytauri-hello02.git
```

### 步骤 7：推送代码到 GitHub
```bash
git branch -M main
git push -u origin main
```

系统会提示输入 GitHub 用户名和密码（或个人访问令牌）。

## 验证提交

1. 刷新你的 GitHub 仓库页面
2. 应该能看到所有项目文件
3. 可以查看 README.md、代码文件等

## 后续维护

### 更新代码
```bash
git add .
git commit -m "描述你的更改"
git push
```

### 克隆项目到其他电脑
```bash
git clone https://github.com/你的用户名/pytauri-hello02.git
```

## 常见问题

### 1. 认证失败
如果遇到认证问题，建议使用 GitHub Personal Access Token：
1. GitHub 设置 -> Developer settings -> Personal access tokens
2. 生成新令牌，选择 `repo` 权限
3. 使用令牌作为密码

### 2. 端口问题
如果公司网络限制 443 端口，可以尝试使用 SSH：
```bash
git remote set-url origin git@github.com:你的用户名/pytauri-hello02.git
```

### 3. 大文件推送
如果项目包含大文件，考虑使用 Git LFS。

## 完成！

恭喜！你的项目现在已经成功提交到 GitHub 了。你可以：
- 分享仓库链接给他人
- 在 README 中添加更多项目说明
- 使用 GitHub Issues 进行问题跟踪
- 使用 GitHub Actions 进行 CI/CD
