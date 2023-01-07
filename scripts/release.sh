#!/usr/bin/env bash
set -euo pipefail

VERSION=${1:?version required}
sed -i '' -e "s/^version = \".*\"/version = \"$VERSION\"/" pyproject.toml
echo "Bumped to $VERSION"

