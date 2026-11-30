#!/bin/bash
set -e
echo "🚀 Starting Fast Smoke Test (Warm SDK)"

# Work on a private copy and leave the mounted checkout read-only.
work_dir="$(mktemp -d)"
cp -R /source/flutter_setup /source/skills /source/README.md /source/LICENSE \
  /source/pyproject.toml /source/uv.lock "$work_dir/"
cd "$work_dir"
uv sync --locked
export PATH="$work_dir/.venv/bin:$PATH"

# Run init non-interactively via flags
flutter-setup init \
  --flutter-location "$HOME/development/flutter" \
  --channel stable \
  --org com.smoke

# Create project with --flutter-update skip to use the pre-installed SDK
flutter-setup --help >/dev/null
luff create smoke_app --platforms linux --flutter-update skip --verbose

# Verify Project creation
echo "📂 Verifying Project: smoke_app"
if [ ! -d "smoke_app" ]; then
    echo "❌ Project directory smoke_app not created"
    exit 1
fi

cd smoke_app

# Run make analyze (to check linting)
echo "🧪 Running 'make analyze'..."
make analyze

# Run build (to verify toolchain)
echo "🏗️ Building Linux app..."
flutter build linux --debug

echo "✅ Fast smoke test completed!"
