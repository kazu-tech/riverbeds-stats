# Riverbeds 通算成績

teams.one の打者成績一覧・投手成績一覧から全年度のデータを集め、通算成績のページを GitHub Pages で公開しています。

公開ページ: https://kazu-tech.github.io/riverbeds-stats/

- `index.html` … 通算成績のページ（開くたびに `data.json` を読み込む）
- `data.json` … 成績データ
- `fetch_stats.py` … teams.one からデータを集めるスクリプト

## 更新のしくみ

teams.one は GitHub などのクラウドからのアクセスを受け付けないため、自宅PCの Windows タスクスケジューラ（タスク名「Riverbeds成績更新」）が毎日 6:00 と 18:00 に `fetch_stats.py` を動かし、成績が変わっていれば `data.json` を GitHub に送ります。PCが起動していなかった時は、次に起動した時に実行されます。

- すぐ反映したい：タスクスケジューラで「Riverbeds成績更新」を右クリック →「実行する」
- 動作ログ：`%USERPROFILE%\riverbeds-stats\update.log`

## メモ

- 成績に変化がない日は何もしません
- 通算の率は合計した数から計算し直しています。防御率は teams.one と同じ 7 イニング換算です
- 得点圏打率は元の打数がサイトに出ていないため、年度別のみ表示します
