# API Key 安全性改进说明

## 📌 改进概述

为了提高安全性，本项目现在支持**交互式输入 API Key**，无需将敏感信息保存到文件中。

## 🔐 核心改进

### 1. 交互式输入支持

使用 Python 的 `getpass` 模块实现密码式输入：
- ✅ 输入时以星号显示
- ✅ 不回显到终端
- ✅ 不保存到文件
- ✅ 更加安全

### 2. 灵活的配置方式

现在支持三种 API Key 配置方式（优先级从高到低）：

1. **直接传参**（代码调用时）
   ```python
   agent = EmployeeHandbookAgent(
       pdf_path="handbook.pdf",
       deepseek_api_key="sk-xxx"  # 直接传入
   )
   ```

2. **环境变量**（.env 文件）
   ```bash
   # .env 文件
   DEEPSEEK_API_KEY=sk-xxx
   ```

3. **交互式输入**（运行时提示）
   ```
   🔑 请输入你的 DEEPSEEK_API_KEY
      获取地址: https://platform.deepseek.com/
      API Key (输入时会隐藏): ********
   ✅ DEEPSEEK_API_KEY 已接收
   ```

## 📝 代码改动详情

### 1. `employee_handbook_agent.py`

**新增函数**：
```python
def get_api_key_interactive(key_name: str = "DEEPSEEK_API_KEY") -> str:
    """交互式获取 API Key，以星号形式显示输入"""
    print(f"\n🔑 请输入你的 {key_name}")
    api_key = getpass.getpass("   API Key (输入时会隐藏): ").strip()
    if not api_key:
        raise ValueError(f"❌ {key_name} 不能为空")
    return api_key
```

**修改 `__init__` 方法**：
```python
def __init__(
    self,
    pdf_path: str,
    deepseek_api_key: Optional[str] = None,  # 新增参数
    openai_api_key: Optional[str] = None,    # 新增参数
    ...
):
    # 优先级: 参数 > 环境变量 > 交互输入
    self.deepseek_api_key = deepseek_api_key or DEEPSEEK_API_KEY
    if not self.deepseek_api_key:
        self.deepseek_api_key = get_api_key_interactive("DEEPSEEK_API_KEY")
```

### 2. `interactive_agent.py` & `batch_questions.py`

**更新提示信息**：
```python
print("🔧 正在初始化系统...")
print("   （如果没有在 .env 中配置 API Key，将会提示输入）\n")
```

**更新错误处理**：
```python
except ValueError as e:
    print(f"\n❌ 配置错误: {e}")
    print("\n请检查:")
    print("   1. API Key 是否正确输入")
    print("   2. 依赖是否全部安装")
    print("   3. 网络连接是否正常")
    print("\n提示: 你也可以在 .env 文件中预先配置 DEEPSEEK_API_KEY")
```

### 3. `setup.sh`

**环境变量配置改为可选**：
```bash
echo "📋 步骤 6/6: 配置环境变量（可选）..."
if [ -f ".env" ]; then
    echo "✅ 找到 .env 文件"
    echo "   程序运行时将使用该文件中的 API Key"
else
    echo "ℹ️  未找到 .env 文件"
    echo "   这是正常的！程序运行时会提示你输入 API Key"
fi
```

### 4. `test_installation.py`

**环境检查改为可选**：
```python
def test_environment():
    """测试环境配置"""
    env_file = Path(".env")
    if env_file.exists():
        print_status(".env 文件", True, "找到配置文件")
        # 检查配置...
    else:
        print_status(".env 文件", True, "未找到（正常，运行时会提示输入 API Key）")
    
    print("\n💡 提示: API Key 可以:")
    print("   1. 运行时交互输入（推荐，更安全）")
    print("   2. 预先配置在 .env 文件中（避免每次输入）")
    
    return True  # 不再强制要求 .env
```

### 5. 文档更新

**README.md, QUICKSTART.md, PYTHON_VERSION.md** 等文档都已更新，明确说明：
- 推荐使用交互式输入（更安全）
- .env 文件是可选的
- 两种方式的优缺点对比

## 🎯 使用方式对比

### 方式 A: 交互式输入（推荐）

**优点**：
- ✅ 更安全：API Key 不保存到文件
- ✅ 输入隐藏：使用星号显示
- ✅ 无需配置：直接运行即可

**缺点**：
- ⚠️ 每次运行都需要输入

**使用步骤**：
```bash
python interactive_agent.py

# 程序会提示：
# 🔑 请输入你的 DEEPSEEK_API_KEY
#    获取地址: https://platform.deepseek.com/
#    API Key (输入时会隐藏): ********
# ✅ DEEPSEEK_API_KEY 已接收
```

### 方式 B: 预先配置 .env（可选）

**优点**：
- ✅ 方便：只需配置一次
- ✅ 自动加载：无需每次输入

**缺点**：
- ⚠️ 安全性较低：API Key 保存在文件中
- ⚠️ 需要小心：不要将 .env 提交到 Git

**使用步骤**：
```bash
# 1. 创建配置文件
cp env.example.txt .env

# 2. 编辑配置
nano .env
# 填入: DEEPSEEK_API_KEY=sk-xxx

# 3. 运行（自动从 .env 读取）
python interactive_agent.py
```

## 🔒 安全最佳实践

1. **推荐使用交互式输入**
   - 适合临时使用、演示、学习
   - API Key 不会留存

2. **如果使用 .env 文件**
   - 确保 `.gitignore` 包含 `.env`（已配置）
   - 定期轮换 API Key
   - 不要在公开场合分享 .env

3. **在生产环境**
   - 使用环境变量管理
   - 使用密钥管理服务（如 AWS Secrets Manager）
   - 实施最小权限原则

4. **团队协作**
   - 不要在代码中硬编码 API Key
   - 不要将 .env 提交到版本控制
   - 使用 .env.example 提供模板

## 📊 改动总结

| 文件 | 改动类型 | 说明 |
|------|----------|------|
| `employee_handbook_agent.py` | 核心改动 | 添加交互式输入支持 |
| `interactive_agent.py` | 提示更新 | 更新用户提示信息 |
| `batch_questions.py` | 提示更新 | 更新用户提示信息 |
| `setup.sh` | 逻辑调整 | .env 配置改为可选 |
| `test_installation.py` | 检查调整 | 不再强制要求 .env |
| `README.md` | 文档更新 | 添加两种方式说明 |
| `QUICKSTART.md` | 文档更新 | 更新快速入门步骤 |
| `API_KEY_SECURITY.md` | 新增文档 | 本文档 |

## 🚀 快速开始

### 新用户（推荐）

```bash
# 1. 安装依赖
./setup.sh

# 2. 放置 PDF 文件
cp /path/to/handbook.pdf ./jd-employee-handbook.pdf

# 3. 直接运行（会提示输入 API Key）
python interactive_agent.py
```

### 老用户（已有 .env）

无需改动！程序会自动从 .env 文件读取 API Key，保持向后兼容。

## 💡 常见问题

### Q: 我已经有 .env 文件了，还需要改动吗？

**A**: 不需要！程序会自动从 .env 读取，完全向后兼容。

### Q: 我可以混合使用吗？

**A**: 可以！如果某次想用不同的 API Key，只需删除 .env 或清空环境变量，程序会提示输入。

### Q: 输入的 API Key 会被记录吗？

**A**: 不会。使用 `getpass.getpass()` 输入的内容不会显示在终端，也不会被保存。

### Q: 我可以通过命令行参数传入 API Key 吗？

**A**: 目前不支持命令行参数（安全考虑），但可以通过代码直接传参。

### Q: 团队协作时怎么办？

**A**: 
1. 提交 `env.example.txt` 到 Git
2. 不要提交 `.env`（已在 .gitignore 中）
3. 团队成员各自配置自己的 .env
4. 或者每次运行时输入（更安全）

## 📝 总结

通过这次改进，我们实现了：

1. ✅ 更安全的 API Key 管理
2. ✅ 灵活的配置方式
3. ✅ 向后兼容
4. ✅ 用户友好的体验

**推荐做法**：新用户直接使用交互式输入，老用户可以继续使用 .env 文件。

---

**安全提示**：无论使用哪种方式，都不要将 API Key 分享给他人或提交到公开仓库！

