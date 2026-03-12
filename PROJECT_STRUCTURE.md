# 项目结构

```
saxophone-separator/
├── sax_separator/           # 核心包
│   ├── __init__.py          # 包初始化
│   ├── separator.py         # 核心分离器类
│   └── audio.py             # 音频处理工具
├── tests/                   # 测试目录
│   └── __init__.py
├── .github/                 # GitHub 配置
│   └── workflows/
│       └── ci.yml           # CI/CD 工作流
├── cli.py                   # 命令行入口
├── example.py               # 使用示例
├── install.sh               # 安装脚本
├── setup.py                 # Python 包配置
├── requirements.txt         # 依赖列表
├── README.md                # 英文文档
├── README_CN.md             # 中文文档
├── LICENSE                  # MIT 许可证
└── .gitignore               # Git 忽略规则
```

## 核心模块说明

### `sax_separator/separator.py`
主要的 `SaxophoneSeparator` 类，提供:
- 模型加载和管理
- 单文件分离
- 批量处理
- 自定义参数设置

### `sax_separator/audio.py`
音频处理工具:
- 加载各种格式的音频
- 保存分离结果
- 预处理/后处理
- 音频信息获取

### `cli.py`
命令行界面，支持:
- `separate` - 单文件分离
- `batch` - 批量处理
- `models` - 列出可用模型
- `info` - 显示音频信息

## 工作流程

```
输入音频文件
    ↓
[音频加载] (sax_separator/audio.py)
    ↓
[预处理] (重采样、格式转换)
    ↓
[分离模型] (Demucs)
    ├─→ Drums (鼓)
    ├─→ Bass (贝斯)
    ├─→ Vocals (人声)
    └─→ Other (其他乐器，包括萨克斯风)
    ↓
[后处理]
    ├─→ 提取萨克斯风 (从 Other 音轨)
    └─→ 合并伴奏 (除萨克斯风外的所有音轨)
    ↓
输出文件 (WAV/MP3/FLAC)
```
