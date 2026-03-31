#chroma
from langchain_community.embeddings import DashScopeEmbeddings

md5_path = './data/md5.txt'
collection_name = "langchian_rag"
persist_directory="./chroma_db"


#spliter
# 分割后的文本段最大长度
chunk_size = 1000
# 连续文本段之间的字符重叠数量
chunk_overlap = 100
# 自然段落划分的符号（优先级从高到低）
separators = ["\n\n", "\n", ".", "!", "?", "。", "！", "？", " ", ""]
# 文本分隔阈值
max_split_char_number =  1000

# 相似度检索的阈值
similarity_threshold = 1

#EmbeddingModel
embedding_model = "text-embedding-v4"
chat_model = "qwen3-max"


# session id 配置
session_config = {
        "configurable": {
            "session_id": "user_001"
        }
    }