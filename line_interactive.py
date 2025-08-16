#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
LINE Messaging API インタラクティブメッセージ送信ツール
ユーザーが対話的にメッセージを送信できる機能
"""

from line_send_message import send_text_message
from line_config import CHANNEL_ACCESS_TOKEN, USER_ID

def interactive_message_sender():
    """
    インタラクティブにメッセージを送信する関数
    """
    print("💬 LINE Messaging API インタラクティブメッセージ送信ツール")
    print("=" * 60)
    
    # 設定の確認
    if CHANNEL_ACCESS_TOKEN == "YOUR_CHANNEL_ACCESS_TOKEN_HERE":
        print("❌ エラー: line_config.py でCHANNEL_ACCESS_TOKENを設定してください")
        return
    
    if USER_ID == "YOUR_USER_ID_HERE":
        print("❌ エラー: line_config.py でUSER_IDを設定してください")
        return
    
    print("📝 メッセージを入力してください（終了するには 'quit' または 'exit' と入力）")
    print("-" * 60)
    
    while True:
        try:
            # ユーザーからの入力を取得
            message = input("メッセージ: ").strip()
            
            # 終了条件のチェック
            if message.lower() in ['quit', 'exit', '終了']:
                print("👋 プログラムを終了します。")
                break
            
            # 空のメッセージのチェック
            if not message:
                print("⚠️  メッセージが空です。再度入力してください。")
                continue
            
            # メッセージ送信の確認
            print(f"📤 送信するメッセージ: {message}")
            confirm = input("このメッセージを送信しますか？ (y/n): ").strip().lower()
            
            if confirm in ['y', 'yes', 'はい', '']:
                # メッセージを送信
                success = send_text_message(message)
                
                if success:
                    print("✅ メッセージが正常に送信されました！")
                else:
                    print("❌ メッセージの送信に失敗しました。")
            else:
                print("🚫 メッセージの送信をキャンセルしました。")
            
            print("-" * 60)
            
        except KeyboardInterrupt:
            print("\n👋 Ctrl+Cが押されました。プログラムを終了します。")
            break
        except Exception as e:
            print(f"❌ エラーが発生しました: {e}")

def main():
    """
    メイン関数
    """
    interactive_message_sender()

if __name__ == "__main__":
    main() 