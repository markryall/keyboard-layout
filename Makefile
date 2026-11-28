# Builds layout.txt into Voyager firmware with voyager-keymap, checked out
# beside this repo (or wherever VOYAGER_KEYMAP says).
VOYAGER_KEYMAP ?= $(CURDIR)/../voyager-keymap

.PHONY: build flash

build:
	$(MAKE) -C $(VOYAGER_KEYMAP) LAYOUT=$(CURDIR)/layout.txt build

flash:
	$(MAKE) -C $(VOYAGER_KEYMAP) LAYOUT=$(CURDIR)/layout.txt flash
