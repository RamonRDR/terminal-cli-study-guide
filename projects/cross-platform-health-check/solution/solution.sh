# Cross-Platform Health Check for Bash and Zsh. Run it from the root that holds health.txt.
# It only reads. Exit status: 0 accepted report, 2 a required check failed.
reject() {
    printf 'error=%s\n' "$1" >&2
    exit 2
}

case "$(uname -s)" in
    Linux) os=linux ;;
    Darwin) os=macos ;;
    *) reject os ;;
esac

if [ -n "${BASH_VERSION:-}" ]; then
    shell="bash $BASH_VERSION"
elif [ -n "${ZSH_VERSION:-}" ]; then
    shell="zsh $ZSH_VERSION"
else
    reject shell
fi

# The lookup result is compared, never executed or shown.
tool=$(command -v sh)
case "$tool" in
    /bin/sh | /usr/bin/sh) [ -x "$tool" ] || reject tool ;;
    *) reject tool ;;
esac

[ -f health.txt ] && [ ! -L health.txt ] || reject read
printf '%s' READY | cmp -s - health.txt || reject read

printf 'os=%s\nshell=%s\ntool=OK\nread=OK\n' "$os" "$shell"
