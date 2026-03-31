"""
知识库
"""
from datetime import datetime
import os
from langchain_chroma import Chroma
from langchain_community.embeddings import DashScopeEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter
import config_data as config
import hashlib


def check_md5(md5_str: str):
    """检查传入进来的文件是否被md5加密过"""
    if not os.path.exists(config.md5_path):
        open(config.md5_path, 'w').close()
        return False
    else:
        for line in open(config.md5_path, 'r').readlines():
            line = line.strip() # 去掉头尾的空格
            if md5_str == line:
                return True
        return False

def save_md5(md5_str: str):
    """将传入进来的md5给放入到文件内保存"""
    with open(config.md5_path, 'a') as f:
       f.write(md5_str + '\n')

def get_string_md5(input_str: str):
    """将传入进来的字符串给转换为md5字符串"""
    # 将字符串转换为bytes字节数组
    str_bytes = input_str.encode('utf-8')
    # 创建md5对象
    md5_obj = hashlib.md5() # 得到md5对象
    md5_obj.update(str_bytes) # 更新内容
    md5_hex = md5_obj.hexdigest() # 得到md5的十六进制字符串
    return md5_hex

""""""
class KnowledgeBaseService(object):
    def __init__(self):
        os.makedirs(config.persist_directory, exist_ok=True) # 表示文件夹存在就跳过、不存在就创建
        self.chroma = Chroma(
            collection_name=config.collection_name, # 数据库表名
            embedding_function=DashScopeEmbeddings(model="text-embedding-v4"),
            persist_directory=config.persist_directory # 数据库本地存储文件夹
        )
        # 文本分割器对象
        self.spliter = RecursiveCharacterTextSplitter(
            chunk_size=config.chunk_size,  # 分割后的文本段最大长度
            chunk_overlap=config.chunk_overlap,  # 连续文本段之间的字符重叠数量
            separators=config.separators,  # 自然段落划分的符号
            length_function=len,  # 使用Python自带的len函数做长度统计的依据
        )

    def upload_by_str(self,data: str,filename: str):
        """将传入的字符串，进行向量化，存入向量数据库中去"""
        # 先拿到md5值
        md5_hex = get_string_md5(data)
        if check_md5(md5_hex):
            return "[skip] knowledge are exit"
        # 表明新数据
        if len(data) > config.max_split_char_number:
            knowledge_chunks: list[str] = self.spliter.split_text(data)
        else:
            knowledge_chunks = [data]

        # 构建元数据
        metadata = {
            "source": filename,
            # 2025-01-01 10:00:00
            "create_time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "operator": "兵神",
        }

        # 向 Chroma 向量库添加文本片段
        self.chroma.add_texts(
            # iterable -> list \ tuple
            knowledge_chunks,
            metadatas=[metadata for _ in knowledge_chunks]
        )
        save_md5(md5_hex)
        return "[success] 内容已经成功载入向量库]"


if __name__ == '__main__':
    # print(save_md5('c007ae757b0be1f809e0467386047658'))
    # print(get_string_md5('周芷若'))
    # print(check_md5("c007ae757b0be1f809e0467386047658"))
    service = KnowledgeBaseService()
    print(service.upload_by_str("无敌是多么寂寞", "男性衣物尺码"))