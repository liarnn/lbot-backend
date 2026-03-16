from app.agent.prompt import SYSTEM_PROMPT
import os
from llama_index.core import SimpleDirectoryReader, VectorStoreIndex
from llama_index.embeddings.dashscope import DashScopeEmbedding
from llama_index.llms.dashscope import DashScope
import dashscope

def get_client(message):

    # 1. 初始化嵌入模型和 LLM
    embed_model = DashScopeEmbedding(model_name="text-embedding-v1")
    llm = DashScope(
        model="qwen-turbo",
        temperature=0.1,
        system_prompt=SYSTEM_PROMPT,
        api_key=os.getenv("DASHSCOPE_API_KEY")
    )
    message = [
        {"role" : "system", "content" : SYSTEM_PROMPT},
        {"role" : "user", "content" : message}
    ]
    # 2. 加载文档并创建索引
    documents = SimpleDirectoryReader("C:\\Users\\19117\\Desktop\\rag").load_data()
    index = VectorStoreIndex.from_documents(documents, embed_model=embed_model)

    # print(llm.chat(message))
    # 3. 构建查询引擎并提问
    # index.as_query_engine() #单论聊天
    ################下面是单轮聊天#####################
    query_engine = index.as_query_engine(#可调配型
        # chat_mode="condense_question",
        llm=llm,
    )
    response = query_engine.query("单轮次")
    #################下面是多轮聊天#####################
    # chat_engine = index.as_chat_engine()
    # response =chat_engine.chat(message,chat_history=[message])
    print(response)

get_client("文档中提到的核心技术是什么？")