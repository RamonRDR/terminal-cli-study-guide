# Workspace Builder for Bash and Zsh. Run it from the workspace root.
# Exit status: 0 created or unchanged, 2 conflict, 9 unexpected failure.
report='input/demo report.txt'

entries() { ls -A "$1" | wc -l; }

exact_workspace() {
    [ "$(entries .)" -eq 3 ] || return 1
    for name in input output logs; do
        [ -d "$name" ] && [ ! -L "$name" ] || return 1
    done
    [ "$(entries input)" -eq 1 ] || return 1
    [ "$(entries output)" -eq 0 ] || return 1
    [ "$(entries logs)" -eq 0 ] || return 1
    [ -f "$report" ] && [ ! -L "$report" ] || return 1
    printf '%s' READY | cmp -s - "$report"
}

if exact_workspace; then
    printf '%s\n' unchanged
    exit 0
fi
if [ "$(entries .)" -ne 0 ]; then
    printf '%s\n' 'error=conflict' >&2
    exit 2
fi

mkdir input output logs || exit 9
# noclobber makes the redirection fail if the file already exists.
(set -C; printf '%s' READY > "$report") || exit 9
exact_workspace || exit 9
printf '%s\n' created
