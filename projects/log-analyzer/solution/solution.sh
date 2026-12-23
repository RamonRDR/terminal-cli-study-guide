# Log Analyzer for Bash and Zsh. Run it from the root that holds events.log.
# Exit status: 0 accepted summary, 2 rejected log.
LC_ALL=C
export LC_ALL
expected='INFO=2
WARN=1
ERROR=1'

reject() {
    printf 'error=%s\n' "$1" >&2
    exit 2
}

[ -f events.log ] && [ ! -L events.log ] || reject input
# The last byte must be a newline.
[ "$(tail -c 1 events.log | wc -l)" -eq 1 ] || reject syntax

summary=$(awk -F '|' '
    !/^(INFO|WARN|ERROR)[|][a-z_]+$/ { bad = 1; exit }
    { total[$1]++ }
    END {
        if (bad) exit 2
        printf "INFO=%d\nWARN=%d\nERROR=%d\n", total["INFO"], total["WARN"], total["ERROR"]
    }
' events.log) || reject syntax

[ "$summary" = "$expected" ] || reject semantic
printf '%s\n' "$summary"
