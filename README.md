# English → French Translator (LangChain + Ollama + Mistral)

A small, local English-to-French translator that runs a Mistral model locally via Ollama and uses LangChain to orchestrate prompts. Simple, privacy-friendly, and intended for local experimentation without cloud API keys.

## Screenshots / App Images

![](pic1.jpeg)

![](pic2.jpeg)

![](pic3.jpeg)

## Features
- Translate English input to French using a local Mistral model served by Ollama.
- Minimal CLI example and a LangChain-based example for easy extension.
- Configurable host, port and model via environment variables.

## Prerequisites
- Python 3.10+ (3.11 recommended)
- pip
- Ollama installed and running locally (see https://ollama.com)
- Mistral model available in your local Ollama instance (or another compatible model)

## Contributing
Contributions welcome — open issues or PRs describing changes or improvements.


## Acknowledgements
- LangChain — orchestration and prompt chains
- Ollama — local model hosting and inference
- Mistral — model used for generation
