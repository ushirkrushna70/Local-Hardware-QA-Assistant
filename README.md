# Local AI-Powered Hardware Q&A Assistant for Linux

A local-first Streamlit chatbot and FastAPI service. It collects actual Linux hardware information through fixed, read-only inspection functions. The LLM never receives shell access. If Ollama is available, it phrases answers locally; otherwise local evidence-based answer templates are used.

## Features
- CPU, RAM, storage, GPU, motherboard, RAM-slot, network and OS inspection.
- Allow-listed ToolRegistry rejects unknown tool names and all arguments.
- `subprocess.run` uses fixed executable names/arguments, `shell=False`, timeouts and restricted PATH.
- Reads `/proc/meminfo`, `/sys/class/dmi/id`, `/etc/os-release`; optional `lscpu`, `lsblk`, `lspci`, `ip`, `dmidecode`.
- Unknown data stays unknown; no guessing SATA/NVMe or RAM compatibility.
- Chat history for follow-ups; FastAPI `/health` and `/ask` endpoints.
- Optional local Ollama integration; no cloud provider calls.

## Install on Ubuntu/Debian
```bash
sudo apt update
sudo apt install -y python3 python3-venv python3-pip pciutils util-linux iproute2 dmidecode
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
chmod +x run.sh scripts/check_linux_dependencies.sh
./scripts/check_linux_dependencies.sh
./run.sh
```
Open the URL printed by Streamlit, usually http://localhost:8501.

## Windows 11
This project inspects Linux, so run it in WSL2 Ubuntu rather than regular Windows Python. In PowerShell as Administrator run `wsl --install -d Ubuntu`, restart if asked, open Ubuntu, extract the project into the Ubuntu home directory, then follow the Linux commands. WSL may not expose all DMI, GPU or RAM-slot details; native Linux gives the most complete hardware view.

## Optional local Ollama
Install Ollama for Linux, then run `ollama pull llama3.1` and `ollama serve`. Set `LLM_MODE=local`, `OLLAMA_MODEL=llama3.1` in `.env`. Without Ollama, the app falls back to evidence-based local answers. Hardware data is not sent to cloud services.

## FastAPI
```bash
uvicorn app.main:api --host 127.0.0.1 --port 8000
```
Open http://127.0.0.1:8000/docs. Example body: `{"question":"How much RAM do I have?"}`.

## Security and limitations
No general terminal tool exists; model-generated commands are never executed. No automatic sudo. `dmidecode` may be unavailable without permission. Storage transport is reported only when Linux provides evidence. RAM slot/max capacity depends on firmware DMI data; slot count alone does not prove upgrade compatibility. Tool selection is deterministic keyword routing in this build; Ollama is used only to phrase evidence-based answers, keeping tool execution strictly constrained.

## Tests
Run `pytest -q`. Tests use mock data and do not require Linux hardware.
