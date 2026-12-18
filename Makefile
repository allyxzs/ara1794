.PHONY: build test demo grafico serve assets check clean
build:
	./bin/ara1794 --version
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara1794 demo
grafico:
	./bin/ara1794 grafico assets/grafico.svg
serve:
	./bin/ara1794 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara1794 grafico /tmp/ara1794-grafico-check.svg
	diff assets/grafico.svg /tmp/ara1794-grafico-check.svg
	./bin/ara1794 demo > /dev/null
	./bin/ara1794 lookup exemplo/exemplo.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
