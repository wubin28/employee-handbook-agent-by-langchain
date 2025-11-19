#!/bin/bash

# Employee Handbook Agent Setup Script
# 自动化设置脚本，简化安装流程

set -e  # 遇到错误立即退出

echo "============================================================"
echo "🚀 Employee Handbook Agent - 自动安装脚本"
echo "============================================================"
echo ""

# 检查 Python 版本
echo "📋 步骤 1/6: 检查 Python 版本..."
if ! command -v python3 &> /dev/null; then
    echo "❌ 错误: 未找到 python3"
    echo "   请先安装 Python 3.9 或更高版本"
    exit 1
fi

PYTHON_VERSION=$(python3 --version | cut -d' ' -f2)
echo "✅ 找到 Python $PYTHON_VERSION"

# 检查 Python 版本是否 >= 3.9
PYTHON_MAJOR=$(echo $PYTHON_VERSION | cut -d'.' -f1)
PYTHON_MINOR=$(echo $PYTHON_VERSION | cut -d'.' -f2)
if [ "$PYTHON_MAJOR" -lt 3 ] || ([ "$PYTHON_MAJOR" -eq 3 ] && [ "$PYTHON_MINOR" -lt 9 ]); then
    echo "❌ 错误: Python 版本需要 >= 3.9，当前版本: $PYTHON_VERSION"
    exit 1
fi

# 创建虚拟环境
echo ""
echo "📋 步骤 2/6: 创建虚拟环境..."
if [ -d "venv" ]; then
    echo "⚠️  虚拟环境已存在，跳过创建"
else
    python3 -m venv venv
    echo "✅ 虚拟环境创建成功"
fi

# 激活虚拟环境
echo ""
echo "📋 步骤 3/6: 激活虚拟环境..."
source venv/bin/activate
echo "✅ 虚拟环境已激活"

# 升级 pip
echo ""
echo "📋 步骤 4/6: 升级 pip..."
pip install --upgrade pip -q
echo "✅ pip 升级完成"

# 安装依赖
echo ""
echo "📋 步骤 5/6: 安装项目依赖..."
echo "   这可能需要几分钟，请耐心等待..."
pip install -r requirements.txt -q
echo "✅ 依赖安装完成"

# 配置环境变量
echo ""
echo "📋 步骤 6/6: 配置环境变量..."
if [ -f ".env" ]; then
    echo "⚠️  .env 文件已存在，跳过创建"
    echo "   如需重新配置，请手动编辑 .env 文件"
else
    if [ -f "env.example.txt" ]; then
        cp env.example.txt .env
        echo "✅ .env 文件创建成功"
        echo ""
        echo "⚠️  重要: 请编辑 .env 文件并填入你的 API Key"
        echo ""
        echo "   1. 打开 .env 文件: nano .env"
        echo "   2. 填入 DEEPSEEK_API_KEY=你的实际key"
        echo "   3. 保存并退出 (Ctrl+O, Ctrl+X)"
        echo ""
        echo "   获取 DeepSeek API Key: https://platform.deepseek.com/"
    else
        echo "❌ 错误: 未找到 env.example.txt 文件"
        exit 1
    fi
fi

# 检查 PDF 文件
echo ""
echo "📄 检查 PDF 文件..."
if [ -f "jd-employee-handbook.pdf" ]; then
    echo "✅ 找到 PDF 文件: jd-employee-handbook.pdf"
else
    echo "⚠️  未找到 PDF 文件"
    echo "   请将员工手册 PDF 文件放在项目根目录"
    echo "   并命名为: jd-employee-handbook.pdf"
fi

# 完成
echo ""
echo "============================================================"
echo "🎉 安装完成！"
echo "============================================================"
echo ""
echo "📝 后续步骤:"
echo ""
echo "   1. 配置 API Key (如果还没有):"
echo "      nano .env"
echo ""
echo "   2. 确保 PDF 文件存在:"
echo "      ls -lh jd-employee-handbook.pdf"
echo ""
echo "   3. 运行程序:"
echo "      python interactive_agent.py  # 交互式模式（推荐）"
echo "      python employee_handbook_agent.py  # 演示模式"
echo ""
echo "💡 提示: 记得先激活虚拟环境:"
echo "   source venv/bin/activate"
echo ""
echo "============================================================"

