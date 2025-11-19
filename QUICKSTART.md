# 🚀 快速入门指南

这是一份超简化的运行指南，帮助你在 5 分钟内运行起来。

> ⚠️ **重要**：本项目需要 Python 3.12（不支持 3.13+）

## 第一次使用（完整步骤）

### 0. 确认 Python 3.12 已安装

```bash
# 检查是否安装了 Python 3.12
python3.12 --version

# 如果没有安装，使用 Homebrew 安装
brew install python@3.12
```

### 1. 打开 iTerm2，进入项目目录

```bash
cd /Users/binwu/OOR-local/katas/employee-handbook-agent-by-langchain
```

### 2. 创建并激活虚拟环境（使用 Python 3.12）

```bash
python3.12 -m venv venv
source venv/bin/activate
```

> 💡 激活成功后，终端提示符前面会显示 `(venv)`

### 3. 安装所有依赖

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

> ⏱️ 这一步需要 2-5 分钟，请耐心等待

### 4. 准备 API Key

从 https://platform.deepseek.com/ 获取 DeepSeek API Key。

**两种使用方式：**

**方式 A: 运行时输入（推荐）**
- 直接运行程序
- 会自动提示输入 API Key
- 输入时会以星号隐藏显示
- 更安全，不保存到文件

**方式 B: 预先配置（可选）**
```bash
# 如果想避免每次输入，可以预先配置
cp env.example.txt .env
nano .env
# 填入: DEEPSEEK_API_KEY=sk-xxxxxxxxxxxxxxxx
```

### 5. 准备 PDF 文件

将你的员工手册 PDF 文件复制到项目根目录，并命名为 `jd-employee-handbook.pdf`

```bash
# 如果 PDF 在其他位置
cp /path/to/your/handbook.pdf ./jd-employee-handbook.pdf
```

### 6. 运行程序

**交互式模式（推荐）：**

```bash
python interactive_agent.py
```

程序会提示输入 API Key（输入时会隐藏显示）：
```
🔑 请输入你的 DEEPSEEK_API_KEY
   获取地址: https://platform.deepseek.com/
   API Key (输入时会隐藏): ********
✅ DEEPSEEK_API_KEY 已接收
```

然后就可以开始提问了！

**演示模式：**

```bash
python employee_handbook_agent.py
```

## 第二次及以后使用

如果你已经完成了上述设置，以后只需要：

```bash
# 1. 进入项目目录
cd /Users/binwu/OOR-local/katas/employee-handbook-agent-by-langchain

# 2. 激活虚拟环境
source venv/bin/activate

# 3. 运行程序
python interactive_agent.py
```

就这么简单！

## 示例对话

```
🤖 员工手册智能问答系统 (LangChain)
======================================================================

📚 基于员工手册回答您关于公司政策的问题

💡 使用提示:
   - 直接输入问题，系统会自动检索相关内容并回答
   - 输入 'quit', 'exit', 'q' 或 '退出' 来结束程序
   - 按 Ctrl+C 也可以退出

======================================================================

🔑 请输入你的 DEEPSEEK_API_KEY
   获取地址: https://platform.deepseek.com/
   API Key (输入时会隐藏): ********
✅ DEEPSEEK_API_KEY 已接收

✅ 系统就绪！

📝 示例问题:
   1. 公司的年假政策是什么？
   2. 员工病假如何申请？
   3. 试用期多长时间？
   4. 公司有哪些福利？
   5. 加班如何计算？

❓ 请输入您的问题: 公司的年假政策是什么？

============================================================
❓ Question: 公司的年假政策是什么？
============================================================

💬 Answer:

根据员工手册第5页的规定，公司年假政策如下：

1. 工作满1年的员工享有5天带薪年假
2. 工作满3年的员工享有10天带薪年假
3. 工作满5年的员工享有15天带薪年假
4. 年假需要提前2周申请
5. 当年未使用的年假不可结转至下一年

来源：[Page 5]

❓ 请输入您的问题: 
```

## 常见问题

### Q: 如何退出虚拟环境？

```bash
deactivate
```

### Q: 如何更新 PDF 文件？

```bash
# 1. 替换 PDF 文件
cp /path/to/new-handbook.pdf ./jd-employee-handbook.pdf

# 2. 删除旧的向量索引
rm -rf tmp/lancedb

# 3. 重新运行
python interactive_agent.py
```

### Q: 首次运行很慢？

首次运行需要：
- 下载 FastEmbed 模型（约 100MB）
- 解析 PDF 并创建向量索引

这是正常的。第二次运行会快很多！

### Q: 如何查看更多示例问题？

查看 `batch_questions.py` 文件中的 `QUESTIONS` 列表。

### Q: 遇到错误怎么办？

1. **检查 Python 版本**：`python3.12 --version`（必须是 3.12）
   - 如果没有 Python 3.12：`brew install python@3.12`
   - 如果当前虚拟环境是 3.13+：删除重建 `rm -rf venv && python3.12 -m venv venv`
2. 检查虚拟环境是否激活（提示符显示 `(venv)`）
3. 检查 `.env` 文件中的 API Key 是否正确
4. 检查 PDF 文件是否存在且可读
5. 尝试重新安装依赖：`pip install -r requirements.txt --force-reinstall`

---

**就是这么简单！开始使用吧！🎉**

