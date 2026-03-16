import os
from llama_index.core import SimpleDirectoryReader, VectorStoreIndex, Settings
from llama_index.embeddings.dashscope import DashScopeEmbedding
from llama_index.llms.dashscope import DashScope
from llama_index.core.chat_engine import CondenseQuestionChatEngine


def get_model(message):

    # 1. 配置基础信息
    # os.environ["DASHSCOPE_API_KEY"] = os.getenv("DASHSCOPE_API_KEY")
    SYSTEM_PROMPT = "你是一个专业的文档问答助手，回答必须基于提供的文档内容，语气友好且简洁明了。"

    # 2. 配置 LLM 和嵌入模型
    llm = DashScope(
        model="qwen-turbo",
        api_key= os.getenv("DASHSCOPE_API_KEY"),
        temperature=0.1,
        system_prompt=SYSTEM_PROMPT
    )
    embed_model = DashScopeEmbedding(model_name="text-embedding-v1")
    Settings.llm = llm
    Settings.embed_model = embed_model

    # 3. 加载文档并创建索引
    documents = SimpleDirectoryReader("C:\\Users\\19117\\Desktop\\rag").load_data()
    index = VectorStoreIndex.from_documents(documents)
    query_engine = index.as_query_engine()

    # 4. 创建支持多轮对话的 ChatEngine
    model = CondenseQuestionChatEngine.from_defaults(
        query_engine=query_engine,
        llm=llm,
    )
    # chat_engine.reset()
    return model