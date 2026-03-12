# 🎷 萨克斯风分离器

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/)
[![PyTorch](https://img.shields.io/badge/PyTorch-2.0+-red.svg)](https://pytorch.org/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

基于深度学习的萨克斯风音频分离工具。从混合音乐录音中提取纯净的萨克斯风音轨和伴奏。

本项目基于 [Demucs](https://github.com/facebookresearch/demucs) 等最先进的音源分离模型构建。

## ✨ 特性

- 🎵 从混合音频中分离萨克斯风和伴奏
- 🚀 支持多种分离模型 (Demucs v4)
- 🎯 批量处理多个文件
- 🎛️ 命令行界面和 Python API
- 💾 多种输出格式 (WAV, MP3, FLAC)
- ⚡ GPU 加速支持 (CUDA, Apple Silicon MPS)

## 📦 安装

### 系统要求

- Python 3.8 或更高版本
- PyTorch 2.0+
- CUDA (可选，用于 GPU 加速)

### 从源码安装

```bash
# 克隆仓库
git clone https://github.com/yourusername/saxophone-separator.git
cd saxophone-separator

# 创建虚拟环境
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# 安装依赖
pip install -r requirements.txt
```

### GPU 支持

NVIDIA GPU 加速:
```bash
pip install torch torchaudio --index-url https://download.pytorch.org/whl/cu118
```

Apple Silicon (M1/M2/M3):
```bash
pip install torch torchaudio
```

## 🚀 快速开始

### 命令行使用

```bash
# 分离单个文件
python cli.py separate input.mp3 -o ./output

# 指定输出格式
python cli.py separate input.mp3 -o ./output -f mp3

# 使用特定模型
python cli.py separate input.mp3 --model htdemucs_ft

# 批量处理目录
python cli.py batch ./music_folder -o ./output -f wav

# 只提取萨克斯风音轨
python cli.py separate input.mp3 --sax-only

# 显示音频文件信息
python cli.py info input.mp3
```

### Python API

```python
from sax_separator import SaxophoneSeparator

# 初始化分离器
separator = SaxophoneSeparator(model_name='htdemucs_ft')

# 分离文件
results = separator.separate_file(
    input_path='input.mp3',
    output_dir='./output',
    output_format='wav'
)

# 输出文件包括:
# - drums.wav (鼓)
# - bass.wav (贝斯)
# - vocals.wav (人声)
# - other.wav (其他乐器，包含萨克斯风)
# - saxophone.wav (提取的萨克斯风)
# - accompaniment.wav (除萨克斯风外的伴奏)
```

### 直接处理音频数组

```python
import numpy as np
from sax_separator import SaxophoneSeparator
from sax_separator.audio import load_audio, save_audio

# 加载音频
audio, sr = load_audio('input.mp3', sr=44100)

# 初始化并分离
separator = SaxophoneSeparator()
stems = separator.separate(audio, sr=sr)

# stems 是一个字典，包含: drums, bass, vocals, other
saxophone = stems['other']  # 萨克斯风通常在 'other' 音轨中

# 保存结果
save_audio('saxophone.wav', saxophone, sr=44100)
```

## 🎛️ 可用模型

| 模型 | 描述 | 质量 | 速度 |
|------|------|------|------|
| `htdemucs` | Demucs v4 基础版 | 良好 | 快 |
| `htdemucs_ft` | Demucs v4 微调版 | 最佳 | 慢 |
| `htdemucs_6s` | Demucs v4 6音轨版 | 良好 | 中等 |

**推荐**: 追求最佳质量用 `htdemucs_ft`，追求速度用 `htdemucs`。

## 📁 输出结构

```
output/
├── input_drums.wav          # 鼓音轨
├── input_bass.wav           # 贝斯音轨
├── input_vocals.wav         # 人声音轨
├── input_other.wav          # 其他乐器（含萨克斯风）
├── input_saxophone.wav      # 提取的萨克斯风
└── input_accompaniment.wav  # 除萨克斯风外的伴奏
```

## 🔧 高级用法

### 内存高效处理

对于长音频文件，可以分段处理:

```python
separator = SaxophoneSeparator(
    model_name='htdemucs_ft',
    segment_length=10  # 处理10秒片段
)
```

### 自定义设备选择

```python
# 强制使用 CPU
separator = SaxophoneSeparator(device='cpu')

# 使用 Apple Silicon MPS
separator = SaxophoneSeparator(device='mps')
```

### 批量处理

```python
from pathlib import Path

separator = SaxophoneSeparator()
input_files = list(Path('./music').glob('*.mp3'))

results = separator.separate_batch(
    input_files,
    output_dir='./output',
    output_format='mp3'
)
```

## ⚙️ 系统要求

### 最低配置
- CPU: 现代 x86_64 处理器
- 内存: 8 GB
- 存储: 2 GB 可用空间

### 推荐配置
- CPU: 多核处理器
- GPU: NVIDIA GPU 8GB+ 显存 (或 Apple Silicon)
- 内存: 16 GB
- 存储: 5 GB 可用空间

## 🐛 故障排除

### 内存不足

处理长音频时如果遇到 OOM 错误:
```bash
python cli.py separate long_file.mp3 --segment 10
```

### 处理速度慢

使用更快的模型:
```bash
python cli.py separate input.mp3 --model htdemucs
```

### 音频格式问题

安装 ffmpeg 获得更好的格式支持:
```bash
# Ubuntu/Debian
sudo apt-get install ffmpeg

# macOS
brew install ffmpeg

# Windows
# 从 https://ffmpeg.org/download.html 下载
```

## 🤝 贡献

欢迎贡献！请提交 Pull Request。

1. Fork 本仓库
2. 创建特性分支 (`git checkout -b feature/amazing-feature`)
3. 提交更改 (`git commit -m 'Add some amazing feature'`)
4. 推送到分支 (`git push origin feature/amazing-feature`)
5. 打开 Pull Request

## 📄 许可证

本项目使用 MIT 许可证 - 查看 [LICENSE](LICENSE) 文件了解详情。

## 🙏 致谢

- [Demucs](https://github.com/facebookresearch/demucs) - Facebook Research 的分离模型
- [Librosa](https://librosa.org/) - 音频处理库
- [PyTorch](https://pytorch.org/) - 深度学习框架

## 📧 联系方式

如有问题或建议，请在 GitHub 上提交 issue。

---

用 ❤️ 为萨克斯风爱好者制作 🎷
