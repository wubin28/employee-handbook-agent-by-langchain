# LangChain 学习指南

这份指南帮助你理解本项目中使用的 LangChain 核心概念，让你快速入门 LangChain。

## 📚 目录

- [什么是 LangChain](#什么是-langchain)
- [核心概念](#核心概念)
- [项目架构](#项目架构)
- [代码详解](#代码详解)
- [扩展学习](#扩展学习)

---

## 什么是 LangChain

LangChain 是一个用于开发由大语言模型（LLM）驱动的应用程序的框架。它提供了：

- 📦 **模块化组件**：可复用的构建块
- 🔗 **链式组合**：将多个组件连接成复杂的工作流
- 🎯 **开箱即用的工具**：向量存储、文档加载器、记忆管理等

### 为什么选择 LangChain？

1. **快速开发**：避免重复造轮子
2. **最佳实践**：集成了业界最佳实践
3. **灵活扩展**：易于定制和扩展
4. **活跃社区**：丰富的文档和示例

---

## 核心概念

### 1. Document Loaders（文档加载器）

**作用**：从各种来源加载数据并转换为 Document 对象。

**本项目使用**：

```python
from langchain_community.document_loaders import PyPDFLoader

loader = PyPDFLoader("handbook.pdf")
documents = loader.load()  # 返回 Document 对象列表
```

**Document 对象结构**：
```python
Document(
    page_content="文本内容...",
    metadata={"page": 0, "source": "handbook.pdf"}
)
```

### 2. Text Splitters（文本分割器）

**作用**：将长文档分割成小块，便于向量化和检索。

**本项目使用**：

```python
from langchain_text_splitters import RecursiveCharacterTextSplitter

text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,        # 每块最大字符数
    chunk_overlap=200,      # 块之间的重叠字符数
    separators=["\n\n", "\n", " ", ""]  # 分割优先级
)

chunks = text_splitter.split_documents(documents)
```

**为什么需要分割？**
- LLM 有输入长度限制
- 小块文本更精确地匹配查询
- 提高检索效率

### 3. Embeddings（嵌入模型）

**作用**：将文本转换为向量（数字数组），使计算机能够理解文本的语义。

**本项目使用**：

```python
from langchain_community.embeddings import FastEmbedEmbeddings

embeddings = FastEmbedEmbeddings(
    model_name="BAAI/bge-small-en-v1.5"
)

# 将文本转换为向量
vector = embeddings.embed_query("年假政策是什么？")
# 返回: [0.123, -0.456, 0.789, ...]  (384维向量)
```

**FastEmbed 的优势**：
- 完全本地运行
- 不需要 API Key
- 速度快，占用资源少

### 4. Vector Stores（向量存储）

**作用**：存储和检索文档向量，支持语义相似度搜索。

**本项目使用**：

```python
from langchain_community.vectorstores import LanceDB
import lancedb

db = lancedb.connect("./tmp/lancedb")

vector_store = LanceDB.from_documents(
    documents=chunks,
    embedding=embeddings,
    connection=db,
    table_name="employee_handbook"
)
```

**LanceDB 的优势**：
- 无需安装数据库服务器
- 基于文件的本地存储
- 支持高效的向量搜索
- 数据持久化

### 5. Retrievers（检索器）

**作用**：从向量存储中检索相关文档。

**本项目使用**：

```python
retriever = vector_store.as_retriever(
    search_type="similarity",  # 相似度搜索
    search_kwargs={"k": 4}     # 返回最相关的4个文档块
)

# 使用
relevant_docs = retriever.invoke("年假政策")
```

**工作原理**：
1. 用户问题 → 转换为向量
2. 在向量数据库中搜索相似向量
3. 返回最相关的文档块

### 6. Prompts（提示词模板）

**作用**：定义发送给 LLM 的提示词格式。

**本项目使用**：

```python
from langchain_core.prompts import ChatPromptTemplate

template = """你是一个专业的员工手册问答助手。

员工手册相关内容：
{context}

问题：{question}

回答："""

prompt = ChatPromptTemplate.from_template(template)
```

**变量替换**：
- `{context}`: 检索到的相关文档
- `{question}`: 用户的问题

### 7. LLMs（大语言模型）

**作用**：生成回答。

**本项目使用**：

```python
from langchain_openai import ChatOpenAI

llm = ChatOpenAI(
    model="deepseek-reasoner",
    openai_api_key=DEEPSEEK_API_KEY,
    openai_api_base="https://api.deepseek.com/v1",
    temperature=0,      # 0=确定性，1=创造性
    max_tokens=4000,    # 最大输出长度
)
```

**为什么用 ChatOpenAI？**
- DeepSeek API 兼容 OpenAI 格式
- 可以无缝切换不同的 LLM

### 8. Chains（链）

**作用**：将多个组件连接成完整的工作流。

**本项目使用 LCEL (LangChain Expression Language)**：

```python
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser

chain = (
    {
        "context": retriever | format_docs,
        "question": RunnablePassthrough()
    }
    | prompt
    | llm
    | StrOutputParser()
)
```

**执行流程**：
```
用户问题
  ↓
Retriever (检索相关文档)
  ↓
format_docs (格式化文档)
  ↓
Prompt (组装提示词)
  ↓
LLM (生成回答)
  ↓
StrOutputParser (提取文本)
  ↓
最终回答
```

---

## 项目架构

### RAG (Retrieval-Augmented Generation) 架构

```
┌─────────────────────────────────────────────────────────┐
│                     用户提问                              │
│              "公司的年假政策是什么？"                       │
└────────────────────┬────────────────────────────────────┘
                     │
                     ↓
┌─────────────────────────────────────────────────────────┐
│              步骤 1: 向量化问题                           │
│        FastEmbed: 问题 → 向量 [0.1, 0.2, ...]           │
└────────────────────┬────────────────────────────────────┘
                     │
                     ↓
┌─────────────────────────────────────────────────────────┐
│         步骤 2: 检索相关文档（语义搜索）                   │
│   LanceDB: 找到最相似的 4 个文档块                        │
│   - [Page 5] 年假政策：工作满1年...                       │
│   - [Page 5] 年假申请流程...                             │
│   - [Page 6] 年假计算方式...                             │
│   - [Page 12] 假期相关规定...                            │
└────────────────────┬────────────────────────────────────┘
                     │
                     ↓
┌─────────────────────────────────────────────────────────┐
│           步骤 3: 组装提示词                              │
│   将检索到的文档 + 用户问题 组合成完整提示词               │
└────────────────────┬────────────────────────────────────┘
                     │
                     ↓
┌─────────────────────────────────────────────────────────┐
│            步骤 4: 调用 LLM 生成回答                      │
│   DeepSeek: 基于提供的上下文生成准确回答                  │
└────────────────────┬────────────────────────────────────┘
                     │
                     ↓
┌─────────────────────────────────────────────────────────┐
│                   返回最终回答                            │
│   "根据员工手册第5页，年假政策如下：..."                   │
└─────────────────────────────────────────────────────────┘
```

### 数据流程

**索引阶段（首次运行）**：

```
PDF 文件
  ↓
PyPDFLoader (加载)
  ↓
RecursiveCharacterTextSplitter (分割)
  ↓
FastEmbed (向量化)
  ↓
LanceDB (存储)
```

**查询阶段（每次提问）**：

```
用户问题
  ↓
FastEmbed (向量化)
  ↓
LanceDB (检索)
  ↓
Prompt Template (组装)
  ↓
DeepSeek LLM (生成)
  ↓
回答
```

---

## 代码详解

### 完整 RAG Pipeline

让我们逐步解析 `employee_handbook_agent.py` 中的关键代码：

#### 1. 初始化嵌入模型

```python
def _initialize_embeddings(self, use_fastembed: bool):
    if use_fastembed and FASTEMBED_AVAILABLE:
        return FastEmbedEmbeddings(
            model_name="BAAI/bge-small-en-v1.5"
        )
    # 备选方案...
```

**说明**：
- `BAAI/bge-small-en-v1.5` 是一个优秀的开源嵌入模型
- 384 维向量，平衡了精度和速度

#### 2. 加载和分割 PDF

```python
def load_and_index_pdf(self, force_reload: bool = False):
    # 加载 PDF
    loader = PyPDFLoader(self.pdf_path)
    documents = loader.load()
    
    # 分割文档
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,      # 每块约1000字符
        chunk_overlap=200,    # 重叠200字符保持上下文
    )
    chunks = text_splitter.split_documents(documents)
    
    # 创建向量存储
    db = lancedb.connect(self.vector_db_path)
    self.vector_store = LanceDB.from_documents(
        documents=chunks,
        embedding=self.embeddings,
        connection=db,
    )
```

**关键参数解释**：
- `chunk_size=1000`: 约200-300个中文字或400-500个英文单词
- `chunk_overlap=200`: 确保跨块的信息不会丢失

#### 3. 设置 RAG Chain

```python
def _setup_retriever(self):
    # 创建检索器
    self.retriever = self.vector_store.as_retriever(
        search_type="similarity",
        search_kwargs={"k": 4}
    )
    
    # 创建提示词模板
    template = """你是一个专业的员工手册问答助手...
    
    员工手册相关内容：
    {context}
    
    问题：{question}
    
    回答："""
    
    prompt = ChatPromptTemplate.from_template(template)
    
    # 格式化文档函数
    def format_docs(docs):
        formatted = []
        for doc in docs:
            page = doc.metadata.get('page', 'unknown')
            content = doc.page_content
            formatted.append(f"[Page {page + 1}]\n{content}")
        return "\n\n".join(formatted)
    
    # 组装 RAG Chain
    self.rag_chain = (
        {
            "context": self.retriever | format_docs,
            "question": RunnablePassthrough()
        }
        | prompt
        | self.llm
        | StrOutputParser()
    )
```

**LCEL 语法解释**：
- `|` 操作符：管道操作，将一个组件的输出传递给下一个
- `{}` 字典：并行执行多个分支
- `RunnablePassthrough()`: 直接传递输入

#### 4. 执行查询

```python
def ask(self, question: str, stream: bool = False):
    if stream:
        # 流式输出
        for chunk in self.rag_chain.stream(question):
            print(chunk, end="", flush=True)
    else:
        # 一次性输出
        response = self.rag_chain.invoke(question)
        print(response)
```

**流式 vs 非流式**：
- 流式：逐字输出，体验更好
- 非流式：等待完整响应，便于处理

---

## 扩展学习

### 如何修改和扩展

#### 1. 更换嵌入模型

```python
# 使用更大的模型（更准确但更慢）
embeddings = FastEmbedEmbeddings(
    model_name="BAAI/bge-base-en-v1.5"  # 768维
)

# 使用 OpenAI 嵌入（需要 API Key）
from langchain_openai import OpenAIEmbeddings
embeddings = OpenAIEmbeddings()
```

#### 2. 调整检索参数

```python
# 检索更多文档
retriever = vector_store.as_retriever(
    search_kwargs={"k": 8}  # 从4改为8
)

# 使用不同的搜索类型
retriever = vector_store.as_retriever(
    search_type="mmr",  # Maximum Marginal Relevance
    search_kwargs={
        "k": 6,
        "fetch_k": 20,
        "lambda_mult": 0.5
    }
)
```

#### 3. 优化提示词

```python
template = """你是一个专业的员工手册问答助手。

<重要规则>
1. 只基于提供的上下文回答
2. 如果上下文中没有相关信息，明确说明
3. 引用具体页码
4. 使用简洁明了的语言
</重要规则>

员工手册相关内容：
{context}

问题：{question}

请严格按照上述规则回答："""
```

#### 4. 添加对话历史

```python
from langchain_core.prompts import MessagesPlaceholder
from langchain_core.messages import HumanMessage, AIMessage

# 支持多轮对话的提示词
prompt = ChatPromptTemplate.from_messages([
    ("system", "你是一个专业的员工手册问答助手..."),
    MessagesPlaceholder(variable_name="history"),
    ("human", "{question}")
])

# 使用时传入历史
chat_history = [
    HumanMessage(content="年假政策是什么？"),
    AIMessage(content="根据手册..."),
]
```

#### 5. 添加后处理

```python
def post_process(response: str) -> str:
    """后处理响应"""
    # 添加免责声明
    disclaimer = "\n\n📌 以上内容基于员工手册，具体情况请咨询HR。"
    return response + disclaimer

# 在 Chain 中使用
chain = (
    ...
    | llm
    | StrOutputParser()
    | post_process  # 添加后处理
)
```

### 常见优化技巧

#### 提高答案质量

1. **优化文档分割**：
   - 根据文档结构调整 `chunk_size`
   - 使用自定义分隔符

2. **改进提示词**：
   - 提供明确的指令
   - 添加示例（few-shot learning）

3. **调整检索数量**：
   - 太少：可能遗漏信息
   - 太多：可能引入噪音

4. **使用更好的嵌入模型**：
   - 多语言模型：`paraphrase-multilingual-MiniLM-L12-v2`
   - 中文优化：`BAAI/bge-large-zh-v1.5`

#### 提高性能

1. **缓存嵌入结果**：
```python
from langchain.cache import InMemoryCache
import langchain
langchain.llm_cache = InMemoryCache()
```

2. **批量处理**：
```python
# 批量嵌入
vectors = embeddings.embed_documents(texts)
```

3. **异步处理**：
```python
# 异步调用
response = await chain.ainvoke(question)
```

### 进阶主题

1. **Agent 模式**：让 LLM 自主决定何时检索
2. **混合检索**：结合关键词和语义搜索
3. **重排序**：对检索结果重新排序
4. **查询改写**：优化用户问题以提高检索质量

---

## 学习资源

### 官方文档

- [LangChain 官方文档](https://python.langchain.com/)
- [LangChain 教程](https://python.langchain.com/docs/tutorials/)
- [LangChain API 参考](https://api.python.langchain.com/)

### 推荐阅读

1. **RAG 基础**：
   - [Retrieval-Augmented Generation 论文](https://arxiv.org/abs/2005.11401)
   - [LangChain RAG 教程](https://python.langchain.com/docs/tutorials/rag/)

2. **向量数据库**：
   - [LanceDB 文档](https://lancedb.github.io/lancedb/)
   - [向量搜索原理](https://www.pinecone.io/learn/vector-search/)

3. **提示工程**：
   - [Prompt Engineering Guide](https://www.promptingguide.ai/)
   - [OpenAI Best Practices](https://platform.openai.com/docs/guides/prompt-engineering)

### 实践项目

尝试这些扩展来加深理解：

1. **多文档支持**：支持加载多个 PDF 文件
2. **Web 界面**：使用 Streamlit 创建 Web UI
3. **对话历史**：实现多轮对话
4. **答案评估**：添加答案质量评分
5. **API 服务**：将应用打包为 REST API

---

## 总结

### 关键要点

1. **LangChain 是模块化的**：每个组件可以独立使用和替换
2. **LCEL 很强大**：用简洁的语法表达复杂的流程
3. **RAG 是实用的**：结合检索和生成，提供准确的答案
4. **实践最重要**：动手修改代码是最好的学习方式

### 下一步

1. 运行项目，观察每个步骤的输出
2. 修改参数，观察对结果的影响
3. 尝试添加新功能
4. 阅读 LangChain 文档，学习更多组件
5. 构建你自己的 AI 应用

---

**祝学习愉快！🎉**

有问题随时查阅这份指南或访问 [LangChain 官方文档](https://python.langchain.com/)。

