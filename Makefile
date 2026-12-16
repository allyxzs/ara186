.PHONY: test demo grafico serve assets check clean

test:
	python3 -m unittest discover -s tests -v

demo:
	./bin/ara186 demo

grafico:
	./bin/ara186 grafico assets/grafico.svg

serve:
	./bin/ara186 serve

assets:
	python3 tools/make_assets.py

check: test
	./bin/ara186 grafico /tmp/ara186-grafico-check.svg
	diff assets/grafico.svg /tmp/ara186-grafico-check.svg
	./bin/ara186 demo > /dev/null
	./bin/ara186 analisar exemplo/casa-exemplo.json > /dev/null

clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
