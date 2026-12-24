# MIA メディア（The Sake Wire）HANDOFF

## 🔵 2026-12-02〜 常駐 Mac の「MIA」セッション（いまの正・まずここ）
- 旧体制（クラウドの mia-media・MIA-mgr ほか）は 12/1 で終了。MADE IN AKITA 全体を常駐 Mac（メイン Mac）の「MIA」セッション 1 本が持つ。入口は claude-workspace の `project/mia/ops/README.md`（自動化の一覧は `INVENTORY.md`）
- 毎朝の記事作成は **この Mac の予定タスク `mia-sakewire-daily`（06:37 JST）** が `~/mia-media` で `cloud/daily.py` を実行（本文の控え claude-workspace `project/mia/ops/scheduled_tasks/sakewire-daily.md`）。クラウドの trig_01Gd1qoD5CNddjjSM8tKkb62 は 12/2 に無効化（消していない）
- 🔴 2026-12-24〜 死活監視 `infra/otacon_hub/mia_watch.py`（claude-workspace）が otacon-hub の /mia から 1 時間ごとに、ニュース 36h・記事 48h・X/IG/Threads 24h・Buffer 接続を見て #cockpit＋スマホに知らせる。ニュースは Grok が保存先フォルダを作り直すので、daily.py はフォルダを問わず MIA-NEWS_*.json を読む（12/15〜12/24 に取りこぼして 5 日止まった）
- SNS 投稿は Cloud Run otacon-hub の `POST /mia`（Scheduler otacon-hub-mia・10 分ごと・本体 claude-workspace `infra/otacon_hub/mia_sns.py`）。11/27〜12/2 は巡回全停止で止まっていた（12/2 再開）
- 下の「2026-11-19〜」の節はクラウド時代の記録（セッション ID・send_message・ask_otacon の経路は古い）

## 🟢 2026-11-19〜 クラウドの専用セッション mia-media（まずここを読む）
- このセッションは **mia-media**: The Sake Wire（sakewire.com）の毎朝の記事作成・公開・SNS 投稿の監視、sakewire.com 側の SEO／AI 検索対策（llms.txt・robots・JSON-LD・蔵元ページの受賞歴）。11/19 に MIA-mgr のセッションから独立
- 上位: MIA-mgr（claude-workspace `project/mia/HANDOFF.md`・セッション session_01WJxMgpND9B1BqEaX9JWYsT）。EC（Shopify・made-in-akita.com）は mia-ec（`project/mia/ec/HANDOFF.md`）
- 久保さんへの確認は `python3 infra/otacon_hub/ask_otacon.py --case "mia-media" --kind ask "<1 問>"`（claude-workspace で実行）。自分の返答で久保さんに質問しない。**成功時の報告はしない**
- 記録: このファイルの「## 作業記録（クラウド）」に 1 行足して commit・push（mia-media リポジトリ）。MIA 全体に関わる変化は MIA-mgr に send_message で 1 行

### 毎朝の記事作成（06:37 JST）
- `python3 cloud/daily.py`（手順は先頭の説明）: Drive「MIA-NEWS（Grok 自動収集）」1E9_QnNhULd9KkEfMqxlEwQPxzhZ9Gvuk の MIA-NEWS_YYYYMMDD.json → 公開済み md で使用済み判定 → Sonnet で重複判定 → 最大 3 本を Opus で執筆 → Notion → publish_batch（再レビュー・4 言語翻訳・ビルド・push）→ sns_texts
- 実行の仕方: `python3 cloud/daily.py > <scratchpad>/daily_<日付>.log 2>&1` をバックグラウンドで → 公開 slug ごとに https://sakewire.com/en/<slug>/ が 200 か確認 → 成功なら返答は「完了」の 1 語だけ。失敗時は直せるもの（コード不具合）は直して push・再実行（公開済みかを先に確認し二重公開しない）、直せないもの（ログイン切れ・権限・外部停止）はここに 1 行＋MIA-mgr に send_message
- 定期実行は **このセッションに届く** 形にする（別セッションや毎回新規セッションに飛ばす方式は push 権限が付かず失敗した・11/12）。11/19〜 このセッション（session_01WJxMgopjZ6UU3rzyqzaB2E）宛の trig_01Gd1qoD5CNddjjSM8tKkb62。11/18 までは MIA-mgr のセッションで受けていた（旧 trig_01FKqQhFgtnF87j8kWDVpzko・削除済み）
- ニュースは Grok の自動実行「酒News」（毎朝 05:00・久保さんの Grok アカウント）。Drive に JSON が無い日は「候補なし」で正常終了
- シークレット（名前だけ）: 環境変数 GCP_SM_SA_KEY_JSON、SM の mia-notion-token・unsplash-access-key・pexels-api-key・GDRIVE_READONLY_TOKEN_JSON。gcloud は `env -u CLOUDSDK_AUTH_ACCESS_TOKEN`

### SNS（自動・監視だけ）
- 投稿は claude-workspace の `infra/mia_sns/mia_sns.py`（Otacon ハブ・Cloud Run の /tick から呼ばれる。状態は Firestore mia_sns/state）。Notion「MIA SNS投稿管理」でステータス=投稿済み かつ投稿文がある行を古い順に出す
- IG @thesakewire のログイン ID はユーザー名 thesakewire（登録メール thesakewire@danshiko.com＝グループで tkubo@ の受信箱に届く。確認コードもここ）。パスワードはリポジトリ・SM に無い
- X @TheSakeWire・IG @thesakewire は Buffer 経由（SM buffer-api-key・GraphQL https://api.buffer.com）、Threads は API 直（SM threads-access-token・20 日ごとに自動延長）
- 止まったときの見方: Buffer の lost authorization → 久保さんに Buffer でチャネル再接続を ask、戻しは claude-workspace `project/mia/tools/reset_ig_lostauth.py --apply`。Threads が止まる主因は「流す記事が尽きた」
- ハブのコード修正後の再デプロイは Otacon に頼む（自分でデプロイしない）

### 約束事
- 画像は AI 生成しない（引用 → フリー素材 → 無ければ画像なし）。有料ストックは契約しない
- 量産（batch_past.sh 等）は久保さんの指示があるときだけ
- API キー・トークンをリポジトリに書かない。対外送信はしない
- 下の「Sub 時代」の launchd・secrets.env・run_daily.sh の記述は歴史。クラウドでは使わない

## 作業記録（クラウド）
- 2026-11-25 11/24 06:37 JST の定期実行の通知が 11/25 分と同時に 1 日遅れで届いた（11/24 の記事作成は欠け）。取り戻しの 2 回実行はせず 11/25 分の 1 回だけ実行（3 本公開）
- 2026-11-21 GSC「重複: Google が別の正規ページを選択」（MIA-mgr 経由・久保さん依頼）: 該当は https://sakewire.com/en/ の 1 件（初検出 11/14）。原因は言語振り分けだけの / が canonical なしでサイトマップに入り /en/ と重複扱い。11/20 の再クロールで /en/ は正規＝自身に戻り登録済み。再発防止（ed0852c）: / の canonical を /en/・サイトマップから除外・title を The Sake Wire、全ページに hreflang x-default（en）。GSC で「修正を検証」開始（11/20）。参考: 未登録の内訳は「検出 - インデックス未登録」748・「クロール済み - インデックス未登録」22（新しいサイトのクロール待ちが主）。GSC は常駐ブラウザ（Office Mac）の u/0 で見られる
- 2026-11-20 Sub 復活で Sub 時代の launchd（mia-sns-post ほか）が動いた件の確認（MIA-mgr 依頼）: 11/19 00:00Z 以降の投稿は X 3・Threads 3（どちらも 11/19 公開の 3 本が 1 回ずつ・二重なし）、IG は Buffer に 10 回送られ全件エラー（IG に出たのは 0 本・二重なし）。IG のエラーは「lost authorization」で 11/19 04:10Z から。11/18 20:08Z の IG パスワード変更で Buffer の接続が切れたとみられる → Buffer で IG チャネルの再接続を #cockpit で依頼（w6pnu9vt）。Mac で戻す launchd は無し（MIA-mgr の見立てどおり）
- 2026-11-19 未投稿 IG のカード作り直し完了（229 本・全件 写真あり・重複なし）。写真の在庫 sns/photo_pool.json の未使用: 日本酒 75・ビール 21・ウイスキー 22・焼酎 9・ワイン 15・ジン 4・泡盛 6・梅酒 6。減ったら `python3 sns/build_photo_pool.py sake=<総数>` で積み増し（検品通過率 約 12〜25%）
- 2026-11-19 06:37 の日次: 3 本公開（雪の茅舎 全米歓評会・輿水精一 食の至宝・岸和田の熟成庫）。同じ実行の 2 本が同じヒーロー、1 本がヒーローなし → 差し替え（f361189）。原因（同じ実行の原稿が重複判定に入らない・hero_query の wine に引っぱられ酒の種類を誤判定・ウイスキー写真がスコッチ銘柄で全滅）を修正。IG カード用の検品済み写真の在庫 sns/photo_pool.json を build_photo_pool.py で積み増し中（検品通過率 約 12%）
- 2026-11-19 久保さん「今すぐデプロイしていいよ」（otacon-hub・main b7ab698）。mia-media からのデプロイ（SM google-drive-operate-sa-key の SA に切り替え）はセッションの安全判定で不可 → Otacon 受付に承認を中継（t1ZxZJ6a）。デプロイは Otacon 本体待ち
- 2026-11-19 久保さん「媒体は更新されているのに SNS がアラインしていない」: X・Threads はサイトの 11/17 分まで投稿済み。IG だけ未投稿 282 本（11/8〜18 の磯蔵ループで詰まり、在庫は古い順なので新着が最後尾）。mia_sns をサイト公開 3 日以内は新しい順で先・残りは古い順に変更（claude-workspace 0a8fb39・ブランチ・再デプロイ待ち）。カードの作り直しも同じ順に変更（c2d2023）して再開
- 2026-11-19 久保さん「サムネが無い・全く一緒、にならないように」: 記事 505 本中ヒーローなし 96・同じ写真の使い回し 41 組 180 本（11/12 以降も無し 11・重複 3 組）、IG カードは写真が無いと文字だけになっていた。対応（dbf042d）: write/photos.py（使用済み写真の一覧・重複なしの選び方）、新記事のヒーローは固有の検索語→酒の種類の汎用写真の順で必ず 1 枚（AI 生成の分岐は削除）、IG カードは sns/card_photo.py で文字だけ・重複を作らない（台帳 sns/card_photos.json）、検品に汎用写真モード（stock.VET_GENERIC）。未投稿 IG 281 本のうち 238 本のカードを sns/retrofit_cards.py で投稿順に作り直し中。mia_sns 側の『カードがある行だけ IG に出す』は claude-workspace 8ded85d（ブランチ・再デプロイ待ち）。サイト上の過去記事のヒーロー（重複・なし）は未着手
- 2026-11-19 IG状態「失敗」で Buffer ID に ig が 2 本ある 55 行を照合: 全件 1 本目＝認可切れエラー・2 本目＝投稿済みで重複なし。Notion の IG状態を投稿済み＋IG投稿URL に直した。IG の重複は磯蔵 1 件（39 本）だけ
- 2026-11-19 mia_sns 修正は claude-workspace main b697c7d（MIA-mgr が cherry-pick）。再デプロイは Otacon 本体の作業で、受付から本体へは届かない → #cockpit で久保さんに再デプロイの可否を確認中。デプロイまでは IG状態 空・Buffer ID に古いエラー ID が残る 111 行で同じ連投が起きうる（Notion 一括修正はセッションの安全判定で不可）
- 2026-11-19 IG @thesakewire に磯蔵（2026-10-05-isokura-…-8-percent）が 40 回投稿されていた件: 原因は mia_sns.py が Buffer ID の先頭（11/3 の認可切れエラー）を毎回読み「未送信に戻す→6h 後に再投稿」を 11/8〜11/18 に繰り返したこと。IG の送信待ちはこの 1 行で詰まり、他の記事は 11/8 以降 IG に出ていない。Notion の行を投稿済みに直してループ停止、コード修正は claude-workspace 8e047bf（再デプロイは Otacon に依頼）。削除 39 本の一覧は sns/ig_duplicates_isokura_20261119.md。常駐ブラウザは IG 未ログインで削除は未了（久保さんに確認中）
- 2026-11-19 毎朝 06:37 JST の定期実行をこのセッション宛に作り直し（trig_01Gd1qoD5CNddjjSM8tKkb62）、MIA-mgr 宛の旧 trig_01FKqQhFgtnF87j8kWDVpzko を削除。~/mia-media → /home/user/mia-media のリンク作成
- 2026-11-19 専用セッションとして独立（MIA-mgr から引き継ぎ）
- 2026-11-12〜18 MIA-mgr のセッションで毎朝 cloud/daily.py を実行（毎日 0〜3 本公開）
- 2026-11-11 AI 検索対策: sakewire.com を GSC 登録・sitemap 送信、IndexNow で 2,427 URL、蔵元ページに受賞歴（出典つき）と Organization＋award の JSON-LD、llms.txt に受賞要約（e65b1ba）
- 2026-11-08 llms.txt・robots.txt（AI クローラー許可）・全ページ JSON-LD（b543cbb）、全ページのフッターと llms.txt から made-in-akita.com/for-eu-importers へリンク（98fe54e）

---
（以下 Sub 時代の記録）

最終更新: 2026-10-07（PL セッション）。

**体制（2026-10-25〜）: このセッションは mia-media。上位は mia-mgr（~/work/Python/project/mia/HANDOFF.md）。Shopify EC は mia-ec（~/work/Python/project/mia/ec/HANDOFF.md）に移管。質問・確認は mia-mgr へ。**

## 2026-10-10 再開: 久保さんの直接指示で毎朝の記事作成（com.danshiko.mia-journal）を enable＋bootstrap。量産はまだ（指示待ち）。

## 🟡 保留中（2026-10-07 久保さん指示・Otacon 経由）→ 10/10 に記事作成は再開
「MIA の件は来週火曜の前にトークンが余ったら一気にやるので、置いておいていい」→ **10/13（火）の前まで保留**。
- 新しい作業・上申はしない。久保さんへの確認も出さない（必要なものはこの HANDOFF に溜める）。再開は久保さんが声をかけたとき。
- 毎朝の記事作成 `com.danshiko.mia-journal` は Otacon が bootout＋disable 済み。再開時に bootstrap/enable が必要。
- 承認の見張り `com.danshiko.mia-journal-approve` は稼働のまま（承認が無ければ何もしない）。
- Unsplash「Apply for production」の #cockpit 依頼は閉じた（申請ページ・常駐ブラウザ tab18 はそのまま）。再開時にもう一度 Otacon から出す。

### 再開時に久保さんへ出すもの（溜め）
1. Unsplash の「Apply for production」を押してもらう（準備済み）。
2. 確認待ちの下書き 約300本のレビュー。
久保さんへの確認は必ず Otacon 経由（~/work/Python/CLAUDE.md「指示系統」）。

## 2026-11-12〜 クラウド運用（Sub 停止後）
- 毎日の記事作成は `cloud/daily.py`（説明は先頭）。毎朝 06:37 JST に claude.ai の定期実行（The Sake Wire 日次記事作成・trig_01FKqQhFgtnF87j8kWDVpzko）が MIA-mgr のクラウドセッション（session_01WJxMgpND9B1BqEaX9JWYsT）に届き、そこで実行する。新しいセッションや別セッションに飛ばす方式は、リポジトリへの push 権限が付かず失敗した（11/12 確認）。上の run_daily.sh・launchd の記述は Sub 時代のもの
- ニュースは Grok の自動実行「酒News」（毎朝 05:00 JST）が Drive「MIA-NEWS（Grok 自動収集）」に MIA-NEWS_YYYYMMDD.json を置く
- data/ は持ち越さない。使用済み判定は公開済み md（sourceUrl・sources・sourceTitle）から毎回作る＋Sonnet で同じ出来事を外す
- SNS 投稿は claude-workspace の infra/otacon_hub/mia_sns.py（Cloud Run の Otacon ハブ）。Notion で ステータス=投稿済み かつ投稿文がある行を古い順に出す
- カード画像は chromium（/opt/pw-browsers/chromium）で描く

## 現在の運用（Sub 時代）
- 記事: 毎朝 05:30 `run_daily.sh` が1本書く（10/7〜10/9 停止、10/10 再開） → Notion「確認待ち」＋ Slack レビュー依頼。量産（`batch_past.sh`）は久保さんの指示があるときだけ（`MIA_DEADLINE` で締切指定可）。
- 公開: `sns/approve_watch.py`（launchd 15分毎）が Notion「承認」を拾い `publish.py` で翻訳→ビルド→push。
  - Slack スレッド巡回は1回40本まで（429 対策, 2026-10-07）。
  - Notion 読み戻し時に画像クレジット（Unsplash リンク等）を元原稿から復元。
  - トップ画像キャプションも各言語に翻訳（`hero_alt`）。以前は全言語に日本語が出ていた。

## SNS（2026-10-07 すべて停止）
- `approve_watch.py`: `X_POST_ENABLED` / `IG_POST_ENABLED` / `THREADS_POST_ENABLED` = False。
  - X: 久保さん「いったん不要」。IG・Threads: 久保さんがアカウントを削除。
- launchd `com.danshiko.mia-ig-refresh` / `com.danshiko.mia-threads-refresh` は bootout＋disable（plist・スクリプトは残置）。
- 再開は久保さんの指示が出てから（Otacon 経由）。

## 画像の方針
- AI 生成は停止（`write/genimg.py` は `MIA_ALLOW_GEN=1` のときだけ）。2026-10-06 久保さんが 369 枚を見て「全般に品質が悪い」。
- 使うのは 引用（プレス・公式SNS・YouTube）→ フリー素材（Pexels / Unsplash / Pixabay / Openverse 経由の Flickr・Wikimedia）。無ければ画像なし。
- 有料ストックは契約しない（2026-10-07 回答 C）。
- 検品（Opus）: 実写はラベル・銘柄名が読めても可（別の蔵の銘柄は NG）。AI っぽい画像は NG。
- Unsplash: 規約対応済み（download_location 通知、撮影者＋Unsplash リンク付きクレジット）。本番申請は久保さん本人が送信。

## 未完了
- Unsplash 本番申請: 2026-10-07 フォーム準備完了（スクショ添付済み・常駐ブラウザ tab18）。久保さんが「Apply for production」を押す待ち（Otacon に連絡済み）。通ったら 50→1,000 回/時。
- 公開まわりの修正（2026-10-07）: publish.py の run() が cwd 二重指定で毎回落ちていた／approve_watch が Slack 429 で落ちていた → どちらも修正、湖の誉で公開確認済み。
- 確認待ちの下書き 約300本（Notion）。

## 2026-10-10〜12 の作業記録
- sakewire フォント G（英語 Fraunces＋Source Serif 4／日本語 Noto Sans JP）公開。OGP 既定画像も同じ書体で作り直し（2026-10-12）。
- ストック全153件を量産（10/10, 160本）。確認待ちは約470本。
- 画像点検ツール `write/audit_media.py`、穴埋め `write/fill_gaps.py`（引用→Opus検品フリー素材、AI生成なし、`FILL_RETRY=1` で一般的な被写体で再挑戦、Notion 手直しページはスキップ）。
- Shopify: About ページを新セクション `mia-about` で作り直し → 下書きテーマ「Horizon v5 (about page)」191919096132（**久保さんが公開待ち**）。推測URLの404に301リダイレクト23件追加（/collections/beer→craft-beer ほか、2026-10-12）。
- レビュー指摘の確認: Privacy の "Poricy" はショップ・ブランドサイトどちらにも無し（誤指摘）。フッターの「Locations: Shibuya · Fukuoka · Amsterdam」はショップのテーマに実在（ワイヤー由来）→ 正しいかは久保さん判断。
- 画像の穴埋め完了（2026-10-14 09:00）: 確認待ち469本で トップ画像なし 122→77本、画像のない見出し 424→226か所 / 1,396。AI画像0・リンク切れ0。10/12 の初回は使用上限で2回とも途中停止 → 10/14 に再開して完走。

## SNS 計画 v3（2026-10-20）
- 本文: docs/sns_ops_v3.md ／ Claude Doc https://claude.ai/code/artifact/0a7a6d26-dad8-4611-8a54-af9ca526716e
- 久保さんの回答待ち（Otacon が #cockpit に出した 7 問）: B1 X API クレジット購入（今は 402 credits depleted で投稿も計測も不可）／B2 IG @thesakewire 存続 or 再作成・@made_in_akita の Meta 接続／C1 MIA の X → **運用しない（10/20 久保さん直接決定）**／C2 MIA 開始 11/2 週・リール→カルーセル／C3 Sake Wire は記事承認＝投稿承認／C4 金曜の「今週の3本」／C5 岩田さんの役割。
- 回答後の実装順: make_cards.py（HTML→PNG テンプレ2種）→ sw_social.py → scheduler.py＋guard.py → mia_social.py（41本を再日付）→ kpi.py。
- 2026-10-20 追記: 投稿は Buffer 経由を提案中（X API クレジット不要・IG トークン管理不要・Buffer API の createPost で予約）。MIA の X なし → チャネルは3つ（Sake Wire の X・IG、MIA の IG）で Buffer 無料プランから試せる。
- 2026-10-21: 久保さん回答（#cockpit「MIA｜岩田さんの役割」）「このプロジェクト俺関係ないから追いかけなくていいです」→ MIA の上申・確認は久保さんに上げない。SNS v3 の上申（B1 X クレジット／B2 IG アカウント／C2 開始日・リール／C3 承認方式／C4 今週の3本／C5 岩田さんの役割）は取り下げ。判断は MIA 側の当事者（岩田さん）と決める。久保さんがこのセッションで直接指示した場合はそれに従う。
- 2026-10-21: 久保さん回答（C2）「A よい」→ MIA の IG は 11/2 の週に開始、リールはカルーセルで代替（実写が撮れた週から戻す）。再日付済みカレンダー: docs/mia_calendar_v3.md／data/sns/mia_calendar_v3.json（IG 30 本、11/3〜2027-01-09）。投稿の手段（Buffer か直接 API か）と @made_in_akita の接続は未決で、決まるまで投稿は始められない。
- 2026-10-21: C3 回答「B」→ Sake Wire の X・IG は投稿ごとに承認（記事承認＝投稿承認の案は不採用）。投稿ページは Notion に「確認待ち」で作り、承認済みだけをスロットに乗せる。N 柱は3日未承認で見送り。承認者は MIA 側で決める（久保さんに上げない）。
- 2026-10-21: C4 回答「A」→ Sake Wire に金曜「今週の3本」を入れる（週1まで）。以後の SNS 運用判断は MIA 側で決める（10/21 久保さん「MIA は追いかけなくていい」）。残る未決: 投稿手段（Buffer か直接 API か）・IG アカウントの接続・承認者（いずれも MIA 側）。
- 2026-10-21: B1 回答「B　Buffer を使うで着地したはず」→ X API クレジットは買わず、投稿は Buffer 経由で確定。scheduler は Buffer API（createPost＋dueAt）に予約を入れる形で作る。久保さん本人の操作（Buffer アカウント・3チャネル接続・API キー）だけ Otacon 経由で1問。MIA の X は運用しない（10/20 決定）。
- 2026-10-21: IG @thesakewire は「A 今のアカウントを残して使う」（10/7 の削除扱いは取り消し、投稿0から運用）。Buffer に接続する。久保さん本人の Buffer 準備（アカウント・3チャネル接続・API キー）は Otacon に1問で確認中。
- 2026-10-21: Buffer 準備完了（久保さん）。API キーは Secret Manager danshikolab/buffer-api-key → secrets.env の BUFFER_API_KEY に取り込み済み。3チャネル接続を API で確認（sns/buffer_channels.json に組織・チャネル ID）。次は実装: make_cards.py → sw_social.py → buffer_client.py＋scheduler.py＋guard.py → mia_social.py（11/3 初回）→ kpi.py。新しいセッションで HANDOFF を読んでから着手するのが安い。
- 2026-10-21: 投稿の承認は Notion「MIA SNS投稿管理」だけで回す（#cockpit・Asana は使わない、久保さん決定）。流れ: PL が1投稿1行で起票→「確認待ち」→ 久保さんが「承認」/「差戻し」（理由は「承認コメント」）→ PL は「承認」だけ Buffer に予約して「予約済み」・「Buffer ID」記入 → 投稿後「投稿済み」＋「投稿URL」。差戻しは直して「確認待ち」へ。列「アカウント」（X @TheSakeWire／IG @thesakewire／IG @made_in_akita）と「Buffer ID」を追加。ビュー「SNS 確認待ち（日付順）」= https://app.notion.com/p/fdf23074b8164aa0978c880785f3238c?v=3ff3f775adf481e191a1000c430032c2 （記事レビューの Journal 行は除外）。既存の行・ビュー・列・ページ本文は触らない。久保さんへの連絡は、投稿予定日の前日までに「確認待ち」が残っているときだけ Otacon に1行。
- 2026-10-25: Notion DB に列「IGキャプション」「X投稿文（Threads共用）」を追加。MIA の IG 30本を起票（ステータス 制作中・キャプション入り・画像は未作成）。記事 479本分の投稿文は `sns/sns_texts.py`（6本ずつ Sonnet、再開可）で作るが、**この Mac の claude CLI の OAuth が切れていて未実行**。同じ原因で毎朝の記事作成も 10/23 から失敗中。久保さんが `claude` → `/login` で再ログインしたら `python3 sns/sns_texts.py` を回す。
- 2026-10-25: claude CLI 再ログイン済み（久保さん）。記事 479本すべてに「IGキャプション」「X投稿文（Threads共用）」を作成して Notion に記入（原稿 JSON の meta['sns'] にも保存）。毎朝の記事作成も復旧。IG @thesakewire のプロフィール（名前・自己紹介・リンク・カテゴリ・最低年齢18）は API で変えられないので、文面を久保さんに渡してアプリで設定してもらう。
- 2026-10-25: Notion から投稿できるようにした。列「Xに投稿」「IGに投稿」（チェック＝その投稿の承認）、「X状態」「IG状態」、「X投稿URL」「IG投稿URL」。launchd com.danshiko.mia-sns-post（5分毎）が sns/sns_post_watch.py でチェック済みの行を Buffer に即時投稿（shareNow）。記事は公開済み（ステータス投稿済み＋URL 200）になるまで「記事の承認待ち」で待つ。IG 画像は sns/make_card.py のカード（sakewire.com/sns/<slug>-ig.png、写真は自社・フリー素材のみ、無ければ文字カード）。ビュー「記事 → X・IG 投稿ボタン」https://app.notion.com/p/fdf23074b8164aa0978c880785f3238c?v=4043f775adf4815dba7b000cd115a6b8 。Buffer 下書きで X・IG とも送信テスト済み。
- 2026-10-26: 久保さん決定「レビュー不要。自分で再レビューして直して公開。記事は全部公開、ソースが古い順。SNS は古い順に順次、API 制限に注意」。
  - 公開: write/publish_batch.py（Sonnet で再レビュー＋翻訳、20本ずつビルド・push、pubDate＝ソース日付、Notion を 投稿済み＋自動レビューのメモ）。一括は 10/26 15:05 開始（477本）。毎朝 07:00 に launchd com.danshiko.mia-autopublish で新着も公開。二重起動はしない。
  - SNS: sns/sns_queue.py（見張り役 sns_post_watch.py が2分毎に呼ぶ）が公開済み記事をソースの古い順に入れる。10/26 久保さん「はやくおわらせて」で時刻枠をやめ、各サービス上限の手前の間隔に変更: X 5分・280件/24h、Threads 6分・235件/24h（API 上限250）、IG 15分・90件/24h（Graph API 上限100）。IG カードは publish_batch が記事と同じ push で作る。一括公開は --workers 5 で並列。久保さんの「ブラウザ直で」案は保留（各サービスの上限はブラウザでも同じ。常駐ブラウザは X・IG 未ログイン、Threads はログイン済み）。X・IG は Buffer、Threads は Threads API 直（Buffer 無料枠は3チャネル）。Threads トークン更新ジョブを再有効化。
  - トップは新しい30本＋「すべての記事」/archive/ ページ。
  - 1本目: 10/26 15:07 X・Threads に投稿済み（メルシャン シャルドネ）。

- 2026-10-26 22:50 久保さん「止めるな。10分に1回止まってないか確認して止まったら修正、最後まで完走」→ launchd com.danshiko.mia-publish-keepalive（StartInterval 600、publish_batch.py --batch 20 --workers 5）。単一インスタンスガードで二重起動はしない。全部公開済みになると「to publish: 0」を出すだけ。止める時は launchctl unload。Notion 502 で止まった件は sns/notion.py にリトライを入れて解消。

- 2026-10-27 09:40 SNS 障害2件。(1) X: 10/26 22:15 に51本目で X が 403「permissions error、Buffer で X を再接続」→ 以降全滅。X は pause_x で停止、失敗38本＋未送信73本のチェックを外し、再開後は 30分間隔・40本/日。**久保さんに Buffer で X チャンネルの再接続と x.com の制限確認を依頼中**。再開は `rm data/sns/pause_x`。(2) Buffer 無料プランの API 上限は **250 リクエスト/24h**（ratelimit-policy "250-in-1day"、100/15min ではない）。失敗行の再送ループで使い切り、IG も止まった。対策: 429 の Retry-After を data/sns/buffer_retry_at に書いてその時刻まで Buffer を呼ばない、予約済みの確認は送信5分後に1回（1巡回3件まで）、送信は1巡回1チャネル3件まで、IG 24分間隔・60本/日。本日 14:58 CET に解除。1投稿≒2リクエストなので無料プランでは X+IG 合計 100本/日が上限。

- 2026-10-27 09:39–09:52 **Threads 二重投稿 44件**。原因: 私が手動で sns_post_watch.py を走らせ、launchd（2分毎）の実行と同時に溜まっていた未送信行を処理した。対策済み: 見張りに単一インスタンスガード（pgrep）、Threads は1巡回1件まで。**見張りを手で走らせない**（走らせるなら launchctl unload してから）。重複の2本目以降の permalink 一覧: data/sns/threads_duplicates_20261027.txt（44行）、詳細 JSON 同名 .json。Threads API での削除は現在のトークンに threads_delete 権限がなく 403 → 久保さんに「threads_delete 付きトークン再発行」か「手動削除」を依頼中。Notion の Threads投稿URL は残す側（先に出た方）に直し済み。

## 補助金・助成金 調査（2026-10-26、久保さん指示）
- 成果物: docs/subsidies_2026-10.md ＝ Notion「補助金・助成金 調査（2026-10）MIA / The Sake Wire」 https://app.notion.com/p/4053f775adf4816db031c55c639b7426 （MADE IN AKITA プロジェクト配下、サブページ4: 国／秋田県／東京都／オランダ・EU）。
- 要点: 申請主体は3つ（合同会社Danshiko Lab＝東京・渋谷区、Danshiko Lab B.V.＝アムステルダム、秋田の造り手11社）。日本の補助金は海外法人不可。本命は「秋田の蔵グループ＋MIA 現地パートナー」で国税庁 酒類業振興支援事業費補助金（令和9年度第1期・1月）と秋田県クラスター枠（追加募集中）。東京側は公社 展示会出展助成（ProWein 2027）、オランダ側は Digitaliseringsvoucher → WBSO → SIB（酒類除外を要確認）。
- 久保さんへの確認事項は Notion ページ §4（酒類販売業免許の有無、直近決算、出展契約の名義、B.V. の FTE、連携できる蔵、貿易促進協会）。
