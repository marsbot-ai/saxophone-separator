# 发布到 GitHub

## 步骤 1: 在 GitHub 创建仓库

1. 访问 https://github.com/new
2. 输入仓库名: `saxophone-separator`
3. 选择 Public（公开）或 Private（私有）
4. 不要勾选 "Initialize this repository with a README"（已存在）
5. 点击 "Create repository"

## 步骤 2: 推送代码

```bash
cd saxophone-separator

# 添加远程仓库（替换 yourusername 为你的 GitHub 用户名）
git remote add origin https://github.com/yourusername/saxophone-separator.git

# 推送代码
git branch -M main
git push -u origin main
```

## 步骤 3: 验证

访问 `https://github.com/yourusername/saxophone-separator` 查看代码是否上传成功。

---

## 大内存电脑测试步骤

在你的大内存电脑（建议 16GB+）上：

```bash
# 克隆项目
git clone https://github.com/yourusername/saxophone-separator.git
cd saxophone-separator

# 运行安装脚本
bash install.sh

# 激活环境
source venv/bin/activate

# 测试分离
python cli.py separate your_song.mp3 -o ./output

# 或批量处理
python cli.py batch ./music_folder -o ./output
```

---

## 项目包含的文件

- `sax_separator/` - 核心 Python 包
- `cli.py` - 命令行工具
- `example.py` - 使用示例
- `install.sh` - 自动安装脚本
- `README.md` / `README_CN.md` - 文档
- `QUICKSTART.md` - 快速开始指南
- `requirements.txt` - 依赖列表
- `.github/workflows/ci.yml` - CI/CD 配置
