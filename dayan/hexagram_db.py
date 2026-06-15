import json
import os
from typing import Dict, List, Optional
from .data.builtin_hexagrams import HEXAGRAMS, get_hexagram_name

class HexagramDB:
    """
    卦象数据库管理类，负责卦象数据的加载和查询。
    """
    def __init__(self, custom_db_path: Optional[str] = None):
        # 默认使用内置的 HEXAGRAMS 数据
        self.db = HEXAGRAMS
        if custom_db_path:
            self._load_custom_db(custom_db_path)

    def _load_custom_db(self, path: str):
        """
        从外部 JSON 文件加载自定义卦象数据库并合并到内置数据。
        JSON 格式与内置 HEXAGRAMS 一致，键为二进制字符串。
        """
        try:
            expanded_path = os.path.expanduser(path)
            with open(expanded_path, 'r', encoding='utf-8') as f:
                custom_data = json.load(f)
            # 自定义数据覆盖内置数据（同键时自定义优先）
            self.db = {**self.db, **custom_data}
        except Exception as e:
            print(f"警告：无法加载自定义卦库 {path}: {e}")

    def lookup(self, yao_list: List[int]) -> Dict:
        """
        根据爻的得数列表 (6/7/8/9) 查询卦象信息。
        yao_list: 从初爻到上爻的得数列表。
        """
        # 将得数列表转换为二进制字符串 (1=阳, 0=阴)
        # 6: 老阴 (0), 7: 少阳 (1), 8: 少阴 (0), 9: 老阳 (1)
        binary_str = "".join(['1' if y in [7, 9] else '0' for y in yao_list])
        return self.lookup_by_binary(binary_str)

    def lookup_by_binary(self, binary_str: str) -> Dict:
        """
        根据二进制字符串查询卦象。
        """
        # 优先从详尽数据库中查询
        if binary_str in self.db:
            return self.db[binary_str]
        
        # 如果数据库中没有该卦的详细信息，则仅获取卦名
        name = get_hexagram_name(binary_str)
        return {
            "name": name,
            "judgment": "暂无卦辞",
            "images": "暂无象辞",
            "yao_texts": ["暂无爻辞"] * 6,
            "symbol": ""
        }

    def get_yao_text(self, binary_str: str, yao_idx: int) -> str:
        """
        获取特定卦中某一爻的爻辞。
        binary_str: 卦的二进制表示。
        yao_idx: 爻的索引 (0 为初爻，5 为上爻)。
        """
        hex_data = self.db.get(binary_str)
        if hex_data and "yao_texts" in hex_data:
            if yao_idx < len(hex_data["yao_texts"]):
                return hex_data["yao_texts"][yao_idx]
        return f"第{yao_idx+1}爻辞暂无"
