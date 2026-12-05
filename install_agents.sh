#!/usr/bin/env bash

for path in agents/*; do
    agent="${path##*/}"
    [[ -f "${HOME}/.codex/agents/${agent}" ]] &&
        cp \
            "${HOME}/.codex/agents/${agent}" \
            "${HOME}/.codex/agents/${agent}.bak"
    ln -sf "$(pwd)/agents/${agent}" ~/.codex/agents/
done
