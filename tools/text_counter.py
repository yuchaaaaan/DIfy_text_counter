from collections.abc import Generator
from typing import Any
import re
from dify_plugin import Tool
from dify_plugin.entities.tool import ToolInvokeMessage

class TextCounterTool(Tool):
    def _invoke(self, tool_parameters: dict[str, Any]) -> Generator[ToolInvokeMessage, None, None]:
        text = tool_parameters.get("text", "")
        
        if not text:
            yield self.create_text_message("入力テキストが空です。")
            return
        
        # 各種カウント処理
        total_chars = len(text)
        total_chars_no_space = len(text.replace(" ", "").replace("\n", "").replace("\t", ""))
        lines = len(text.split("\n"))
        words = len(text.split())
        
        # 日本語文字種別カウント（正規表現使用）
        hiragana = len(re.findall(r'[ぁ-ん]', text))
        katakana = len(re.findall(r'[ァ-ヴ]', text))
        kanji = len(re.findall(r'[一-龯]', text))
        alphabets = len(re.findall(r'[a-zA-Z]', text))
        numbers = len(re.findall(r'[0-9]', text))
        
        # 結果メッセージの生成
        result = f"""文字数カウント結果:
━━━━━━━━━━━━━━━━━━━━
総文字数: {total_chars}文字
総文字数（スペース除く）: {total_chars_no_space}文字
単語数: {words}
行数: {lines}

【日本語文字種別】
ひらがな: {hiragana}文字
カタカナ: {katakana}文字
漢字: {kanji}文字
英字: {alphabets}文字
数字: {numbers}文字
━━━━━━━━━━━━━━━━━━━━"""
        
        yield self.create_text_message(result)
