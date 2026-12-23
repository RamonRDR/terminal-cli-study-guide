# Environment Inspector for Bash and Zsh. It reads two names and never lists the environment.
# Exit status: 0 accepted report, 2 required mode missing or invalid.
if [ "${M07_MODE-}" != demo ]; then
    # The rejected value is not shown: it could be private.
    printf '%s\n' 'error=mode-missing-or-invalid' >&2
    exit 2
fi
# ${NAME+x} is x when the name is set, even to an empty value.
if [ "${M07_REGION+x}" = x ]; then region=PRESENT; else region=ABSENT; fi

printf 'M07_MODE=%s\n' "$M07_MODE"
printf 'M07_REGION=%s\n' "$region"
