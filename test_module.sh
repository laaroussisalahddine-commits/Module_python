#!/bin/bash

module="${1:-10}"
path="$HOME/Desktop/1337/Module_python/Module_python$module"

if [ ! -d "$path" ]; then
    echo "Error: Module not found"
    exit 1
fi

cd "$HOME/habu" || exit 1

echo "=== Testing Module Python $module ==="
uv run habu "$path"
status=$?

echo ""
echo "=== Cleaning caches ==="

find "$path" -type d \
    \( -name "__pycache__" -o -name ".mypy_cache" \
    -o -name ".pytest_cache" -o -name ".ruff_cache" \) \
    -prune -exec rm -rf -- {} +

find "$path" -type f -name "*.pyc" -delete

echo "Cache cleanup completed!"

exit "$status"
