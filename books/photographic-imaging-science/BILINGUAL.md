# 摄影成像科学的双语维护

[中文序章](00_preface_scope_and_measurement.md) · [English preface](locales/en/00_preface_scope_and_measurement.md)

中文正文放在书根，英文稿放在 locales/en。book.json 为每个语言版本登记书名、说明和章文件。两版用同一套章节、练习、答案和互动编号。英文按常用科技英语写作，例题的条件、数值和公式保持对应。英译中常用 radiant exposure、read noise、focus breathing、entrance pupil 和 field curvature，具体量在首次使用时说明。

更新任何一个章文件时，核对对应的另一版。新增或重排小节时，同步核对两种语言的顺序和标题层级，这决定切换时对应的位置。含数字或模式名的互动文案使用 {} 标明运行时读数。维护 interactive-labels.json 的时候，按顺序保留这些位置、单位和比较条件。程序状态使用原始参数值，显示语言不参与计算。

编号图的英文标签在 figure-labels.json。英文静态图由 generate-figures.py 从原 SVG 和翻译词典生成。调整图形时应更新共用图源，重新生成两版。运行 validate_bilingual.py 检查章节、公式、题解、互动和图版的对应关系，再用 Markdown Book 0.10.0 或更新版本构建全书。浏览器检查应包括同章切换、题解往返、静态图和一次已保存的实验。

## Editing the English edition

The English manuscript follows the Chinese edition's structure, examples, and model assumptions. Write the explanation as English technical prose. Use the terms a photographer or an imaging engineer would recognize. Preserve the meaning and units of equations, the identifiers of exercises and figures, and the conditions on comparisons.

For the website, publish the whole Markdown Book build. The default paths are Chinese. English inserts en/ before the same chapter identifier. The two editions share scripts and models. The static diagrams use localized labels.
