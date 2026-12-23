# Backup & Restore Utility for Bash and Zsh. Run it from the root that holds source.
# Exit status: 0 restored or already verified, 2 rejected, 9 unexpected failure.
reject() {
    printf 'error=%s\n' "$1" >&2
    exit 2
}

absent() { [ ! -e "$1" ] && [ ! -L "$1" ]; }

# True only for a real directory with exactly the two files and their exact bytes.
verified() {
    [ -d "$1" ] && [ ! -L "$1" ] || return 1
    [ "$(ls -A "$1" | wc -l)" -eq 2 ] || return 1
    for name in a.txt 'demo report.txt'; do
        [ -f "$1/$name" ] && [ ! -L "$1/$name" ] || return 1
    done
    printf '%s' ABC | cmp -s - "$1/a.txt" || return 1
    printf '%s' READY | cmp -s - "$1/demo report.txt"
}

copy_pair() {
    mkdir "$2" || return 1
    cp "$1/a.txt" "$2/a.txt" || return 1
    cp "$1/demo report.txt" "$2/demo report.txt"
}

# Check everything before the first write.
verified source || reject source
absent backup || verified backup || reject backup
absent restored || verified restored || reject restored
if absent backup && ! absent restored; then reject backup-missing; fi

if ! absent restored; then
    printf '%s\n' already-verified
    exit 0
fi
if absent backup; then
    copy_pair source backup || exit 9
    verified backup || exit 9
fi
copy_pair backup restored || exit 9
verified restored && verified source || exit 9
printf '%s\n' restored
