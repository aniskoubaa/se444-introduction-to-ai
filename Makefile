# SE 444 -- Introduction to Artificial Intelligence (Fall 2026)
# Beamer slide build
#
#   make            build every deck
#   make l13        build every deck in lectures/L13_*/
#   make list       show the decks discovered
#   make clean      remove LaTeX auxiliary files
#   make distclean  also remove generated PDFs

# Decks are discovered, not hardcoded, so multi-part lectures
# (L07a..L07e, L11a..L11c, ...) need no Makefile edits.
# A lecture folder may hold one sub-folder per part (L07_.../L07a_.../),
# matched by the L prefix so tmp/ and assessments/ .tex files stay out.
TEXFILES := $(wildcard lectures/*/*.tex) $(wildcard lectures/*/L*/*.tex)
PDFFILES := $(TEXFILES:.tex=.pdf)

LECTURE_IDS := 00 01 02 03 04 05 06 07 08 09 10 11 12 13 14

.PHONY: all list clean distclean
all: $(PDFFILES)

# Two passes: the first resolves \tableofcontents and \inserttotalframenumber.
%.pdf: %.tex $(wildcard common/*.tex)
	cd $(dir $<) && pdflatex -interaction=nonstopmode -halt-on-error $(notdir $<)
	cd $(dir $<) && pdflatex -interaction=nonstopmode -halt-on-error $(notdir $<)

# Per-lecture shortcuts: make l00 ... make l13
define LECTURE_RULE
.PHONY: l$(1)
l$(1): $$(patsubst %.tex,%.pdf,$$(wildcard lectures/L$(1)_*/*.tex lectures/L$(1)_*/L*/*.tex))
	@if [ -z "$$(wildcard lectures/L$(1)_*/*.tex lectures/L$(1)_*/L*/*.tex)" ]; then \
		echo "No .tex found under lectures/L$(1)_*/ -- nothing to build."; \
	fi
endef
$(foreach n,$(LECTURE_IDS),$(eval $(call LECTURE_RULE,$(n))))

list:
	@echo "Decks found ($(words $(TEXFILES))):"
	@for f in $(TEXFILES); do echo "  $$f"; done

clean:
	@find lectures -type f \( -name '*.aux' -o -name '*.log' -o -name '*.nav' \
		-o -name '*.out' -o -name '*.snm' -o -name '*.toc' -o -name '*.vrb' \
		-o -name '*.fdb_latexmk' -o -name '*.fls' \) -delete
	@echo "Auxiliary files removed."

distclean: clean
	@find lectures -type f -name '*.pdf' -delete
	@echo "Generated PDFs removed."
