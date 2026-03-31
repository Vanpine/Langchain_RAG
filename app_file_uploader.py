import streamlit as st

from knowledge_base import KnowledgeBaseService

st.title('File Uploader') # 设置标题
upload_file = st.file_uploader(
    "please upload a file",
    type=['txt'],
    accept_multiple_files=False,
)

if "service"  not in st.session_state:
    st.session_state["service"] = KnowledgeBaseService()

if upload_file is not None:
    # 提取文件信息
    file_name = upload_file.name
    file_type = upload_file.type
    file_size = upload_file.size / 1024

    st.subheader(f'File Name: {file_name}')
    st.write(file_type)
    st.write(file_size)

    text = upload_file.getvalue().decode("utf-8")

    result = st.session_state["service"].upload_by_str(text, file_name)
    st.write(result)