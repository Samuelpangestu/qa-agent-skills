#!/bin/bash
# Setup git hooks from .githooks directory

HOOKS_DIR=".githooks"
GIT_HOOKS_DIR=".git/hooks"

if [ -d "$HOOKS_DIR" ]; then
  for hook in "$HOOKS_DIR"/*; do
    hook_name=$(basename "$hook")
    cp "$hook" "$GIT_HOOKS_DIR/$hook_name"
    chmod +x "$GIT_HOOKS_DIR/$hook_name"
    echo "Installed: $hook_name"
  done
  echo "Hooks installed successfully."
else
  echo "No hooks directory found."
fi
