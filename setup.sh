#!/bin/bash
# Клонує код лабораторної № 2 (якщо його ще немає) та встановлює залежності.
set -euo pipefail
REPO="https://github.com/NatanNed/aws-lab2.git"
DIR="$HOME/aws-lab2"

command -v git >/dev/null || sudo dnf install -y -q git
if [ -d "$DIR/.git" ]; then
    git -C "$DIR" pull -q
else
    git clone -q "$REPO" "$DIR"
fi

command -v python3 >/dev/null || sudo dnf install -y -q python3
python3 -m pip --version >/dev/null 2>&1 || sudo dnf install -y -q python3-pip
python3 -m venv "$DIR/.venv"
"$DIR/.venv/bin/pip" install -q --upgrade pip
"$DIR/.venv/bin/pip" install -q -r "$DIR/requirements.txt"

"$DIR/.venv/bin/python" -c "import boto3, pandas, matplotlib; print('Залежності встановлено: boto3', boto3.__version__, '| pandas', pandas.__version__, '| matplotlib', matplotlib.__version__)"
ls "$DIR"
