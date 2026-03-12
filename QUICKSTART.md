# 快速开始指南

## 5 分钟上手

### 1. 安装

```bash
# 克隆项目
git clone https://github.com/yourusername/saxophone-separator.git
cd saxophone-separator

# 运行安装脚本
bash install.sh

# 激活环境
source venv/bin/activate
```

### 2. 基本使用

```bash
# 分离单个文件
python cli.py separate your_music.mp3

# 输出在 ./output 目录
```

### 3. 查看帮助

```bash
# 主帮助
python cli.py --help

# 分离命令帮助
python cli.py separate --help
```

## 常见命令

```bash
# 使用不同模型
python cli.py separate song.mp3 --model htdemucs_ft

# 批量处理
python cli.py batch ./music_folder -o ./output

# 只提取萨克斯风
python cli.py separate song.mp3 --sax-only

# 输出为 MP3
python cli.py separate song.mp3 -f mp3
```

## Python 代码示例

```python
from sax_separator import SaxophoneSeparator

# 初始化
sep = SaxophoneSeparator()

# 分离文件
results = sep.separate_file('input.mp3', './output')

# 结果包含：
# - saxophone.wav (萨克斯风)
# - accompaniment.wav (伴奏)
# - drums.wav, bass.wav, vocals.wav, other.wav (各音轨)
```

## 需要 MP3 测试？

项目已准备好测试！当你有 MP3 文件时，直接运行：

```bash
python cli.py separate your_file.mp3
```

输出文件会在 `./output` 目录中生成。
