# mov アルミ・ピックホルダー

JLCPCB / JLCCNC のCNC加工見積もりへ投入するための、アルミ6061一体削り出しモデルです。

## 主要仕様

| 項目 | 仕様 |
|---|---:|
| 外形 | 90 × 32 × 14 mm |
| 材料 | Aluminum 6061 |
| 推奨仕上げ | Bead blast + Black anodizing |
| 収納数 | 7枚 |
| ピック溝 | 幅2.2 × 深さ5.0 mm |
| 溝間隔 | 10 mm |
| movロゴ | 上面彫り込み、深さ0.35 mm、幅28 mm |
| 外周コーナー | R3 mm |
| 上下外周 | C0.6 mm |

## 納品ファイル

- `mov_pick_holder.step` — CNC見積もり・加工用の推奨ファイル
- `mov_pick_holder.FCStd` — FreeCAD編集用モデル
- `mov_pick_holder.stl` — 形状確認・試作プリント用
- `mov_pick_holder_preview.png` — ホルダー単体の形状確認画像
- `mov_pick_holder_in_use.png` — ピックを挿した使用イメージ（ピックはSTEPに含みません）

## 発注メモ案

> Material: Aluminum 6061. Finish: bead blasting + black anodizing. Please deburr all edges. Keep the recessed mov logo unfilled/unpainted. Cosmetic surface: all visible top and side faces. General tolerance is acceptable.

## 設計上の意図

- 溝とロゴを上面から加工できる形状にまとめ、複雑な側面セットアップを避けています。
- 溝の両端は工具径に沿うR1.1です。
- 0.5〜1.5 mm程度の一般的なピックを余裕をもって差せる設定です。
- 使用時は底面へ直径6〜8 mm、高さ1 mm前後の透明シリコーン足を4個貼り付けてください。
- ロゴ形状は株式会社mov公式サイトが使用しているSVGを基にしています。

## 試作時の確認事項

最初の1個では、手持ちの最も薄いピックと最も厚いピックで保持感を確認してください。必要なら溝幅だけを2.0 mmまたは2.4 mmへ変更できます。
