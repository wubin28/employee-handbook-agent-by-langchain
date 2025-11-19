# Python 版本说明

## ⚠️ 重要：必须使用 Python 3.12

本项目**必须**使用 Python 3.12，不支持 Python 3.13+。

## 为什么必须用 3.12？

### 依赖包兼容性问题

为了确保最佳稳定性，我们使用经过充分测试的版本组合：

- **fastembed 0.5.0**: PyPI 上可用的最低稳定版本
  - 0.4.x 系列已从 PyPI 移除
  - 0.5.0 支持 Python 3.8 - 3.12
  - API 稳定，与 LangChain 集成良好

- **其他依赖**: 所有包都经过 Python 3.12 的充分测试

### 稳定性考虑

- Python 3.12 是当前最稳定的版本
- 所有依赖包都经过充分测试
- 避免潜在的兼容性问题

## 如何安装 Python 3.12

### macOS (推荐使用 Homebrew)

```bash
# 安装 Python 3.12
brew install python@3.12

# 验证安装
python3.12 --version
# 应该显示: Python 3.12.x

# 检查 pip
python3.12 -m pip --version
```

### 使用官方安装包

1. 访问 [Python 官网](https://www.python.org/downloads/)
2. 下载 Python 3.12.x 的 macOS 安装包
3. 运行安装程序
4. 验证安装

## 如何使用 Python 3.12

### 创建虚拟环境

```bash
# 使用 python3.12 命令明确指定版本
python3.12 -m venv venv

# 激活虚拟环境
source venv/bin/activate

# 验证虚拟环境中的 Python 版本
python --version
# 应该显示: Python 3.12.x
```

### 如果已经创建了 3.13 的虚拟环境

```bash
# 1. 删除旧的虚拟环境
rm -rf venv

# 2. 使用 Python 3.12 重新创建
python3.12 -m venv venv

# 3. 激活并安装依赖
source venv/bin/activate
pip install -r requirements.txt
```

## 自动安装脚本的处理

我们的 `setup.sh` 脚本会自动检查 Python 版本：

1. **优先查找 python3.12 命令**
   - 如果找到，直接使用

2. **检查 python3 命令的版本**
   - 如果是 3.12，可以使用
   - 如果不是 3.12，报错并提示安装

3. **如果找不到合适的版本**
   - 显示安装说明
   - 退出脚本

## 版本检测

运行 `test_installation.py` 会检测你的 Python 版本：

```bash
python test_installation.py
```

输出示例：

```
============================================================
🧪 检查 Python 版本
============================================================
✅ Python 版本: 成功
   当前版本: 3.12.5 ✓
```

如果版本不对：

```
============================================================
🧪 检查 Python 版本
============================================================
❌ Python 版本: 失败
   当前: 3.13.5，需要 3.12
   Python 3.13+ 不兼容某些依赖包（如 fastembed）
   请使用 Python 3.12 重新创建虚拟环境: python3.12 -m venv venv
```

## 常见问题

### Q: 我的系统默认是 Python 3.13，怎么办？

**A**: 同时安装 Python 3.12，使用 `python3.12` 命令：

```bash
# 安装 Python 3.12（不会影响系统默认版本）
brew install python@3.12

# 创建虚拟环境时指定 3.12
python3.12 -m venv venv
```

### Q: 为什么不升级依赖包到支持 3.13 的版本？

**A**: 
1. 新版本可能有 API 变化，需要大量测试
2. 保持依赖版本稳定，确保项目可靠运行
3. Python 3.12 已经足够新，性能和功能都很好

### Q: Python 3.11 或更早版本可以吗？

**A**: 
- Python 3.11 理论上可以，但未经充分测试
- Python 3.10 及以下不推荐
- **强烈推荐使用 Python 3.12** 以获得最佳体验

### Q: 将来会支持 Python 3.13 吗？

**A**: 
- 当所有依赖包稳定支持 3.13 后，会考虑升级
- 目前（2025年11月）时机尚不成熟
- 会在项目文档中更新支持情况

## 依赖包版本说明

当前项目使用的关键依赖及其 Python 版本要求：

| 包名 | 版本 | Python 要求 |
|------|------|------------|
| langchain | 0.3.15 | >= 3.8 |
| langchain-community | 0.3.15 | >= 3.8 |
| langchain-core | 0.3.32 | >= 3.8 |
| langchain-openai | 0.3.35 | >= 3.8 |
| lancedb | 0.17.0 | >= 3.8 |
| **fastembed** | **0.5.0** | **3.8+** ✓ |
| pypdf | 5.1.0 | >= 3.8 |

**关键点**: 使用 fastembed 0.5.0（PyPI 上可用的最低版本，0.4.x 系列已下架）。

## 总结

✅ **使用 Python 3.12**  
❌ **不要使用 Python 3.13+**  
⚠️ **不推荐 Python 3.11 及以下**

遵循这个版本要求，可以确保：
- 所有依赖正常安装
- 项目稳定运行
- 避免版本冲突问题

---

**开始使用**：
```bash
# 确保使用 Python 3.12
python3.12 --version

# 运行自动安装脚本
./setup.sh

# 或手动安装
python3.12 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

