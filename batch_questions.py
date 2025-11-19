"""
批量问题测试脚本

用于测试多个预设问题，评估系统性能和答案质量

使用方式：
    python batch_questions.py
"""

from employee_handbook_agent import EmployeeHandbookAgent


# 预设问题列表
QUESTIONS = [
    "公司的年假政策是什么？",
    "员工试用期多长时间？",
    "病假如何申请和计算？",
    "公司提供哪些福利？",
    "加班费如何计算？",
    "节假日有哪些规定？",
    "员工离职需要提前多久通知？",
    "培训和发展机会有哪些？",
]


def main():
    """主函数"""
    
    # 配置
    PDF_PATH = "./jd-employee-handbook.pdf"
    VECTOR_DB_PATH = "./tmp/lancedb"
    
    print("=" * 70)
    print("🧪 批量问题测试系统")
    print("=" * 70)
    print(f"\n📋 将测试 {len(QUESTIONS)} 个问题\n")
    
    try:
        # 初始化 agent（会自动提示输入 API Key）
        print("🔧 正在初始化系统...")
        print("   （如果没有在 .env 中配置 API Key，将会提示输入）\n")
        agent = EmployeeHandbookAgent(
            pdf_path=PDF_PATH,
            vector_db_path=VECTOR_DB_PATH,
            use_fastembed=True,
        )
        
        # 加载索引
        print("📚 正在加载员工手册...")
        agent.load_and_index_pdf()
        
        print("\n" + "=" * 70)
        print("🚀 开始测试...")
        print("=" * 70)
        
        # 逐个测试问题
        for i, question in enumerate(QUESTIONS, 1):
            print(f"\n{'=' * 70}")
            print(f"问题 {i}/{len(QUESTIONS)}")
            print(f"{'=' * 70}")
            
            # 询问问题（不使用流式输出，更适合批量测试）
            agent.ask(question, stream=False)
            
            # 添加分隔
            if i < len(QUESTIONS):
                print("\n" + "-" * 70)
                input("按 Enter 继续下一个问题...")
        
        print("\n" + "=" * 70)
        print("✅ 所有问题测试完成！")
        print("=" * 70)
        print()
        
    except Exception as e:
        print(f"\n❌ 错误: {e}\n")
        raise


if __name__ == "__main__":
    main()

