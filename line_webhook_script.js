function doPost(e) {
  try {
    // eがundefinedの場合はテスト用
    if (!e || !e.postData) {
      Logger.log("テスト実行です。実際のWebhookリクエストではありません。");
      return ContentService.createTextOutput("OK");
    }
    
    const json = JSON.parse(e.postData.contents);
    const userId = json.events[0].source.userId;

    // ログに表示（あとで表示確認できる）
    Logger.log("UserID: " + userId);

    // 応答メッセージ（BotがLINE上で返信する内容）
    const replyToken = json.events[0].replyToken;
    const message = {
      replyToken: replyToken,
      messages: [{ type: "text", text: "あなたのuserIdを取得しました！" }]
    };

    // チャネルアクセストークン（自分のLINE Developersコンソールから取得）
    const token = "SI+6zz5D/vtfiLif+C5uv5AkyN1x/WiIMp54Ce1WNTOAKkxQ9K82VC9UfmHlJs/G8gTLWS0GMHgFsHjpCNt9OD4xmNK0qS2yE9w1N53wS1n3Rf9vqv9KryQFSWBFWsLiq3Sz2pCPMv0xKNvpvtAgdB04t89/1O/w1cDnyilFU=";

    UrlFetchApp.fetch("https://api.line.me/v2/bot/message/reply", {
      headers: {
        "Content-Type": "application/json",
        "Authorization": "Bearer " + token
      },
      method: "post",
      payload: JSON.stringify(message)
    });

    return ContentService.createTextOutput("OK");
    
  } catch (error) {
    Logger.log("エラー: " + error.toString());
    return ContentService.createTextOutput("OK"); // エラーでも200を返す
  }
}

// テスト用関数
function testFunction() {
  Logger.log("Google Apps Scriptが正常に動作しています。");
  Logger.log("LINE Developers ConsoleでWebhook URLを設定して、LINEアプリからメッセージを送信してください。");
} 