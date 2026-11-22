# Shortcuts for working on the website locally. Type `make help`.

BUNDLE ?= $(shell command -v bundle || command -v bundle3.0)
PYTHON ?= python3

.PHONY: help install update offline test serve build clean

help:            ## Show this help
	@grep -E '^[a-z]+:.*##' $(MAKEFILE_LIST) | awk -F':.*## ' '{printf "  make %-9s %s\n", $$1, $$2}'

install:         ## Install Jekyll into ./vendor (first time only)
	$(BUNDLE) config set --local path vendor/bundle
	$(BUNDLE) install

update:          ## Fetch new publications from arXiv/Crossref
	$(PYTHON) scripts/update_publications.py

offline:         ## Rebuild the publication list from the cache (after editing publications_manual.yml)
	$(PYTHON) scripts/update_publications.py --offline

test:            ## Check the data files and the update script
	$(PYTHON) -m unittest discover -s tests

serve: offline   ## Preview the site at http://localhost:4000 (auto-reloads on changes)
	$(BUNDLE) exec jekyll serve --livereload

build: offline   ## Build the site into _site/
	$(BUNDLE) exec jekyll build

clean:           ## Remove generated site files
	rm -rf _site .jekyll-cache
