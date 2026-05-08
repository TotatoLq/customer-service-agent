
import os
import hashlib
from utils.logger_handler import logger
from langchain_core.documents import Document
from langchain_community.document_loaders import PyPDFLoader, TextLoader, CSVLoader


def get_file_md5_hex(file_path: str):
    """
    获取文件的md5值
    :param file_path:
    :return:
    """
    if not os.path.exists(file_path):
        logger.error(f"[md5文件]不存在: {file_path}")
        return
    if not os.path.isfile(file_path):
        logger.error(f"[md5文件]不是文件: {file_path}")
        return

    md5 = hashlib.md5()
    try:
        with open(file_path, "rb") as f:
            while chunk := f.read(4096):
                md5.update(chunk)
            """
            chunk=f.read(4096)
            while chunk:
                md5.update(chunk)
                chunk=f.read(4096)
            """
            md5_hex=md5.hexdigest()
            return md5_hex
    except Exception as e:
        logger.error(f"[md5文件]获取文件md5值失败: {file_path},{str(e)}")
        return  None

def listdir_with_allowed_type(path:str,allowed_types:tuple[str]):   # 返回文件夹内的文件列表（允许的文件后缀）
    files=[]
    if not os.path.isdir(path):
        logger.error(f"[listdir_with_allowed_type]路径不是文件夹: {path}")
        return allowed_types

    for f in os.listdir(path):
        if f.endswith(allowed_types):
            files.append(os.path.join(path,f))

    return tuple(files)

def pdf_loader(file_path: str,passwd=None)->list[ Document]:
    return PyPDFLoader(file_path,passwd).load()

def txt_loader(file_path: str)->list[ Document]:
    return TextLoader(file_path,encoding="utf-8").load()

def csv_loader(filepath: str, source_column=None, encoding='utf-8', csv_args=None) -> list[Document]:
    loader = CSVLoader(
        filepath,
        source_column=source_column,
        encoding=encoding,
        csv_args=csv_args,
    )
    return loader.load()