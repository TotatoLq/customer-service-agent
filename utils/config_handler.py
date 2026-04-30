"""
yaml
k:v
"""

import yaml
from utils.path_tool import get_abs_path

def load_rag_config(config_path: str=get_abs_path('config/rag.yaml'),encoding: str='utf-8'):
    """
    加载 rag 配置
    :param config_path:
    :param encoding:
    :return:
    """
    with open(config_path,"r" ,encoding=encoding) as f:
        return yaml.load(f, Loader=yaml.FullLoader)

def load_chroma_config(config_path: str=get_abs_path('config/chroma.yaml'),encoding: str='utf-8'):
    """
    加载 chroma 配置
    :param config_path:
    :param encoding:
    :return:
    """
    with open(config_path,"r" ,encoding=encoding) as f:
        return yaml.load(f, Loader=yaml.FullLoader)

def load_prompts_config(config_path: str=get_abs_path('config/prompts.yaml'),encoding: str='utf-8'):
    """
    加载 prompts 配置
    :param config_path:
    :param encoding:
    :return:
    """
    with open(config_path,"r" ,encoding=encoding) as f:
        return yaml.load(f, Loader=yaml.FullLoader)

def load_agent_config(config_path: str=get_abs_path('config/agent.yaml'),encoding: str='utf-8'):
    """
    加载 agent 配置
    :param config_path:
    :param encoding:
    :return:
    """
    with open(config_path,"r" ,encoding=encoding) as f:
        return yaml.load(f, Loader=yaml.FullLoader)

rag_config = load_rag_config()
chroma_config = load_chroma_config()
prompts_config = load_prompts_config()
agent_config = load_agent_config()
