import os


def get_project_root() -> str:
    """
    获取工程根目录路径
    :return: 根目录路径
    """
    return os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def get_abs_path(relative_path: str) -> str:
    """
    传递相对路径得到绝对路径
    :param relative_path: 相对路径
    :return: 绝对路径
    """
    return os.path.join(get_project_root(), relative_path)
