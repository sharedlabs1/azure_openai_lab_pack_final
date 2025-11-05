# Azure OpenAI Lab Pack — Makefile (AAD auth)
PYTHON = python3
help:
	@echo "Targets:"
	@echo "  make venv        → create venv + install deps"
	@echo "  make run-chat    → run chat_cli_aad.py"
	@echo "  make run-stream  → run streaming demo"
	@echo "  make run-rag     → run embeddings + RAG demo"
	@echo "  make run-image   → run image generation demo"
	@echo "  make run-response→ run Responses API demo"
	@echo "  make clean       → delete .venv and __pycache__"

venv:
	@$(PYTHON) -m venv .venv
	@. .venv/bin/activate; pip install -r requirements.txt
	@echo "✅ Virtual environment ready."

run-chat:
	@. .venv/bin/activate; $(PYTHON) templates/chat_cli_aad.py

run-stream:
	@. .venv/bin/activate; $(PYTHON) templates/chat_streaming.py

run-rag:
	@. .venv/bin/activate; $(PYTHON) templates/embeddings_rag_demo.py --query "How do quotas work?"

run-image:
	@. .venv/bin/activate; $(PYTHON) templates/images_generate.py --prompt "A futuristic city at dusk"

run-response:
	@. .venv/bin/activate; $(PYTHON) templates/responses_api_demo.py

clean:
	rm -rf .venv __pycache__ */__pycache__
	@echo "🧹 Cleaned environment."
