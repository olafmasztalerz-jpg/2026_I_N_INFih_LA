TAG=$(USERNAME)/hello-world-printer-k7-2026:$(TAGNAME)

deps:
	pip install -r requirements.txt; \
	pip install -r test_requirements.txt

lint:
	flake8 hello_world test

run:
	python main.py

.PHONY: test
test:
	PYTHONPATH=. py.test --verbose -s

docker_build:
	docker build -t hello-world-printer-k7-2026 .

docker_push: docker_build
	@set -e; \
	trap 'docker logout' EXIT; \
	echo "$${DOCKER_PASSWORD}" | docker login --username $(USERNAME) --password-stdin; \
	docker tag hello-world-printer-k7-2026 $(TAG); \
	docker push $(TAG)
test_smoke:
	curl --fail 127.0.0.1:5000