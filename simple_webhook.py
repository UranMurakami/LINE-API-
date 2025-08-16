#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
シンプルなWebhookサーバー
"""

from flask import Flask, request, abort
import json

app = Flask(__name__)

@app.route("/callback", methods=['POST'])
def callback():
    """Webhookエンドポイント"""
    try:
        # リクエストボディを取得
        body = request.get_data(as_text=True)
        print(f"📥 受信したリクエスト:")
        print(f"   ヘッダー: {dict(request.headers)}")
        print(f"   ボディ: {body}")
        
        # 常に200を返す
        return 'OK', 200
        
    except Exception as e:
        print(f"❌ エラー: {e}")
        return 'OK', 200  # エラーでも200を返す

@app.route("/", methods=['GET'])
def home():
    """ルートパス - サーバーが動作していることを確認"""
    return "Webhook Server is running!", 200

if __name__ == "__main__":
    print("🚀 シンプルWebhookサーバーを起動します...")
    print("🌐 サーバーURL: http://localhost:5000")
    print("📱 LINE Developers Consoleで以下を設定してください:")
    print("   Webhook URL: http://localhost:5000/callback")
    print("=" * 50)
    
    app.run(debug=True, port=5000)
