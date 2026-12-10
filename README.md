# Curio

Curio 收录我感兴趣、愿意长期研究，并与 AI 一起认真写成的书。选题、取舍、判断和
最终修订由我负责；AI 参与资料查阅、推导、写作和校验。

每本书独立维护正文、图版、参考资料与修订记录。重要结论给出推导或来源，技术图
尽量由可复现的模型生成。内容会随着理解加深和发现的问题持续修订。

维护者：[glenzli](https://github.com/glenzli)。

## 书架

- [摄影成像科学](books/photographic-imaging-science/)：
  从曝光和光电转换讲到 CMOS 读出、噪声、色彩、RAW 与镜头成像。含序章和 18 章
  正文、55 幅技术图、86 道练习及逐题答案。

- [范畴论：从普通范畴到 ∞-范畴](books/category-theory/)
  从 Yoneda 引理、极限和伴随讲到拟范畴，并设稳定同伦、几何和逻辑专题，附 907 道习题及题解。

- [凝聚数学讲义](books/condensed-mathematics/) · [English](books/condensed-mathematics/locales/en/)
  四卷中英双语教材，从凝聚集合、投射分解与 solid 张量讲到解析环、liquid 空间和复几何。
  附 175 道正文题、324 道编号附录题及题解。

## 阅读与修订

从各书的 README 进入目录，或用各书的 `book.json` 在 Markdown Book 中阅读。参考资料、
符号和审校记录随书维护。教材写作约束见
[books/SKILL.md](books/SKILL.md)。

使用 Python 3、Node.js 22 或更新版本和 Git，运行全部现有检查：

```bash
make check
```

## 许可

本仓库采用 **[知识共享署名—非商业性使用—禁止演绎 4.0 国际许可协议
（CC BY-NC-ND 4.0）](LICENSE)**。

署名请使用：**glenzli，《相应书名》，Curio**，并附本仓库或相应书籍的链接。
引用的外部资料及另有权利说明的素材遵循各自的许可。
