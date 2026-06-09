from P6_Agent项目案例.util.conf_tool import prompt_conf
from P6_Agent项目案例.util.path_tool import get_abs_path
from P6_Agent项目案例.util.log_tool import logger


def load_system_prompt():
    try:
        system_prompt_path = get_abs_path(prompt_conf["main_prompt_path"])
        return open(system_prompt_path, "r", encoding="utf-8").read()
    except KeyError as e:
        logger.error(f"[load_system_prompts] 未在yaml配置路径：main_prompt_path")
        raise e
    except Exception as e:
        logger.error(f"[load_system_prompts] 解析系统提示词出错：{str(e)}")
        raise e

def load_rag_prompt():
    try:
        rag_prompt_path = get_abs_path(prompt_conf["rag_summarize_prompt_path"])
        return open(rag_prompt_path, "r", encoding="utf-8").read()
    except KeyError as e:
        logger.error(f"[load_rag_prompts] 未在yaml配置路径：rag_summarize_prompt_path")
        raise e
    except Exception as e:
        logger.error(f"[load_rag_prompts] 解析RAG提示词出错：{str(e)}")
        raise e

def load_report_prompt():
    try:
        report_prompt_path = get_abs_path(prompt_conf["report_prompt_path"])
        return open(report_prompt_path, "r", encoding="utf-8").read()
    except KeyError as e:
        logger.error(f"[load_report_prompts] 未在yaml配置路径：report_prompt_path")
        raise e
    except Exception as e:
        logger.error(f"[load_report_prompts] 解析报告提示词出错：{str(e)}")
        raise e

# if __name__=='__main__':
#     print(load_report_prompt())
