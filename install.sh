#!/usr/bin/env bash

[[ -d ~/.codex/agents ]] || mkdir -p ~/.codex/agents

./install_config.py
./install_agents.sh
./install_md.sh
