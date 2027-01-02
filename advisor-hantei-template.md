# Claude Code アドバイザー判定テンプレート（判定表＋チェック表）

コピーして、自分の答えを入れて使ってください。
出典：Claude公式変更ログ「Claude Code の試験運用版アドバイザーは1月に無効になります」（2027-01-02時点）
https://claude.com/ja/changelog/claude-code-advisor-turns-off-by-default
Claude Code Docs「advisor ツールで難しい判断をエスカレートする」
https://code.claude.com/docs/ja/advisor
Claude Help Center「Holiday 2026 usage promotion」
https://support.claude.com/en/articles/19096155-holiday-2026-usage-promotion

## 判定表

- 判定1：アドバイザーを使っていますか
  - 設定方法は /advisor、advisorModel、--advisor の3つです
  - 使っていなければ、2027年1月5日UTCに何も変わりません
  - 自分の設定（覚えがある／ない）：
  - 答え（使っている／使っていない）：

- 判定1の続き：使っている場合、移し先はどれですか
  - 候補1：/modelで単一の強力なモデルへ寄せる
  - 候補2：より高性能なモデルを使うサブエージェントにセカンドオピニオンを頼む
  - 候補3：環境変数で再オンする（下の条件を先に見る）
  - 選んだ移し先：

- 環境変数で再オンする場合の条件
  - CLAUDE_CODE_ENABLE_DEPRECATED_ADVISOR を 1 に設定してからClaude Codeを再起動します
  - Claude Code v2.1.353以降が必要です
  - アドバイザー呼び出しはプランの使用量上限にカウントされるか、課金対象になります
  - 自分のバージョン：
  - 使用量カウント／課金を受け入れるか（はい／いいえ）：

- 判定2：利用枠2倍の残りを何に使いますか
  - 半分計算は日本時間2027年1月4日9時までです。枠自体は増えず、使った分が5時間枠・週間枠に対して半分で数えられます
  - 対象はPro・Max・Ultra・Team・シート制Enterpriseです。無料プランは対象外です
  - 自分のプラン名：
  - 1月4日9時までにやる設定整備：

- 判定3：設定が古くなっていませんか
  - CLAUDE.mdは200行以下ですか（現在の行数：　）
  - SKILL.mdは500行未満ですか（現在の行数：　）
  - advisorModelなど古い指定が残っていませんか
  - 直すもの（1つだけ）：

## 期限のメモ

- アドバイザーのオフ：2027年1月5日UTC（ClaudeサブスクリプションおよびAnthropic Consoleアカウント。日本時間の正確な時刻は公式に記載がありません）
- AWS Marketplace経由で請求されるEnterprise組織：2027年1月20日UTC
- Claude Platform on AWSおよびClaude Models on Google Cloud（Anthropic managed）：Claude Code v2.1.353以降で2027年1月20日UTC
- 利用枠2倍（半分計算）：日本時間2027年1月4日9時まで

## チェック表（休み明けの前に）

- [ ] /advisorやadvisorModel、--advisorで設定した覚えがあるか分かった
- [ ] 使っている場合、移し先を3つのどれかに決めた
- [ ] 再オンする場合は環境変数とv2.1.353以降を確認した
- [ ] 利用枠2倍の対象プランか分かった
- [ ] 1月4日9時までにやる設定整備を決めた
- [ ] CLAUDE.mdが200行以下か見た
- [ ] SKILL.mdが500行未満か見た
- [ ] 終わりの条件を1行で決めて記録した

## 終わりの条件（1行）

- 今日の終わりの条件：
- 次に試したいこと：
