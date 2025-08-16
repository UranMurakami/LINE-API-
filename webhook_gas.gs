function doPost(e) {
  try {
    // リクエストボディを取得
    var body = e.postData.contents;
    var data = JSON.parse(body);
    
    // ログに出力
    Logger.log("📥 受信したリクエスト:");
    Logger.log("   ボディ: " + body);
    
    // LINE Messaging APIのイベントを処理
    if (data.events && data.events.length > 0) {
      var event = data.events[0];
      
      // ユーザーIDを取得
      if (event.source && event.source.userId) {
        Logger.log("👤 ユーザーID: " + event.source.userId);
      }
      
      // メッセージイベントの場合
      if (event.type === 'message') {
        Logger.log("💬 メッセージ: " + event.message.text);
      }
    }
    
    // 200 OKを返す
    return ContentService.createTextOutput("OK");
    
  } catch (error) {
    Logger.log("❌ エラー: " + error.toString());
    return ContentService.createTextOutput("OK");
  }
}

function doGet(e) {
  return ContentService.createTextOutput("Webhook Server is running!");
} 