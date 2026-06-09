import yaml

from P6_Agent项目案例.util.path_tool import get_abs_path


def load_conf(conf_path: str, encoding: str = "utf-8"):
    with open(conf_path, "r", encoding=encoding) as f:
        return yaml.load(f, Loader=yaml.FullLoader)

rag_conf = load_conf(get_abs_path("conf/rag.yml"))
chroma_conf = load_conf(get_abs_path("conf/chroma.yml"))
prompt_conf = load_conf(get_abs_path("conf/prompt.yml"))
agent_conf = load_conf(get_abs_path("conf/agent.yml"))

# if __name__ == "__main__":
#     print(rag_conf["chat_model"])
