# File Inventory Reporter for Bash and Zsh. Run it from the root that holds data.
# Exit status: 0 accepted report, 2 rejected inventory.
LC_ALL=C
export LC_ALL
# Zsh stops on a pattern without matches; Bash keeps the pattern as text.
[ -z "${ZSH_VERSION:-}" ] || setopt NO_NOMATCH

expected='data/a.txt|1
data/demo report.txt|3
count=2'

build_report() {
    count=0
    # The last two patterns find hidden names.
    for file in data/* data/.[!.]* data/..?*; do
        [ -e "$file" ] || [ -L "$file" ] || continue
        [ -f "$file" ] && [ ! -L "$file" ] || return 2
        size=$(wc -c < "$file") || return 2
        printf '%s|%d\n' "$file" "$size"
        count=$((count + 1))
    done
    printf 'count=%d\n' "$count"
}

if [ ! -d data ] || [ -L data ] || ! report=$(build_report) || [ "$report" != "$expected" ]; then
    printf '%s\n' 'error=unexpected-inventory' >&2
    exit 2
fi
printf '%s\n' "$report"
