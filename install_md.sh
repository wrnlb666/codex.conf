#!/usr/bin/env bash

[[ -f "${HOME}/.codex/AGENTS.md" ]] &&
    mv \
        "${HOME}/.codex/AGENTS.md" \
        "${HOME}/.codex/AGENTS.md.bak"

cp "$(pwd)/global_agents.md" ~/.codex/AGENTS.md
