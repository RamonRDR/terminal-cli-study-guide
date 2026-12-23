# Resilient Automation Pipeline for Bash and Zsh. Run it from the root that holds orders.txt.
# Argument: normal (default) or inject, which fails after staging.
# Exit status: 0 published or unchanged, 2 rejected, 7 injected failure, 9 unexpected failure.
LC_ALL=C
export LC_ALL
mode=${1:-normal}

reject() {
    printf 'error=%s\n' "$1" >&2
    exit 2
}

present() { [ -e "$1" ] || [ -L "$1" ]; }

# The expected record is written here by hand, not taken from the calculation.
exact_record() {
    [ -f "$1" ] && [ ! -L "$1" ] && printf 'total=5\n' | cmp -s - "$1"
}

# From here on, stage.txt belongs to this run and is removed on failure.
abandon() {
    rm stage.txt
    exit 9
}

case "$mode" in normal | inject) ;; *) reject mode ;; esac

# 1. Validate the input and calculate the total.
[ -f orders.txt ] && [ ! -L orders.txt ] || reject input
[ "$(tail -c 1 orders.txt | wc -l)" -eq 1 ] || reject input
total=$(awk -F '|' '
    !/^[AB][|][0-9]$/ { bad = 1; exit }
    { seen[$1]++; sum += $2 }
    END {
        if (bad || NR != 2 || seen["A"] != 1 || seen["B"] != 1) exit 2
        print sum
    }
' orders.txt) || reject input
[ "$total" -eq 5 ] || reject total

# 2. Look at what is already there before any write.
if present stage.txt; then reject stage-exists; fi
if present result.txt; then
    exact_record result.txt || reject result-conflict
    if [ "$mode" = normal ]; then
        printf '%s\n' unchanged
        exit 0
    fi
fi

# 3. Stage and verify the staged bytes.
(set -C; printf 'total=%s\n' "$total" > stage.txt) || exit 9
exact_record stage.txt || abandon
if [ "$mode" = inject ]; then
    rm stage.txt || exit 9
    printf '%s\n' 'error=injected' >&2
    exit 7
fi

# 4. Publish by rename and verify the final bytes.
if present result.txt; then abandon; fi
mv stage.txt result.txt || abandon
exact_record result.txt || exit 9
printf '%s\n' published
