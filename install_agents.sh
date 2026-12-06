#!/usr/bin/env bash

for path in agents/*; do
    agent="${path##*/}"
    [[ -f "${HOME}/.codex/agents/${agent}" ]] &&
        mv \
            "${HOME}/.codex/agents/${agent}" \
            "${HOME}/.codex/agents/${agent}.bak"
    cp "$(pwd)/agents/${agent}" ~/.codex/agents/
done
