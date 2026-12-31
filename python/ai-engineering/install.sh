#!/bin/bash

TMPDIR=$(mktemp -d)
echo "$TMPDIR"
USER=$(whoami) || exit 1
echo "$USER"

if [ ! `command -v brew` ]; then
  echo "Installing brew"
  /bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"

  # Configure Homebrew PATH
    if [ -x /opt/homebrew/bin/brew ]; then
        eval "$(/opt/homebrew/bin/brew shellenv)"
    elif [ -x /usr/local/bin/brew ]; then
        eval "$(/usr/local/bin/brew shellenv)"
    else
        echo "Homebrew installation failed or brew was not found."
        exit 1
    fi
fi

echo "Homebrew: $(brew --version | head -n 1)"

## Installing Binaries
if [ ! `command -v ollama` ]; then
  brew install ollama --quiet
fi

echo "OLLAMA VERSION: $(ollama --version)"

# Start Binaries
OLLAMA_FLASH_ATTENTION="1"
OLLAMA_KV_CACHE_TYPE="q8_0"
nohup /opt/homebrew/opt/ollama/bin/ollama serve > "/opt/homebrew/Cellar/ollama/0.40.26/app-logs/ollama.log" 2>&1&
echo $! > "/opt/homebrew/Cellar/ollama/0.40.26/app-logs/ollama.pid"

until ollama list >/dev/null 2>&1; do
  sleep 3
done

nohup ollama pull qwen3:4b > "/$TMPDIR/ollama-qwen3-download.log" 2>&1&
