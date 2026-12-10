# Riverbeds 通算成績

teams.one の打者成績一覧・投手成績一覧から全年度のデータを毎日自動で集め、通算成績のページを GitHub Pages で公開します。

- `index.html` … 通算成績のページ（開くたびに `data.json` を読み込む）
- `data.json` … 成績データ（GitHub Actions が自動で書き換える）
- `fetch_stats.py` … teams.one からデータを集めるスクリプト
- `.github/workflows/update-stats.yml` … 毎日 6:17 と 23:17（日本時間）に自動で実行する設定

## 初回セットアップ（10分ほど）

1. GitHub で新しいリポジトリを作る（例：`riverbeds-stats`、**Public**）
2. リポジトリの「Add file → Upload files」に、このフォルダの中身を**フォルダごと**ドラッグ＆ドロップして「Commit changes」
   - `.github` フォルダも必ず含めてください（Windows のエクスプローラーで見えていれば OK）
3. 「Settings → Pages」で Source を **Deploy from a branch**、Branch を **main / (root)** にして Save
4. 「Actions」タブ →「成績を更新」→「Run workflow」で一度手動実行し、緑のチェックになるのを確認
5. 1〜2分後に `https://<GitHubのユーザー名>.github.io/riverbeds-stats/` が開ければ完成。この URL をチームに共有

## うまくいかないとき

- **Actions が push で失敗する**：「Settings → Actions → General → Workflow permissions」を **Read and write permissions** にする
- **しばらく更新されない**：リポジトリに 60 日間動きがないと、GitHub が定期実行を止めます（シーズンオフなど）。GitHub からメールが届くので、Actions タブで「Enable workflow」を押せば再開します
- **すぐ反映したい**：試合後に「Actions →成績を更新→ Run workflow」を押せば、その場で取り込みます
- **実行時刻を変えたい**：`update-stats.yml` の `cron` を編集（UTC 表記なので日本時間から 9 時間引く）

## メモ

- 成績に変化がない日はコミットしません
- 通算の率は合計した数から計算し直しています。防御率は teams.one と同じ 7 イニング換算です
- 得点圏打率は元の打数がサイトに出ていないため、年度別のみ表示します
