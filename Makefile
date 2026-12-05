.PHONY: 1 2

DAY = 1
solution:
ifndef DAY
	$(error 'DAY is not set')
endif

	python3 ${DAY}/main.py
