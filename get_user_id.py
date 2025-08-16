#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
ユーザーIDを取得するための簡単なWebhookサーバー
"""

from flask import Flask, request, abort
from linebot import LineBotApi, WebhookHandler
from linebot.exceptions import InvalidSignatureError
from linebot.models import MessageEvent, TextMessage
from line_config import CHANNEL_ACCESS_TOKEN, CHANNEL_SECRET

app = Flask(__name__)

line_bot_api = LineBotApi(CHANNEL_ACCESS_TOKEN)
handler = WebhookHandler(CHANNEL_SECRET)

@app.route("/callback", methods=['POST'])
def callback():
    # リクエストヘッダーからX-Line-Signatureを取得
    signature = request.headers['X-Line-Signature']

    # リクエストボディを取得
    body = request.get_data(as_text=True)
    app.logger.info("Request body: " + body)

    try:
        # 署名を検証し、問題なければhandleに定義されている関数を呼び出す
        handler.handle(body, signature)
    except InvalidSignatureError:
        abort(400)

    return 'OK'

@handler.add(MessageEvent, message=TextMessage)
def handle_message(event):
    """メッセージを受信した時の処理"""
    user_id = event.source.user_id
    message_text = event.message.text
    
    print(f"📱 受信したメッセージ: {message_text}")
    print(f"👤 ユーザーID: {user_id}")
    print(f"📝 このユーザーIDを line_config.py の USER_ID に設定してください")
    print("-" * 50)

if __name__ == "__main__":
    print("🚀 ユーザーID取得サーバーを起動します...")
    print("📱 LINEアプリでボットにメッセージを送信してください")
    print("🌐 サーバーURL: http://localhost:5000")
    print("⚠️  このサーバーを停止するには Ctrl+C を押してください")
    print("=" * 50)
    
    app.run(debug=True, port=5000) 