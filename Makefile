.PHONY: build test demo grafico serve assets check clean
build:
	./bin/ara2082 --version
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara2082 demo
grafico:
	./bin/ara2082 grafico assets/grafico.svg
serve:
	./bin/ara2082 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara2082 grafico /tmp/ara2082-grafico-check.svg
	diff assets/grafico.svg /tmp/ara2082-grafico-check.svg
	./bin/ara2082 demo > /dev/null
	./bin/ara2082 notebook exemplo/ships.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
