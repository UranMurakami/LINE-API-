#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
LINE Messaging API 設定テストスクリプト
設定が正しく行われているかを確認するためのテスト
"""

import sys
from linebot import LineBotApi
from linebot.exceptions import LineBotApiError
from line_config import CHANNEL_ACCESS_TOKEN, CHANNEL_SECRET, USER_ID

def test_config():
    """
    設定ファイルの内容をテストする関数
    """
    print("🔍 LINE Messaging API 設定テスト")
    print("=" * 50)
    
    # 設定値の確認
    print("📋 設定値の確認:")
    print(f"  CHANNEL_ACCESS_TOKEN: {'✅ 設定済み' if CHANNEL_ACCESS_TOKEN != 'YOUR_CHANNEL_ACCESS_TOKEN_HERE' else '❌ 未設定'}")
    print(f"  CHANNEL_SECRET: {'✅ 設定済み' if CHANNEL_SECRET != 'YOUR_CHANNEL_SECRET_HERE' else '❌ 未設定'}")
    print(f"  USER_ID: {'✅ 設定済み' if USER_ID != 'YOUR_USER_ID_HERE' else '❌ 未設定'}")
    
    # 未設定の項目がある場合は警告
    if (CHANNEL_ACCESS_TOKEN == 'YOUR_CHANNEL_ACCESS_TOKEN_HERE' or 
        CHANNEL_SECRET == 'YOUR_CHANNEL_SECRET_HERE' or 
        USER_ID == 'YOUR_USER_ID_HERE'):
        print("\n⚠️  未設定の項目があります。LINE_SETUP_GUIDE.mdを参照して設定してください。")
        return False
    
    return True

def test_api_connection():
    """
    LINE APIへの接続をテストする関数
    """
    print("\n🌐 LINE API接続テスト:")
    
    try:
        # LINE Bot APIクライアントを初期化
        line_bot_api = LineBotApi(CHANNEL_ACCESS_TOKEN)
        
        # プロフィール取得でAPI接続をテスト
        profile = line_bot_api.get_profile(USER_ID)
        
        print(f"  ✅ API接続成功")
        print(f"  👤 ユーザー名: {profile.display_name}")
        print(f"  🆔 ユーザーID: {profile.user_id}")
        
        return True
        
    except LineBotApiError as e:
        print(f"  ❌ LINE API エラー: {e}")
        if "401" in str(e):
            print("    💡 チャンネルアクセストークンが無効です。正しいトークンを設定してください。")
        elif "403" in str(e):
            print("    💡 ユーザーIDが無効です。正しいユーザーIDを設定してください。")
        return False
        
    except Exception as e:
        print(f"  ❌ 予期しないエラー: {e}")
        return False

def test_library_import():
    """
    必要なライブラリのインポートをテストする関数
    """
    print("\n📦 ライブラリインポートテスト:")
    
    try:
        from linebot import LineBotApi
        from linebot.exceptions import LineBotApiError
        from linebot.models import TextSendMessage
        print("  ✅ line-bot-sdk のインポート成功")
        return True
    except ImportError as e:
        print(f"  ❌ ライブラリのインポートに失敗: {e}")
        print("    💡 'pip install -r requirements.txt' を実行してください。")
        return False

def main():
    """
    メイン関数
    """
    print("🚀 LINE Messaging API 設定テスト開始")
    print("=" * 50)
    
    # ライブラリインポートテスト
    if not test_library_import():
        print("\n❌ テストを中止します。ライブラリをインストールしてください。")
        return
    
    # 設定テスト
    if not test_config():
        print("\n❌ テストを中止します。設定を完了してください。")
        return
    
    # API接続テスト
    if not test_api_connection():
        print("\n❌ API接続に失敗しました。設定を確認してください。")
        return
    
    print("\n🎉 すべてのテストが成功しました！")
    print("✅ LINE Messaging APIを使用する準備が整いました。")
    print("\n📝 次のステップ:")
    print("  1. python line_send_message.py でサンプルメッセージを送信")
    print("  2. python line_interactive.py でインタラクティブにメッセージを送信")

if __name__ == "__main__":
    main() 