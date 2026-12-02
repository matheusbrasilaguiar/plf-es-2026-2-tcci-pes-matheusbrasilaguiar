# Artigo do TCC

* **TCC1_Artigo_MatheusBrasilAguiar.pdf**: versão compilada do artigo do TCC I, no template da SBC.
* `latex/`: fonte LaTeX do artigo, igual ao projeto no Overleaf.
* `Referencias/`: PDFs das referências citadas e a lista com o link de cada uma.

## Como compilar

No Overleaf, envie o conteúdo de `latex/` como um novo projeto. Localmente, com uma distribuição TeX que tenha o pacote de idioma português:

```bash
cd latex
pdflatex main && bibtex main && pdflatex main && pdflatex main
```
