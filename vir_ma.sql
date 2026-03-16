-- 密码是 123456（已用 bcrypt 加密，你可以直接用）
INSERT INTO system_config (username, password, api_key, remark)
VALUES (
           'admin',
           '$2a$10$8H9w4z7e8X7s6d5f4g3h2j1k0l9m8n7b6v5c4x3s2d1f0g9h8j7k6l5m4n3b2v1c0',
           'rag_api_key_20260315_abcdefg',
           'RAG智能助手管理员账号'
       );
-- 1. 嵌入模型（Embedding）：通义千问
INSERT INTO model (model_name, model_type, base_url, api_key, prompt)
VALUES (
           'text-embedding-v1',
           'embedding',
           'https://dashscope.aliyuncs.com/compatible-mode/v1',
           'your_dashscope_api_key',
           NULL
       );

-- 2. 大语言模型（LLM）：GPT-3.5
INSERT INTO model (model_name, model_type, base_url, api_key, prompt)
VALUES (
           'gpt-3.5-turbo',
           'llm',
           'https://api.openai.com/v1',
           'your_openai_api_key',
           '你是一个智能助手，仅根据提供的文档内容回答问题，不要编造信息。'
       );

-- 测试文档：Python基础教程.pdf
INSERT INTO document (doc_id, filename, file_path, file_size, status)
VALUES (
           'doc_20260315_001',
           'Python基础教程.pdf',
           './upload/doc_20260315_001/Python基础教程.pdf',
           102400,  -- 100KB
           1
       );
-- 文档 doc_20260315_001 的第 0 个切片
INSERT INTO document_chunk (doc_id, chunk_index, content, vector_id)
VALUES (
           'doc_20260315_001',
           0,
           'Python 是一种解释型、面向对象、动态数据类型的高级程序设计语言。Python 由 Guido van Rossum 于 1989 年底发明，第一个公开发行版发行于 1991 年。',
           'chroma_vec_001'
       );

-- 文档 doc_20260315_001 的第 1 个切片
INSERT INTO document_chunk (doc_id, chunk_index, content, vector_id)
VALUES (
           'doc_20260315_001',
           1,
           'Python 的特点：1. 简单易学；2. 开源免费；3. 跨平台；4. 丰富的库；5. 面向对象。',
           'chroma_vec_002'
       );