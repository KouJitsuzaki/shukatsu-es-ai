# 就活ES支援AI

大手（金融・IT・メーカー）志望の学生向けに、自己分析の統合 → 企業の調査・分析・相性の評価 → ES＋注釈（なぜこう書いたか）までを、AIと一緒に進める仕組み。ChatGPT が基盤で、Claude Code・Codex でも同じ手順で動く。

## 使い方（どれか1つ）
| 使う人 | やること |
|---|---|
| **ChatGPTの人（推奨）** | カスタムGPT「就活ES支援」のリンクを開いて「はじめて使います」を押す。配るリンク：（作成後にここへ書く） |
| ChatGPTでGitHub連携がある人（リポジトリに招待された人） | 普通のチャットにこのリポジトリのリンクを貼って「SETUP.mdに従って就活ES支援を始めて」と言う |
| ChatGPTで自分で組む人 | `SETUP.md` の 2-B か `chatgpt/実行手順_大塚製薬.md` |
| Claude Code・Codex の人 | このリポジトリを渡して「SETUP.md に従って」と言う |

## 中身
| パス | 中身 |
|---|---|
| `SETUP.md` | AI向けのセットアップ手順（環境の判定 → 連携の確認 → 組み込み → 工程1） |
| `skills/01〜05` | 工程1〜5の手順の正本（Agent Skills 形式。Claude・Codex・ChatGPT Skills にそのまま入る） |
| `skills/04-kigyo-hyoka/references/業界の見る所.md` | 金融・IT・メーカー・製薬の見る所 |
| `templates/profile.md` | プロフィールの正本の型 |
| `chatgpt/カスタムGPT/` | カスタムGPTの指示文と作り方 |
| `chatgpt/プロジェクトの指示文.md` | ChatGPTのプロジェクト用の指示文 |
| `chatgpt/上げるファイル/就活ES支援_手順書_全工程.md` | ChatGPTに上げる1ファイル（`python tools/build_chatgpt_file.py` で作る） |
| `chatgpt/実行手順_大塚製薬.md` | ChatGPTで工程1〜5を回す例 |
| `学生に送る/01_手順とプロンプト.md` | 学生に渡す1枚（同意・素材の出し方・書き出しのプロンプト） |

## 守ること
- 学生の個人データ（素材・プロフィール・ES）はこのリポジトリに上げない（`students/` は `.gitignore` 済み）。学習に使われる設定のAIへ入れない。
- 本人に無い経験・数字を作らない。出典の無い言い切りはESに使わない。

## 直す時
`skills/` を直す → `python tools/build_chatgpt_file.py` → カスタムGPTの「知識」のファイルを差し替える。

## 今の状態
- 2026-11-29：工程1〜5・カスタムGPTの一式・SETUP を作成。本人データ×1社で試したあと、本番の支援に使う。
