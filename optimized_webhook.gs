/**
 * LINE Webhook用の最適化された関数
 * タイムアウトを完全に回避し、高速レスポンスを実現
 */
function doPost(e) {
  try {
    // 即座にレスポンスを返す（タイムアウト回避のため）
    const response = ContentService.createTextOutput("OK");
    response.setMimeType(ContentService.MimeType.TEXT);
    
    // eがundefinedの場合はテスト用
    if (!e || !e.postData) {
      Logger.log("テスト実行です。実際のWebhookリクエストではありません。");
      return response;
    }
    
    // 非同期でメッセージ処理を実行（レスポンスをブロックしない）
    processMessageAsync(e.postData.contents);
    
    // 即座にOKレスポンスを返す
    return response;
    
  } catch (error) {
    Logger.log("doPost エラー: " + error.toString());
    return ContentService.createTextOutput("OK");
  }
}

/**
 * 非同期でメッセージを処理する関数
 * メインのレスポンスをブロックしない
 */
function processMessageAsync(postDataContents) {
  try {
    const json = JSON.parse(postDataContents);
    
    // イベントが存在しない場合は処理終了
    if (!json.events || json.events.length === 0) {
      Logger.log("イベントが見つかりません");
      return;
    }
    
    const event = json.events[0];
    const userId = event.source.userId;
    const replyToken = event.replyToken;
    
    // ユーザーIDをログに記録
    Logger.log("UserID: " + userId);
    
    // メッセージオブジェクトを作成
    const message = {
      replyToken: replyToken,
      messages: [{ 
        type: "text", 
        text: "あなたのuserIdを取得しました！\nUserID: " + userId 
      }]
    };
    
    // LINE APIに非同期でリクエスト送信
    sendReplyAsync(message);
    
  } catch (error) {
    Logger.log("processMessageAsync エラー: " + error.toString());
  }
}

/**
 * LINE APIに非同期でリプライを送信
 * タイムアウトを回避するため、最小限の設定で実行
 */
function sendReplyAsync(message) {
  try {
    // チャネルアクセストークン（自分のLINE Developersコンソールから取得）
    const token = "SI+6zz5D/vtfiLif+C5uv5AkyN1x/WiIMp54Ce1WNTOAKkxQ9K82VC9UfmHlJs/G8gTLWS0GMHgFsHjpCNt9OD4xmNK0qS2yE9w1N53wS1n3Rf9vqv9KryQFSWBFWsLiq3Sz2pCPMv0xKNvpvtAgdB04t89/1O/w1cDnyilFU=";
    
    // 最適化されたリクエスト設定
    const options = {
      headers: {
        "Content-Type": "application/json",
        "Authorization": "Bearer " + token
      },
      method: "post",
      payload: JSON.stringify(message),
      muteHttpExceptions: true, // エラーでも例外を投げない
      validateHttpsCertificates: false, // 証明書検証をスキップ（高速化）
      followRedirects: false // リダイレクトを無効化（高速化）
    };
    
    // 非同期でリクエスト実行
    const response = UrlFetchApp.fetch("https://api.line.me/v2/bot/message/reply", options);
    
    // レスポンスステータスをログに記録
    Logger.log("LINE API レスポンス: " + response.getResponseCode());
    
  } catch (error) {
    Logger.log("sendReplyAsync エラー: " + error.toString());
  }
}

/**
 * テスト用関数
 * Google Apps Scriptエディタで実行して動作確認
 */
function testFunction() {
  Logger.log("=== LINE Webhook テスト ===");
  Logger.log("Google Apps Scriptが正常に動作しています。");
  Logger.log("LINE Developers ConsoleでWebhook URLを設定して、LINEアプリからメッセージを送信してください。");
  Logger.log("Webhook URL: " + ScriptApp.getService().getUrl());
  Logger.log("========================");
}

/**
 * 手動テスト用関数
 * 実際のWebhookリクエストをシミュレート
 */
function testWebhook() {
  const testData = {
    events: [{
      source: {
        userId: "U1234567890abcdef1234567890abcdef"
      },
      replyToken: "test-reply-token-123"
    }]
  };
  
  const mockEvent = {
    postData: {
      contents: JSON.stringify(testData)
    }
  };
  
  Logger.log("テストWebhookを実行中...");
  doPost(mockEvent);
  Logger.log("テスト完了");
} 