# LINE Messaging API システム

## 📋 プロジェクト概要

このプロジェクトは、LINE Messaging APIを使用してPythonでメッセージを送信・受信するシステムです。LINEボットの基本的な機能を実装し、Webhookサーバーを通じてリアルタイムでメッセージを処理できます。

## 🚀 主な機能

- **メッセージ送信**: テキストメッセージの送信機能
- **インタラクティブ送信**: 対話的なメッセージ送信
- **Webhook受信**: LINEからのメッセージ受信と処理
- **ユーザーID取得**: ボットユーザーのID取得機能
- **Google Apps Script連携**: GASでのWebhook処理

## 📁 ファイル構成

```
line message/
├── README.md                           # このファイル
├── requirements.txt                    # Python依存関係
├── .gitignore                         # Git除外設定
├── line_config.py                     # LINE API設定（機密情報）
├── line_send_message.py               # 基本的なメッセージ送信
├── line_interactive.py                # インタラクティブ送信
├── test_line_setup.py                 # 設定テスト
├── simple_webhook.py                  # シンプルWebhookサーバー
├── get_user_id.py                     # ユーザーID取得用Webhook
├── line_webhook_script.js             # JavaScript Webhook
├── webhook_gas.gs                     # Google Apps Script用
├── optimized_webhook.gs               # 最適化されたGAS Webhook
├── LINE_SETUP_GUIDE.md                # 詳細セットアップガイド
└── LINE_MESSAGING_API_PROGRESS.md     # 開発進捗レポート
```

## 🛠️ 必要な環境

- **Python**: 3.7以上
- **OS**: Windows 10/11, macOS, Linux
- **その他**: LINEアカウント、LINE Developers Consoleアクセス

## 📦 依存関係

```txt
google-auth==2.23.4
google-auth-oauthlib==1.1.0
google-auth-httplib2==0.1.1
google-api-python-client==2.108.0
line-bot-sdk==3.5.0
flask==2.3.3
```

## ⚙️ セットアップ手順

### 1. 環境準備

```bash
# 仮想環境の作成
python -m venv .venv

# 仮想環境の有効化（Windows）
.venv\Scripts\activate

# 依存関係のインストール
pip install -r requirements.txt
```

### 2. LINE Developers Console設定

1. [LINE Developers Console](https://developers.line.biz/console/) にアクセス
2. プロバイダーとMessaging APIチャンネルを作成
3. チャンネルアクセストークンとチャンネルシークレットを取得

### 3. 設定ファイルの編集

`line_config.py` を作成し、以下の情報を設定：

```python
CHANNEL_ACCESS_TOKEN = "あなたのチャンネルアクセストークン"
CHANNEL_SECRET = "あなたのチャンネルシークレット"
USER_ID = "送信先ユーザーID"
```

### 4. Webhook設定（オプション）

#### ローカル開発用（ngrok使用）
```bash
# ngrokのインストールと起動
ngrok http 5000

# Webhookサーバーの起動
python simple_webhook.py
```

#### Google Apps Script使用
1. `webhook_gas.gs` をGoogle Apps Scriptにコピー
2. ウェブアプリとしてデプロイ
3. 取得したURLをLINE Developers Consoleに設定

## 🎯 使用方法

### 基本的なメッセージ送信
```bash
python line_send_message.py
```

### インタラクティブなメッセージ送信
```bash
python line_interactive.py
```

### 設定テスト
```bash
python test_line_setup.py
```

### Webhookサーバー起動
```bash
python simple_webhook.py
```

### ユーザーID取得
```bash
python get_user_id.py
```

## 🔧 主要なスクリプト説明

### `line_send_message.py`
- 基本的なテキストメッセージ送信
- エラーハンドリング機能
- 送信結果の確認

### `line_interactive.py`
- 対話的なメッセージ送信
- 送信前確認機能
- 終了コマンド対応

### `simple_webhook.py`
- FlaskベースのWebhookサーバー
- LINEからのメッセージ受信
- 基本的な応答機能

### `get_user_id.py`
- ユーザーID取得専用Webhook
- 初回設定時のユーザーID確認

## 🔒 セキュリティ

- `line_config.py` は `.gitignore` に含まれており、機密情報がGitにコミットされることを防いでいます
- チャンネルアクセストークンとシークレットは機密情報として管理してください
- 本番環境では環境変数を使用することを推奨します

## ⚠️ 注意事項

1. **レート制限**: LINE APIには送信頻度の制限があります
2. **料金**: メッセージ送信には料金が発生する場合があります
3. **HTTPS必須**: Webhook URLはHTTPSである必要があります
4. **テスト環境**: 本格運用前に十分なテストを行ってください

## 🐛 トラブルシューティング

### よくある問題

1. **401 Unauthorized**
   - チャンネルアクセストークンの確認
   - トークンの有効期限確認

2. **403 Forbidden**
   - ユーザーIDの確認
   - ボットの友達追加確認

3. **ngrok同時セッション制限**
   - 既存セッションの終了
   - ngrokダッシュボードでの確認

4. **HTTPS URL要求**
   - ngrokまたは外部ホスティングの使用
   - Google Apps Scriptの利用

## 📚 参考資料

- [LINE Messaging API 公式ドキュメント](https://developers.line.biz/ja/docs/messaging-api/)
- [LINE Bot SDK for Python](https://github.com/line/line-bot-sdk-python)
- [LINE Developers Console](https://developers.line.biz/console/)
- [ngrok公式ドキュメント](https://ngrok.com/docs)
- [Google Apps Script公式ドキュメント](https://developers.google.com/apps-script/)

## 🎉 次のステップ

基本的な機能が動作したら、以下の機能を追加してみてください：

- 画像・動画メッセージの送信
- 位置情報の送信
- スタンプメッセージの送信
- リッチメニューの作成
- データベース連携
- 自動応答機能

## 📄 ライセンス

このプロジェクトは学習・開発目的で作成されています。

## 🤝 サポート

問題が発生した場合は、以下の順序で確認してください：

1. `LINE_MESSAGING_API_PROGRESS.md` の進捗状況
2. `LINE_SETUP_GUIDE.md` の詳細ガイド
3. LINE Developers Consoleのドキュメント
4. コミュニティフォーラム

---

**最終更新**: 2025年7月27日  
**バージョン**: 1.0.0  
**ステータス**: 開発中（ngrok同時セッション制限エラー解決中）
