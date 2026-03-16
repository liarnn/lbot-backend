from app.agent.ragagent import get_model
from app.pydantic.ChatRequest import ChatRequest
from app.pydantic.Model import ModelDTO
from app.utils.Result import Result
from llama_index.llms.dashscope import DashScope
from llama_index.embeddings.dashscope import DashScopeEmbedding
from llama_index.core import SimpleDirectoryReader,VectorStoreIndex

def call_ragllm(model: ModelDTO,messages:ChatRequest):
    model_name = model.model_name
    model_apikey = model.api_key
    model_baseurl = model.base_url
    model_prompt = model.prompt
    filepath="C:\\Users\\19117\\Desktop\\rag"
    # 初始化嵌入模型和llm
    embed_model = DashScopeEmbedding(model_name="text-embedding-v1")#嵌入模型
    llm = DashScope(
        model="qwen-turbo",
        temperature=0.1,
        system_prompt=model_prompt,
        api_key=model_apikey
    )
    documents = SimpleDirectoryReader(filepath).load_data()
    ################下面是单轮聊天技术#####################
    index = VectorStoreIndex.from_documents(documents, embed_model=embed_model)
    query_engine = index.as_query_engine(
        chat_mode="condense_question",
        llm=llm,
    )

    response = query_engine.query(messages.content)
    return Result.ok(response.response)

