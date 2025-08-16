#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
LINE Messaging API を使用してメッセージを送信するサンプルコード
初心者向けのシンプルな実装
"""

import os
from linebot import LineBotApi
from linebot.exceptions import LineBotApiError
from linebot.models import TextSendMessage
from line_config import CHANNEL_ACCESS_TOKEN, USER_ID

def send_text_message(message_text):
    """
    テキストメッセージを送信する関数
    
    Args:
        message_text (str): 送信したいメッセージの内容
    
    Returns:
        bool: 送信成功時はTrue、失敗時はFalse
    """
    try:
        # LINE Bot APIクライアントを初期化
        line_bot_api = LineBotApi(CHANNEL_ACCESS_TOKEN)
        
        # テキストメッセージを作成
        message = TextSendMessage(text=message_text)
        
        # メッセージを送信
        line_bot_api.push_message(USER_ID, message)
        
        print(f"✅ メッセージの送信に成功しました: {message_text}")
        return True
        
    except LineBotApiError as e:
        print(f"❌ LINE API エラーが発生しました: {e}")
        return False
        
    except Exception as e:
        print(f"❌ 予期しないエラーが発生しました: {e}")
        return False

def main():
    """
    メイン関数 - サンプルメッセージを送信
    """
    print("🚀 LINE Messaging API メッセージ送信テスト")
    print("=" * 50)
    
    # 設定の確認
    if CHANNEL_ACCESS_TOKEN == "YOUR_CHANNEL_ACCESS_TOKEN_HERE":
        print("❌ エラー: line_config.py でCHANNEL_ACCESS_TOKENを設定してください")
        return
    
    if USER_ID == "YOUR_USER_ID_HERE":
        print("❌ エラー: line_config.py でUSER_IDを設定してください")
        return
    
    # サンプルメッセージを送信
    sample_message = "こんにちは！LINE Messaging APIからのテストメッセージです。"
    
    print(f"📤 送信するメッセージ: {sample_message}")
    print("-" * 50)
    
    # メッセージを送信
    success = send_text_message(sample_message)
    
    if success:
        print("🎉 メッセージ送信が完了しました！")
    else:
        print("💥 メッセージ送信に失敗しました。設定を確認してください。")

if __name__ == "__main__":
    main() 