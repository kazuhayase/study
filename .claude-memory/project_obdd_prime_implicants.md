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
