#!/bin/sh
# Build the Mono themes and install them for every supported application found on this machine.
# Options are passed to build.py, e.g. ./install.sh --hue 250
set -eu

src=$(cd "$(dirname "$0")" && pwd)
config=${XDG_CONFIG_HOME:-$HOME/.config}

# A virtual environment next to the script may provide Pillow for --image.
python=python3
if [ -x "$src/.venv/bin/python3" ]; then python=$src/.venv/bin/python3; fi

out=$(mktemp -d)
trap 'rm -rf "$out"' EXIT
"$python" "$src/build.py" --out "$out" "$@"

install_theme() { # name, target directory, files or directories...
    name=$1 dir=$2
    shift 2
    mkdir -p "$dir"
    cp -R "$@" "$dir"
    echo "$name: installed to $dir"
}

if command -v ghostty >/dev/null 2>&1 || [ -d /Applications/Ghostty.app ]; then
    install_theme Ghostty "$config/ghostty/themes" "$out"/ghostty/*
else
    echo "Ghostty: not found, skipped"
fi

if command -v hx >/dev/null 2>&1 || command -v helix >/dev/null 2>&1; then
    install_theme Helix "$config/helix/themes" "$out"/helix/*
else
    echo "Helix: not found, skipped"
fi

if command -v yazi >/dev/null 2>&1; then
    install_theme Yazi "${YAZI_CONFIG_HOME:-$config/yazi}/flavors" "$out"/yazi/*
else
    echo "Yazi: not found, skipped"
fi

if command -v gitui >/dev/null 2>&1; then
    # gitui reads ~/.config on macOS whatever XDG_CONFIG_HOME says.
    if [ "$(uname)" = Darwin ]; then gitui_config=$HOME/.config/gitui; else gitui_config=$config/gitui; fi
    install_theme gitui "$gitui_config" "$out"/gitui/*
else
    echo "gitui: not found, skipped"
fi

if command -v foot >/dev/null 2>&1; then
    install_theme foot "$config/foot" "$out"/foot/*
else
    echo "foot: not found, skipped"
fi

if command -v mako >/dev/null 2>&1; then
    install_theme mako "$config/mako" "$out"/mako/*
else
    echo "mako: not found, skipped"
fi

if command -v zathura >/dev/null 2>&1; then
    install_theme zathura "$config/zathura" "$out"/zathura/*
else
    echo "zathura: not found, skipped"
fi

# GTK 3 themes, selected by name; GTK 4 reads ~/.config/gtk-4.0/gtk.css, so
# link that to the variant you want.
if command -v gtk-launch >/dev/null 2>&1; then
    install_theme "GTK 3" "${XDG_DATA_HOME:-$HOME/.local/share}/themes" "$out"/gtk-3.0/*
else
    echo "GTK 3: not found, skipped"
fi

if command -v gtk4-launch >/dev/null 2>&1; then
    install_theme "GTK 4" "$config/gtk-4.0" "$out"/gtk-4.0/*
else
    echo "GTK 4: not found, skipped"
fi

if command -v qt6ct >/dev/null 2>&1; then
    install_theme qt6ct "$config/qt6ct/colors" "$out"/qt6ct/*
else
    echo "qt6ct: not found, skipped"
fi

if command -v btm >/dev/null 2>&1; then
    install_theme bottom "$config/bottom" "$out"/bottom/*
else
    echo "bottom: not found, skipped"
fi

if command -v aerc >/dev/null 2>&1; then
    install_theme aerc "$config/aerc/stylesets" "$out"/aerc/*
else
    echo "aerc: not found, skipped"
fi

if command -v qutebrowser >/dev/null 2>&1; then
    install_theme qutebrowser "$config/qutebrowser/mono" "$out"/qutebrowser/*
else
    echo "qutebrowser: not found, skipped"
fi

if command -v claude >/dev/null 2>&1; then
    install_theme "Claude Code" "${CLAUDE_CONFIG_DIR:-$HOME/.claude}/themes" "$out"/claude-code/*
else
    echo "Claude Code: not found, skipped"
fi

# The palette is for scripts and programs without a theme of their own, the
# console colors for setvtrgb or the kernel's vt.default_* boot parameters.
install_theme palette "$config/mono" "$out"/palette/*
install_theme console "$config/mono/console" "$out"/console/*
