# LINE Messaging API セットアップガイド

このガイドでは、LINE Messaging APIを使ってPythonでメッセージを送信する機能を設定する手順を説明します。

## 📋 必要なもの

1. LINEアカウント
2. LINE Developers Consoleへのアクセス
3. Python 3.7以上
4. インターネット接続

## 🚀 セットアップ手順

### ステップ1: LINE Developers Consoleでチャンネルを作成

1. [LINE Developers Console](https://developers.line.biz/console/) にアクセス
2. LINEアカウントでログイン
3. 「新規プロバイダー作成」をクリック
4. プロバイダー名を入力して作成
5. 「Messaging API」を選択してチャンネルを作成
6. チャンネル名、説明、アイコンを設定
7. 利用規約に同意して作成

### ステップ2: チャンネルアクセストークンを取得

1. 作成したチャンネルの詳細ページに移動
2. 「Messaging API設定」タブをクリック
3. 「チャンネルアクセストークン（長期）」をコピー
4. このトークンを `line_config.py` の `CHANNEL_ACCESS_TOKEN` に設定

### ステップ3: チャンネルシークレットを取得

1. 同じページの「基本設定」タブをクリック
2. 「チャンネルシークレット」をコピー
3. このシークレットを `line_config.py` の `CHANNEL_SECRET` に設定

### ステップ4: ユーザーIDを取得

1. LINEアプリで作成したボットを友達追加
2. ボットにメッセージを送信
3. LINE Developers Consoleの「Messaging API設定」で「Webhook URL」を設定
4. Webhookイベントを確認してユーザーIDを取得
5. または、以下の方法でユーザーIDを取得：
   - ボットにメッセージを送信
   - LINE Developers Consoleの「Messaging API設定」で「応答メッセージ」を有効化
   - テストメッセージを送信してユーザーIDを確認

### ステップ5: Python環境のセットアップ

1. 仮想環境を作成（推奨）：
```bash
python -m venv .venv
```

2. 仮想環境を有効化：
```bash
# Windows
.venv\Scripts\activate

# macOS/Linux
source .venv/bin/activate
```

3. 必要なライブラリをインストール：
```bash
pip install -r requirements.txt
```

### ステップ6: 設定ファイルの編集

`line_config.py` ファイルを開いて、以下の情報を設定：

```python
# LINE Developers Consoleで取得したChannel Access Token
CHANNEL_ACCESS_TOKEN = "SI+6zz5D/vtfiLif+C5uv5cAkyN1x/WiIMp54Ce1WNTOAKkxQ9K82VC9UfmHlJs/G8gTLWS0GMHgFsHjpCNt9OD4xmNK0qS2yE9w1N53wS1n3Rf9vqv9KryQFSWBFWsLiq3Sz2pCPM0v0xKNvpvtAgdB04t89/1O/w1cDnyilFU="

# LINE Developers Consoleで取得したChannel Secret
CHANNEL_SECRET = "ef491401bae2b67e125410f8485e632e"

# 送信先のユーザーID
USER_ID = "json.events[0].source.userId;"
```

## 🎯 使用方法

### 基本的なメッセージ送信

```bash
python line_send_message.py
```

このコマンドを実行すると、サンプルメッセージが送信されます。

### インタラクティブなメッセージ送信

```bash
python line_interactive.py
```

このコマンドを実行すると、対話的にメッセージを入力して送信できます。

## 📝 コードの説明

### `line_send_message.py`
- 基本的なテキストメッセージ送信機能
- エラーハンドリング付き
- 成功/失敗の判定機能

### `line_interactive.py`
- ユーザーが対話的にメッセージを送信
- 送信前の確認機能
- 終了コマンド対応

### `line_config.py`
- LINE APIの設定情報を管理
- セキュリティのため、このファイルはGitにコミットしないでください

## ⚠️ 注意事項

1. **セキュリティ**: `line_config.py` に含まれるトークンやシークレットは機密情報です
2. **レート制限**: LINE APIには送信頻度の制限があります
3. **料金**: メッセージ送信には料金が発生する場合があります
4. **テスト**: 本格運用前に十分なテストを行ってください

## 🔧 トラブルシューティング

### よくあるエラーと対処法

1. **401 Unauthorized**
   - チャンネルアクセストークンが正しく設定されているか確認
   - トークンが有効期限切れでないか確認

2. **403 Forbidden**
   - ユーザーIDが正しく設定されているか確認
   - ボットが友達追加されているか確認

3. **ModuleNotFoundError**
   - `pip install -r requirements.txt` を実行
   - 仮想環境が有効化されているか確認

## 📚 参考資料

- [LINE Messaging API 公式ドキュメント](https://developers.line.biz/ja/docs/messaging-api/)
- [LINE Bot SDK for Python](https://github.com/line/line-bot-sdk-python)
- [LINE Developers Console](https://developers.line.biz/console/)

## 🎉 次のステップ

基本的なメッセージ送信ができたら、以下の機能を追加してみてください：

- 画像メッセージの送信
- 位置情報の送信
- スタンプメッセージの送信
- Webhookを使った受信機能
- リッチメニューの作成

お困りの際は、LINE Developers Consoleのドキュメントやコミュニティフォーラムを参照してください。 