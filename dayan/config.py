import os
import json

# 默认配置项
DEFAULT_CONFIG = {
    "random": {
        "source": "system"  # 默认随机源：system (伪随机)
    },
    "output": {
        "color": True,      # 默认启用颜色输出
        "verbose": False,   # 默认不显示详细演算过程
        "show_yaoci": True  # 默认显示爻辞
    },
    "data": {
        "hexagram_db": "builtin"  # 默认使用内置数据库
    }
}

class Config:
    """
    配置管理类，负责读取和合并用户配置。
    """
    def __init__(self, config_path=None):
        # 以默认配置为基础
        self.config = DEFAULT_CONFIG.copy()
        # 如果提供了配置文件路径且文件存在，则加载它
        if config_path and os.path.exists(config_path):
            self._load_config(config_path)

    def _load_config(self, path):
        """
        从 JSON 文件加载用户配置并合并。
        """
        try:
            with open(path, 'r', encoding='utf-8') as f:
                user_config = json.load(f)
                self._merge_dicts(self.config, user_config)
        except Exception as e:
            print(f"警告：无法从 {path} 加载配置: {e}")

    def _merge_dicts(self, base, update):
        """
        递归合并字典。
        """
        for k, v in update.items():
            if k in base and isinstance(base[k], dict) and isinstance(v, dict):
                self._merge_dicts(base[k], v)
            else:
                base[k] = v

    def get(self, key_path, default=None):
        """
        通过点分隔的路径获取配置项 (例如: "output.color")。
        """
        keys = key_path.split('.')
        curr = self.config
        for k in keys:
            if isinstance(curr, dict) and k in curr:
                curr = curr[k]
            else:
                return default
        return curr
