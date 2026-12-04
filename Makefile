# Builds layout.txt into Voyager firmware with voyager-keymap, checked out
# beside this repo (or wherever VOYAGER_KEYMAP says).
VOYAGER_KEYMAP ?= $(CURDIR)/../voyager-keymap

.PHONY: build flash wireless flash-wireless diagram

# The wired Voyager.
build:
	$(MAKE) -C $(VOYAGER_KEYMAP) LAYOUT=$(CURDIR)/layout.txt build

flash:
	$(MAKE) -C $(VOYAGER_KEYMAP) LAYOUT=$(CURDIR)/layout.txt flash

# The wireless Voyager with the Navigators: wireless.txt includes layout.txt.
wireless:
	$(MAKE) -C $(VOYAGER_KEYMAP) LAYOUT=$(CURDIR)/wireless.txt build

flash-wireless:
	$(MAKE) -C $(VOYAGER_KEYMAP) LAYOUT=$(CURDIR)/wireless.txt flash

# The reference page: both boards' layers drawn as the Voyager, opened from tmp/.
diagram:
	mkdir -p tmp
	python3 diagram/diagram.py layout.txt wireless.txt > tmp/diagram.html
	open tmp/diagram.html
