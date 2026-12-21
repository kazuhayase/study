---
name: obdd-prime-implicants
description: 1996年の自身の論文（単調関数とその主項集合のOBDDサイズ）に残るCoudertのOpen問題（逆向き）に取り組む研究プロジェクト
type: project
---
## 概要
- ディレクトリ: `obdd-prime-implicants/`（専用 CLAUDE.md・サブエージェント定義あり。Claude Code はこのディレクトリから起動）
- 問題: 単調関数 f について OBDD(χ(PI(f))) ≤ poly(OBDD(f)) か（＝上方閉族に対する Min 演算は多項式か）。変数順序の扱い（同一順序/各最良順序）を明示すること
- 1996年論文（Hayase; ISAAC'96 / TOCS 1998 は今井先生と共著）は逆方向（BDD(f) が PI の CS より指数的に大きくなりうる）を解決済み

## 2026-12-16 時点の調査結果
- Nakamura–Nishino–Denzumi (arXiv:2403.05074) が一般集合族で Min 演算の指数爆発を示したが、上方閉ではないので単調版には直接適用できない（単調化すると入力側も大きくなるという簡易解析あり・要確認）
- Razgon (arXiv:2103.09115) が単調 2-CNF の OBDD サイズを lu-mim width で特徴づけ（メッシュ下界の一般化）
- 計画: Phase 0 文献 → 1 実験 → 2 証明 → 3 proof-critic レビュー → 4 Lean（任意）→ 5 執筆（docs/plan.md）
- モデル方針: メイン Opus(high/xhigh)、文献・実験 Sonnet、ログ集計 Haiku、反証レビュー・Lean は Opus

## 2026-12-16 セッション1の結果（段階0・段階1準備）
- 文献: Q を解いた先行研究は見つからず（Hayase–Imai 被引用4件、Coudert SODA'95/ED&TC'97 被引用 49/40 件を全件スクリーニング）。Nikolskaia 2001 (TCS 255) は本文未確認
- Nakamura ら Thm 11 の族は、Max なら下方閉包、Min なら上方閉包を取ると入力側も全順序で指数（PERM 経由）→ 単調反例にならない（調査担当は閉包と演算の対応を取り違えていた。notes.md に訂正あり）
- **候補反例 G_m (slice)**: 単調スライス＋重み付き和インデックス。π0 で OBDD(f)=O(m³)、χPI は全順序で 2^{m/3−O(log m)}（m≥16）→ Q-best/Q-same とも否定。proof-critic 判定 accept with fixes、修正適用済み（再レビュー未実施）。`proofs/slice-weighted-sum.md`
- 未解決のまま: 出力サイズ依存の時間（PRIME-POSITIVE）、指数の定数改善、Lean 形式化（段階4）
- 実験基盤: `experiments/`（uv の Python 3.13 venv、dd==0.6.0 autoref。dd は complemented edge を使うので素朴なノード数カウントは過少になる点に注意）
- push は未実施（ユーザー確認待ち）
- 2026-12-17: 文献APIは OpenAlex / Semantic Scholar を使い、Unpaywall は使わない（メール送信不可のため。CLAUDE.md に記載）。ユーザーは G_m と説明可能AI（単調分類器の PI 説明）の関連に関心あり → docs/plan.md に次の方向として記録。Q 定式化の確認と push の可否はまだ回答待ち
- 2026-12-17 セッション2: ユーザーが定式化を確定（上界は poly(n, OBDD(f))、Q-same/Q-best の含意関係込み）。push 許可→全コミット push 済み。proof-critic 第2ラウンド（fresh context）の判定は **accept with fixes（軽微・体裁のみ、数学的誤りなし）**。修正を適用し、ステータスを **reviewed (round 2)** にした（ZDD 版 Lemma 2–3 を直接証明、16≤m≤28 の表、検査スクリプトを experiments/ に追加）。新規性は未確定（Rauzy 1993 / Nikolskaia 2001 は有料で未確認、folklore の可能性あり）
- API キー: OPENALEX_API_KEY・SEMANTIC_SCHOLAR_API_KEY とも有効（2026-12-17 確認。~/.zshrc の export 行が有効で、Claude Code の Bash ツールから見えている）。S2 の 1 req/s はキー全体の合計 → 同時に叩くエージェントは1つだけ（CLAUDE.md に記載）
- 2026-12-17 新規性確認: 先行研究見つからず（docs/lit-novelty.md）。Nikolskaia 2001 はユーザー取得PDFで確認＝単調関数1つのOBDDサイズのみでPI/Min無関係。残り未確認（有料）: Rauzy 1993/2001, Wegener本, Knuth 4A p.256 式(137)周辺（同 §8 にDOI一覧）。Toda は JSAI2013 日本語版（無料）で確認＝MIN は O(|q|·L(q)²) の出力依存上界のみ→G_m の系として書ける（2026-12-18）。Hayase–Imai の「出力サイズ依存でない」はユーザーの記憶では「先に f の BDD を作る方式」は f 側が爆発するので不可、の意（逆方向・重なりなし）。対照例: Emoto–Iwamasa–Minato（マトロイドでは基のZDD＝独立集合のZDD）
- 2026-12-18 XAI方向を docs/xai.md に整理: 単調fでは正インスタンスの十分理由(PI説明/AXp)＝supp(x)内の極小真点、x=1^nなら PI(f) 全体→G_m の系「1つの判定の十分理由族が全順序で指数」（proof-critic accept with fixes→修正適用→reviewed, 2026-12-18。§2 の「特徴ごとの問い合わせも困難」は誤りで削除: OBDD 上で線形時間）。complete reason(関数,小)と理由の族χPI(大)を区別。実験(π0,m≤16): CXp族(PI(f^d))はfと同程度に小→AXp/CXp分離の予想
- 2026-12-18 Coudert SODA95 原文確認: 5問中 (b)=原文(3)「BDDのサイズと主項集合のCSのサイズの関係」、f は一般関数、CS=ZDD(2n変数 x⁺/x⁻、原文「left branch」は1枝の誤記とFig.3で確認)、順序指定なし。残り3問 (1)(4)(5) は後日（ユーザー）。proofs/coudert-b.md: 補題C(正の族のCS=n変数ZDD)＋定理B＋命題D(G_mは全順序でpoly OBDD)→ (b) の答え「どちら向きにも多項式関係なし、単調・各最良順序でも」、全順序で最強の分離。proof-critic 2回とも accept with fixes→reviewed
- 2026-12-18 非単調も含めた新規性確認: 先行例見つからず（lit-novelty §10、有料一次資料: Coudert 1994サーベイ・Coudert–Madre DAC92/Kluwer93/RAMS93 が未読）。CXp予想を証明: proofs/xai-cxp.md（補題F: G_mの極大偽点は3型、命題E: CXp族は全順序でpoly）→ 1つの判定で AXp族は全順序で指数・CXp族は全順序でpoly。双対化(極小横断)のZDD爆発の系も。proof-critic accept with fixes→reviewed
- 次の候補: Coudert–Madre等の有料文献、双対化ZDD爆発の文献確認、論文の下書き、Rauzy 2001（国会図書館の遠隔複写を検討中、Gmailに登録メールは無し）、出力サイズ依存の時間（PRIME-POSITIVE）、指数定数の改善、XAI 方向、Lean 形式化（段階4）、執筆（段階5）
- 2026-12-18 論文の動機づけをユーザーと決定: 故障木解析（主）に加え、金融等の説明責任が求められる業界のXAIへの応用も明記する。ユーザーの見解:「対顧客へAIを直接使うのが難しいのは説明責任が果たせないから」。誠実な範囲: 説明1つや特徴ごとの問い合わせは容易、破綻するのは説明集合全体のコンパイル。規制（ECOA/Reg B、GDPR 22条、EU AI Act Annex III）は一次資料未確認なので引用前に確認（docs/plan.md）。否決版の系（g=G_m^d、0^nの否決理由族は指数・改善策族はpoly）を docs/xai.md §5.7 に draft で追加
- 2026-12-18 否決版の系 reviewed（鏡像の場合も追加: 分類器 G_m・申込者0^n なら AXp族poly・CXp族指数 → どちらの説明が爆発するかは分類器次第）。ユーザー提案で生保の引受査定・支払査定も単調で説明責任が求められる例として plan.md に追加（変数の向きを揃える、BMIのようなU字因子は2指標に分ける等の条件つき）
- 2026-12-18 論文構成案 docs/outline.md 作成（題名案3つ・10章＋付録・投稿先候補 ISAAC/MFCS/TCS/IPL/KR/RESS・提出前チェックリスト）。未決: 題名、投稿先、著者・AI支援の開示方針（ユーザーが決める）
- 2026-12-18 今井研忘年会（翌週）の余興で話す前提で、今井先生への事前送付資料を Claude Doc として作成: https://claude.ai/artifact/4LpbwgAXgmk98FTT8u1ZsJ （非公開、ユーザーが共有・PDF書き出し）。AI(Claude)利用と「人間の査読は未」を明記。氏名の漢字は推測で書かない（署名は「早瀬」のみ）
- 2026-12-18 ユーザーの氏名表記は「早瀬 千善」（読み: ハヤセ カズヨシ）。今井先生宛メールの Gmail 下書きを作成（PDF 4 ページ添付。宛先は先生のアドレス不明のため仮にユーザー自身、送信前に差し替え要）。忘年会用スライド 11 枚: https://claude.ai/artifact/A14QuEJ1Y53PnDcdJ59yVs （非公開）
- 2026-12-18 証明ノート（英語・8p、docs/technote/note.html → ~/Downloads/Hayase_Coudert_q3_proof_note_draft.pdf）を作成し proof-critic で accept with fixes→全修正済み（XAI 段落の誤り: G_m^d@0^n は G_m@1^n と同型、逆転するのは G_m@0^n）。双対化 ZDD 爆発の弱い形は既知（Nakamura–Nishino–Denzumi ISAAC 2024 Thm 12）、新規なのは poly-OBDD 付きの強化のみ。ユーザーが週末にノートを確認してから今井先生へ 2 PDF 添付で送る予定（メール本文は ~/Downloads/今井先生宛メール本文.txt）
- 2026-12-18 セッション終了時の引き継ぎ（次回はここから）:
  - 待ち: ユーザーが週末に証明ノートを確認 → その後 J:COM アドレス（Mail.app）から今井先生へ 2 PDF（概要4p・証明ノート8p）添付で送る。送信はユーザーが行う。先生のアドレスは推測しない
  - Mail.app の下書きは**古い本文・添付未確認のまま**。依頼があれば新しい本文（~/Downloads の txt）と 2 PDF で作り直す。Gmail 下書き（宛先はユーザー自身の仮置き）は不要になった
  - ノートの GitHub リンクはコミット ebec882 に固定。ノートを直したら PDF を再生成し、固定コミットも更新する（ビルドは headless Chrome の print-to-pdf、MathJax の typeset 完了を目視確認）
  - スライドは最後の更新の前に別の保存（版 021d、ユーザーの編集の可能性）が入っていた。次に触るときは最新版を読み直してから
  - 残りの任意作業: 補題番号の通し番号化、本文で名前を挙げた文献（Coudert 1994、Rauzy 等）の文献表追加、未読の有料文献、Coudert の残り3問 (1)(4)(5)、論文本体（題名・投稿先・著者・AI開示はユーザーが決める）
  - 教訓: CSV の χPI サイズは OBDD（終端込み）であり ZDD ではない。資料で「ZDD」と書かないこと
- 2026-12-19 クラウドセッションから参照できるよう、研究関係 5 ファイルを Google Drive の「BDD」フォルダ（マイドライブ直下）にユーザーがコピー: 証明ノート PDF、今井先生向け概要 PDF、メール本文 txt、Coudert SODA'95、TCS の PII_S0304-3975(00)00368-6。出版社 PDF を含むのでフォルダは共有しない。忘年会スライドはファイルではなく Claude アーティファクト（上記リンク）で、PDF 書き出しは未
- 2026-12-19 引き継ぎ（クラウドセッション、次回は Windows から再開。Mac は OS アップデート）:
  - 待ち（最優先）: **ユーザー自身が**週末に証明ノート（Drive「BDD」の Hayase_Coudert_q3_proof_note_draft.pdf）をレビュー。先生のレビューではない（取り違えに注意）。指摘が来たら note.html を直し → PDF 再生成 → ノート内の固定コミットを更新。指摘なしなら J:COM から今井先生へ 2 PDF 送付（送信はユーザー）
  - レビューの見どころとして伝えた箇所: §5.2 補題1–3→定理A（全順序で主項族が指数）、§4 命題D（全順序でOBDD poly）、§6 定理Bと系（主張の強さ）、§7 補題F・命題E（双対側）、§8 は証拠のみ
  - ブランチは `obdd-prime-implicants` の 1 本に統一（ユーザー指示 2026-12-19）。PR は #8（draft → master）。#7（-xdm4mj）は閉じた。-xdm4mj のリモートブランチはユーザーが Mac から削除済み（2026-12-19）。クラウドからのブランチ削除はプロキシで 403 になるので、削除はユーザーに頼む
  - gitleaks 誤検知 6 件（長い小数 4 件・DOI 2 件）をユーザー了承のうえ .gitleaksignore に登録（ブランチ範囲で検出 0 をローカル確認）
  - python/transcribe.py（デスクトップの WIP、職場の録音名と個人パスを含む）は公開リポジトリに commit しない判断。クラウドでは .git/info/exclude に入れただけで、デスクトップ側の元ファイルはそのまま
  - Mac の ~/Downloads はクラウドから読めない（Remote Control の共有フォルダ 0 件）。研究ファイルは Drive「BDD」を使う
  - 研究の次の候補（未選択）: Coudert の残り問 (1)(4)(5)、論文の骨組み（補題番号統一・文献表・下書き）
- 2026-12-20 ユーザーが証明ノートを §1–§9 まで自分でレビュー（質問と回答は proofs/reviews/technote-author-review-2026-12-20.md）。指摘をまとめて反映: 記法（1[P]、supp、[n]）、Bertrand、code を辞書順に固定、m=4 の具体例（表1,2,4、図3–5）、slice-function trick の解説、§4 の数え方、§5.1 の数え上げ、Lemma 3 の方針と存在条件の計算、Theorem A の証明の連鎖、Min の定義、§8 の比の列。図 6 枚は docs/technote/make_figs.py で生成（fig/*.svg）。proof-critic: accept with fixes → 反映済み（technote-revision-2026-12-20.md）
  - PDF ビルド: `MATHJAX_JS=<node_modules/mathjax/es5/tex-svg.js> node docs/technote/build_pdf.js out.pdf`（クラウドでは jsdelivr に届かないので npm の mathjax@3 を差し込む）。ノート内リンクは 30107a4e5b8e に固定
  - 新しい PDF（12p）を Drive「BDD」に Hayase_Coudert_q3_proof_note_draft_20261220.pdf としてアップロード（旧版 18 日付はユーザーのファイルなので残したまま）
  - 2回目の改訂（dbdf32f, 9e46e3e）: 図3はハッセ図だと明記、y部分OBDDを図4下部に統合（旧図5は削除、旧図6→図5）、§7でTr/HIT/MINを定義、旧§8→付録A（Table A.1）、旧§9→§8。proof-critic（technote-revision2）: accept with fixes、適用済み。PDFは Drive BDD に ..._20261220b.pdf として保存（id 1hk96w0UMApUJPWVhAyYJRV6a7mE78vXN）。未了: HITの記述をJSAI 2013の本文で確認。ユーザーはPDFを確認済み。4ページの要約（Coudert_answer_Hayase.pdf）は主張が改訂ノートと一致しているので変更しない。メール本文の修正版（添付ファイル名を _20261220b.pdf・12ページに変更）を Drive BDD に「今井先生宛メール本文_20261220.txt」として作成（id 1SgIl_3Vviyyuid4BCp5F4ePlx3-376oi）。次は、ユーザーが J:COM のアドレスから今井先生に送る
  - 次: ユーザーが新 PDF を確認 → 今井先生へ送付（概要 4p は未修正）。Nakamura らとの Min 比較（上に閉じた入力・指数 n 対 √n）は論文の該当箇所を読み直し、proof-critic で確認してから書く
  - 教訓: §8 の表の数値を口頭で説明したとき列を読み違えた（χPI(G^d) の列と |PI| の列）。表の数値を引用するときは元の HTML から列を確認する
- 2026-12-20 セッション終了時の引き継ぎ（次回はここから）:
  - ユーザーが今井先生に送る（要約PDF + ノート _20261220b.pdf、本文は Drive BDD の今井先生宛メール本文_20261220.txt）
  - 未了: HIT の記述を JSAI 2013 の本文で確認する。Nakamura の Min との比較をノートに入れるかどうか（論文を読み直してから proof-critic）。有料で未読の文献（Coudert–Madre, Knuth 7.1.4, Rauzy 2001）。Coudert の問い (1)(4)(5)。論文の骨子
  - 運用: PR #8 は購読中で CI は緑。ノートの PDF を作り直すときは scratchpad に置いた MathJax と build_pdf.js を使う（新しいセッションでは `npm i mathjax@3` から）
- 2026-12-21（日本時間）: 方針変更。今井先生へは忘年会の余興ではなく、証明の相談（レビューのお願い）として送る。忘年会は 12/22。
  - 要約の Claude Doc を書き換えた: 余興の文を削除し、冒頭と結びをレビュー依頼に変更、日付を 12/21 に。PDF はユーザーが Doc から書き出す（Drive の Coudert_answer_Hayase.pdf は旧版のまま）
  - メール本文: Drive BDD「今井先生宛メール本文_20261221.txt」（id 11mphE7na5jNckHPHt60UBTgjXHtQV1b-）。件名「…証明のご相談」。_20261220.txt は古い版
  - 要約の新しい PDF を Drive BDD に Coudert_answer_Hayase_20261221.pdf として保存（id 1bzw3DiNVUjxw9Eo2jR7ydnt-NLtMkvE5、4ページ、余興の文言なし）。メール本文の最終版は「今井先生宛メール本文_20261221b.txt」（id 1Vy6Eh1uJA-3Qdra_t_Z_rGT5LtprfkKD、添付名を新しい要約に合わせた）。_20261220.txt と _20261221.txt はゴミ箱に移した
