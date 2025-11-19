"""
安装测试脚本

运行此脚本来验证所有依赖是否正确安装

使用方式：
    python test_installation.py
"""

import sys
import os
from pathlib import Path


def print_header(text):
    """打印标题"""
    print("\n" + "=" * 60)
    print(f"🧪 {text}")
    print("=" * 60)


def print_status(item, status, message=""):
    """打印状态"""
    symbol = "✅" if status else "❌"
    status_text = "成功" if status else "失败"
    print(f"{symbol} {item}: {status_text}")
    if message:
        print(f"   {message}")


def test_python_version():
    """测试 Python 版本"""
    print_header("检查 Python 版本")
    version = sys.version_info
    version_str = f"{version.major}.{version.minor}.{version.micro}"
    
    # 检查是否是 Python 3.12
    if version.major == 3 and version.minor == 12:
        print_status("Python 版本", True, f"当前版本: {version_str} ✓")
        return True
    elif version.major == 3 and version.minor >= 13:
        print_status("Python 版本", False, 
                    f"当前: {version_str}，需要 3.12\n   Python 3.13+ 不兼容某些依赖包（如 fastembed）\n   请使用 Python 3.12 重新创建虚拟环境: python3.12 -m venv venv")
        return False
    elif version.major >= 3 and version.minor >= 9:
        print_status("Python 版本", False, 
                    f"当前: {version_str}，推荐 3.12\n   虽然 >= 3.9 理论上可用，但推荐使用 3.12 以确保兼容性")
        return False
    else:
        print_status("Python 版本", False, f"需要 3.12，当前: {version_str}")
        return False


def test_imports():
    """测试关键模块导入"""
    print_header("检查关键模块")
    
    modules = {
        "langchain": "LangChain 核心库",
        "langchain_community": "LangChain 社区库",
        "langchain_openai": "LangChain OpenAI 集成",
        "lancedb": "LanceDB 向量数据库",
        "pypdf": "PDF 处理库",
        "fastembed": "FastEmbed 嵌入模型",
        "dotenv": "环境变量管理",
    }
    
    results = []
    for module, description in modules.items():
        try:
            __import__(module)
            print_status(description, True, f"模块: {module}")
            results.append(True)
        except ImportError as e:
            print_status(description, False, f"模块: {module} - {e}")
            results.append(False)
    
    return all(results)


def test_langchain_components():
    """测试 LangChain 组件"""
    print_header("检查 LangChain 组件")
    
    components = []
    
    # Test document loaders
    try:
        from langchain_community.document_loaders import PyPDFLoader
        print_status("PDF 文档加载器", True, "PyPDFLoader")
        components.append(True)
    except Exception as e:
        print_status("PDF 文档加载器", False, str(e))
        components.append(False)
    
    # Test vector stores
    try:
        from langchain_community.vectorstores import LanceDB
        print_status("向量存储", True, "LanceDB")
        components.append(True)
    except Exception as e:
        print_status("向量存储", False, str(e))
        components.append(False)
    
    # Test embeddings
    try:
        from langchain_community.embeddings import FastEmbedEmbeddings
        print_status("嵌入模型", True, "FastEmbedEmbeddings")
        components.append(True)
    except Exception as e:
        print_status("嵌入模型", False, str(e))
        components.append(False)
    
    # Test LLM
    try:
        from langchain_openai import ChatOpenAI
        print_status("语言模型", True, "ChatOpenAI")
        components.append(True)
    except Exception as e:
        print_status("语言模型", False, str(e))
        components.append(False)
    
    # Test text splitters
    try:
        from langchain_text_splitters import RecursiveCharacterTextSplitter
        print_status("文本分割器", True, "RecursiveCharacterTextSplitter")
        components.append(True)
    except Exception as e:
        print_status("文本分割器", False, str(e))
        components.append(False)
    
    return all(components)


def test_environment():
    """测试环境配置"""
    print_header("检查环境配置")
    
    # Check .env file (optional)
    env_file = Path(".env")
    if env_file.exists():
        print_status(".env 文件", True, "找到配置文件")
        
        # Load .env
        from dotenv import load_dotenv
        load_dotenv()
        
        # Check API keys
        deepseek_key = os.getenv("DEEPSEEK_API_KEY")
        if deepseek_key and deepseek_key != "your_deepseek_api_key_here":
            print_status("DEEPSEEK_API_KEY", True, "已在 .env 中配置")
        else:
            print_status("DEEPSEEK_API_KEY", False, ".env 文件存在但未正确配置")
    else:
        print_status(".env 文件", True, "未找到（正常，运行时会提示输入 API Key）")
    
    print("\n💡 提示: API Key 可以:")
    print("   1. 运行时交互输入（推荐，更安全）")
    print("   2. 预先配置在 .env 文件中（避免每次输入）")
    
    return True


def test_pdf_file():
    """测试 PDF 文件"""
    print_header("检查 PDF 文件")
    
    pdf_path = Path("jd-employee-handbook.pdf")
    if pdf_path.exists():
        size = pdf_path.stat().st_size
        size_mb = size / (1024 * 1024)
        print_status("PDF 文件", True, f"文件大小: {size_mb:.2f} MB")
        return True
    else:
        print_status("PDF 文件", False, "未找到 jd-employee-handbook.pdf")
        return False


def test_main_script():
    """测试主脚本"""
    print_header("检查主脚本")
    
    scripts = {
        "employee_handbook_agent.py": "核心应用",
        "interactive_agent.py": "交互式问答",
        "batch_questions.py": "批量测试",
    }
    
    results = []
    for script, description in scripts.items():
        if Path(script).exists():
            print_status(description, True, script)
            results.append(True)
        else:
            print_status(description, False, f"未找到 {script}")
            results.append(False)
    
    return all(results)


def main():
    """主函数"""
    print("=" * 60)
    print("🔍 Employee Handbook Agent - 安装测试")
    print("=" * 60)
    
    tests = [
        ("Python 版本", test_python_version),
        ("核心模块", test_imports),
        ("LangChain 组件", test_langchain_components),
        ("环境配置", test_environment),
        ("PDF 文件", test_pdf_file),
        ("主脚本", test_main_script),
    ]
    
    results = []
    for name, test_func in tests:
        try:
            result = test_func()
            results.append((name, result))
        except Exception as e:
            print(f"\n❌ 测试 '{name}' 时发生错误: {e}")
            results.append((name, False))
    
    # 总结
    print("\n" + "=" * 60)
    print("📊 测试总结")
    print("=" * 60)
    
    passed = sum(1 for _, result in results if result)
    total = len(results)
    
    for name, result in results:
        status = "✅ 通过" if result else "❌ 失败"
        print(f"{status} - {name}")
    
    print("\n" + "-" * 60)
    print(f"总计: {passed}/{total} 项测试通过")
    print("-" * 60)
    
    if passed == total:
        print("\n🎉 所有测试通过！系统已准备就绪。")
        print("\n💡 现在可以运行:")
        print("   python interactive_agent.py")
        return 0
    else:
        print("\n⚠️  部分测试失败，请根据上述信息修复问题。")
        print("\n💡 常见解决方案:")
        print("   1. 重新安装依赖: pip install -r requirements.txt")
        print("   2. 配置 API Key: nano .env")
        print("   3. 准备 PDF 文件: cp /path/to/handbook.pdf ./jd-employee-handbook.pdf")
        return 1


if __name__ == "__main__":
    sys.exit(main())

