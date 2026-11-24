# mov ピックホルダー

2026年9月7日に作成した、movロゴ入りアルミ削り出しピックホルダーです。
外形90 × 32 × 14 mm、ピック7枚用。材料はAluminum 6061、推奨仕上げはビーズブラスト＋黒アルマイトです。

![ピックを挿した使用イメージ](outputs/mov_pick_holder_in_use.png)

## ファイル

- [STEP](outputs/mov_pick_holder.step)：CNC見積もり・加工用
- [FreeCADモデル](outputs/mov_pick_holder.FCStd)：編集用
- [STL](outputs/mov_pick_holder.stl)：形状確認・試作プリント用
- [仕様・発注メモ](outputs/README_mov_pick_holder.md)
- [生成スクリプト](work/mov_pick_holder/build_pick_holder.py)
- [単体プレビュー](outputs/mov_pick_holder_preview.png)

## モデルの生成

FreeCADのPython環境で実行します。`FreeCAD`、`Part`、`importSVG` が必要です。

```sh
freecadcmd work/mov_pick_holder/build_pick_holder.py
```

寸法は生成スクリプト冒頭の定数で変更できます。出力先は `outputs/` です。
`render_pick_holder.py` はFreeCAD GUI用、`preview.scad` と `preview_with_picks.scad` はOpenSCAD用のプレビューです。

元の生成スクリプトとCADデータを保存しています。試作時の確認事項は仕様・発注メモを参照してください。
