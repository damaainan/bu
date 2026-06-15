import json
import os
from datetime import datetime
from typing import List, Optional

class History:
    """
    占卜历史记录模块，以 JSON Lines 格式保存每次占卜的结果。
    """
    def __init__(self, log_file: Optional[str] = None):
        """
        初始化历史记录模块。
        log_file: 日志文件路径。若为 None 则使用默认路径。
        """
        if log_file:
            self.log_file = os.path.expanduser(log_file)
        else:
            # 默认日志路径
            config_dir = os.path.expanduser("~/.config/dayan")
            self.log_file = os.path.join(config_dir, "history.jsonl")
        
        self.enabled = True

    def log(self, question: str, ben_yao: List[int], bian_yao: List[int],
            moving_pos: List[int], ben_name: str, bian_name: str):
        """
        记录一次占卜结果。
        """
        if not self.enabled:
            return

        record = {
            "timestamp": datetime.now().isoformat(timespec="seconds"),
            "question": question,
            "ben_gua": ben_yao,
            "bian_gua": bian_yao,
            "moving": moving_pos,
            "ben_name": ben_name,
            "bian_name": bian_name
        }

        try:
            # 确保目录存在
            log_dir = os.path.dirname(self.log_file)
            if log_dir:
                os.makedirs(log_dir, exist_ok=True)

            with open(self.log_file, "a", encoding="utf-8") as f:
                f.write(json.dumps(record, ensure_ascii=False) + "\n")
        except Exception:
            # 历史记录为可选功能，写入失败不影响主流程
            pass

    def get_all(self) -> List[dict]:
        """
        读取所有占卜历史记录。
        """
        if not os.path.exists(self.log_file):
            return []

        records = []
        try:
            with open(self.log_file, "r", encoding="utf-8") as f:
                for line in f:
                    line = line.strip()
                    if line:
                        records.append(json.loads(line))
        except Exception:
            pass
        return records

    def count(self) -> int:
        """
        返回占卜历史总次数。
        """
        return len(self.get_all())
