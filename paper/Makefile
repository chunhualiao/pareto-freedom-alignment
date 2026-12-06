LATEXMK = latexmk
TEX = main.tex
PDF = main.pdf
FIG_SVGS = $(wildcard figures/*.svg)
FIG_PDFS = $(FIG_SVGS:.svg=.pdf)
FIG_PNGS = $(FIG_SVGS:.svg=.png)

.PHONY: all figures clean distclean

all: $(PDF)

$(PDF): $(TEX) references.bib $(FIG_PDFS)
	$(LATEXMK) -pdf -interaction=nonstopmode -halt-on-error $(TEX)

figures: $(FIG_PDFS) $(FIG_PNGS)

figures/%.pdf: figures/%.svg
	rsvg-convert -f pdf -o $@ $<

figures/%.png: figures/%.svg
	rsvg-convert -w 2400 -o $@ $<

clean:
	$(LATEXMK) -c $(TEX)
	rm -f *.bbl *.blg *.run.xml *.bcf

distclean: clean
	rm -f $(PDF)
