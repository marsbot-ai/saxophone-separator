# Contributing to Saxophone Separator

首先，感谢你愿意为本项目做出贡献！🎷

## 如何贡献

### 报告 Bug

如果你发现了 bug，请在 GitHub 上提交 issue，并包含以下信息：
- 清晰描述问题
- 复现步骤
- 预期行为 vs 实际行为
- 系统环境 (OS, Python 版本, GPU 信息等)
- 如果有错误信息，请附上完整的错误堆栈

### 提交新功能

如果你有新功能的想法：
1. 先在 issue 中讨论你的想法
2. 等待维护者的反馈
3. 如果被接受，可以开始实现

### 提交代码

1. Fork 本仓库
2. 创建你的特性分支 (`git checkout -b feature/amazing-feature`)
3. 提交你的更改 (`git commit -m 'Add some amazing feature'`)
4. 推送到分支 (`git push origin feature/amazing-feature`)
5. 打开一个 Pull Request

## 开发环境设置

```bash
# 克隆你的 fork
git clone https://github.com/yourusername/saxophone-separator.git
cd saxophone-separator

# 创建虚拟环境
python -m venv venv
source venv/bin/activate

# 安装开发依赖
pip install -r requirements.txt
pip install pytest black flake8

# 安装 pre-commit hooks (可选)
pip install pre-commit
pre-commit install
```

## 代码规范

### Python 代码风格

- 遵循 PEP 8
- 使用 Black 进行代码格式化
- 最大行长度：88 字符 (Black 默认)

```bash
# 格式化代码
black sax_separator/ cli.py

# 检查代码风格
flake8 sax_separator/ cli.py
```

### 文档字符串

- 使用 Google 风格的文档字符串
- 所有公共函数和类必须有文档字符串

```python
def my_function(param1: int, param2: str) -> bool:
    """
    简短描述函数的作用。
    
    详细描述（如果需要）。
    
    Args:
        param1: 第一个参数的描述
        param2: 第二个参数的描述
    
    Returns:
        返回值的描述
    
    Raises:
        ValueError: 何时会抛出此异常
    """
```

### 类型注解

- 鼓励使用类型注解
- 使用 `typing` 模块进行复杂类型

```python
from typing import Dict, List, Optional, Union
from pathlib import Path

def process_files(
    input_files: List[Path],
    output_dir: Path,
    format: str = "wav"
) -> Dict[str, Path]:
    ...
```

## 测试

- 为新功能编写测试
- 确保所有测试通过

```bash
# 运行测试
pytest

# 运行测试并生成覆盖率报告
pytest --cov=sax_separator --cov-report=html
```

## 提交信息规范

- 使用现在时态 ("Add feature" 而非 "Added feature")
- 使用祈使语气 ("Move cursor to..." 而非 "Moves cursor to...")
- 第一行限制在 72 字符以内
- 如果需要详细说明，在标题后空一行再写详细描述

示例：
```
Add support for FLAC output format

- Update audio.py to handle FLAC encoding
- Add tests for FLAC output
- Update README with FLAC examples
```

## 发布流程

1. 更新版本号 (在 `sax_separator/__init__.py`)
2. 更新 CHANGELOG.md
3. 创建 git tag
4. 推送到 GitHub

```bash
# 示例
git tag -a v0.2.0 -m "Release version 0.2.0"
git push origin v0.2.0
```

## 行为准则

### 我们的承诺

为了营造一个开放和友好的环境，我们作为贡献者和维护者承诺：
- 尊重所有参与者
- 接受建设性批评
- 关注对社区最有利的事情
- 对其他社区成员表示同理心

### 不可接受的行为

- 使用性化语言或图像
- 侮辱/贬损评论
- 骚扰行为
- 未经同意的发布他人私人信息

## 需要帮助？

如果你需要帮助或有疑问，可以：
- 在 GitHub 上提交 issue
- 查看现有文档

感谢你的贡献！🙏
