"""
交互式员工手册问答系统

使用方式：
    python interactive_agent.py

功能：
- 持续问答，无需重启
- 自动从员工手册检索相关内容
- 支持中文问答
- 输入 'quit', 'exit', 'q' 或 '退出' 来结束
"""

import sys
from employee_handbook_agent import EmployeeHandbookAgent


def print_welcome():
    """打印欢迎信息"""
    print("=" * 70)
    print("🤖 员工手册智能问答系统 (LangChain)")
    print("=" * 70)
    print()
    print("📚 基于员工手册回答您关于公司政策的问题")
    print()
    print("💡 使用提示:")
    print("   - 直接输入问题，系统会自动检索相关内容并回答")
    print("   - 输入 'quit', 'exit', 'q' 或 '退出' 来结束程序")
    print("   - 按 Ctrl+C 也可以退出")
    print()
    print("=" * 70)
    print()


def print_example_questions():
    """打印示例问题"""
    print("📝 示例问题:")
    print("   1. 公司的年假政策是什么？")
    print("   2. 员工病假如何申请？")
    print("   3. 试用期多长时间？")
    print("   4. 公司有哪些福利？")
    print("   5. 加班如何计算？")
    print()


def main():
    """主函数"""
    
    # 配置
    PDF_PATH = "./jd-employee-handbook.pdf"
    VECTOR_DB_PATH = "./tmp/lancedb"
    
    # 打印欢迎信息
    print_welcome()
    
    try:
        # 初始化 agent（会自动提示输入 API Key）
        print("🔧 正在初始化系统...")
        print("   （如果没有在 .env 中配置 API Key，将会提示输入）\n")
        agent = EmployeeHandbookAgent(
            pdf_path=PDF_PATH,
            vector_db_path=VECTOR_DB_PATH,
            use_fastembed=True,
        )
        
        # 加载 PDF 和索引
        print("📚 正在加载员工手册...")
        agent.load_and_index_pdf()
        
        print()
        print("✅ 系统就绪！")
        print()
        
        # 显示示例问题
        print_example_questions()
        
        # 交互式问答循环
        while True:
            try:
                # 获取用户输入
                question = input("❓ 请输入您的问题: ").strip()
                
                # 检查退出命令
                if question.lower() in ['quit', 'exit', 'q', '退出', 'bye']:
                    print("\n👋 谢谢使用，再见！\n")
                    break
                
                # 跳过空输入
                if not question:
                    continue
                
                # 回答问题
                print()  # 空行美化输出
                agent.ask(question, stream=True)
                print()  # 空行分隔
                
            except KeyboardInterrupt:
                print("\n\n👋 检测到 Ctrl+C，正在退出...\n")
                break
            except EOFError:
                print("\n\n👋 检测到 EOF，正在退出...\n")
                break
                
    except FileNotFoundError as e:
        print(f"\n❌ 错误: {e}")
        print("\n请确保:")
        print(f"   1. PDF 文件存在: {PDF_PATH}")
        print("   2. 文件名称正确")
        print()
        sys.exit(1)
        
    except ValueError as e:
        print(f"\n❌ 配置错误: {e}")
        print("\n请检查:")
        print("   1. API Key 是否正确输入")
        print("   2. 依赖是否全部安装 (pip install -r requirements.txt)")
        print("   3. 网络连接是否正常")
        print("\n提示: 你也可以在 .env 文件中预先配置 DEEPSEEK_API_KEY")
        print()
        sys.exit(1)
        
    except Exception as e:
        print(f"\n❌ 发生错误: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()

