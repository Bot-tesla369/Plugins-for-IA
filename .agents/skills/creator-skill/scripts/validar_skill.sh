#!/bin/sh

fail() {
    printf '%s\n' "$1" >&2
    exit 1
}

[ "$#" -eq 1 ] && [ -d "$1" ] || fail "Uso: $0 <carpeta-de-skill>"
case "$1" in
    /*) folder=$1 ;;
    *) folder=./$1 ;;
esac
skill_file=$folder/SKILL.md
[ -f "$skill_file" ] && [ -r "$skill_file" ] || fail "$skill_file: falta SKILL.md o no se puede leer."
folder_name=$(basename "$folder") || exit 1

local_links=$(LC_ALL=C awk -v folder_name="$folder_name" '
    function trim(value) {
        sub(/^[[:space:]]+/, "", value)
        sub(/[[:space:]]+$/, "", value)
        return value
    }
    function scalar(value, quote, i, rest) {
        quote = substr(value, 1, 1)
        if (quote == "\"" || quote == apostrophe) {
            for (i = 2; i <= length(value); i++) {
                if (quote == "\"" && substr(value, i, 1) == "\\") { i++; continue }
                if (substr(value, i, 1) != quote) continue
                if (quote == apostrophe && substr(value, i + 1, 1) == apostrophe) { i++; continue }
                rest = trim(substr(value, i + 1))
                if (rest == "" || rest ~ /^#/) return substr(value, 2, i - 2)
                return ""
            }
            return ""
        }
        sub(/(^|[[:blank:]])#.*/, "", value)
        value = trim(value)
        if (value ~ /^[][{}*!&]/ || tolower(value) ~ /^(null|true|false|~)$/ ||
            value ~ /^[-+]?[0-9]+([.][0-9]+)?$/) return ""
        return value
    }
    function decode_path(path, decoded, first, second) {
        while (match(path, /%[0-9a-fA-F][0-9a-fA-F]/)) {
            first = index(hex, tolower(substr(path, RSTART + 1, 1))) - 1
            second = index(hex, tolower(substr(path, RSTART + 2, 1))) - 1
            decoded = decoded substr(path, 1, RSTART - 1) sprintf("%c", first * 16 + second)
            path = substr(path, RSTART + 3)
        }
        return decoded path
    }
    function record_link(text, path) {
        if (!match(text, /^(<[^>]+>|[^[:blank:]()<>]+(\([^()]*\)[^[:blank:]()<>]*)*)/)) return
        path = substr(text, RSTART, RLENGTH)
        if (path ~ /^</) path = substr(path, 2, length(path) - 2)
        if (path ~ /^([a-zA-Z][a-zA-Z0-9+.-]*:|\/\/)/) return
        sub(/[?#].*$/, "", path)
        if (path != "") print decode_path(path)
    }
    BEGIN {
        apostrophe = sprintf("%c", 39)
        backtick = sprintf("%c", 96)
        fence_pattern = "^(" backtick backtick backtick backtick "*|~~~~*)"
        hex = "0123456789abcdef"
    }
    { sub(/\r$/, "") }
    NR == 1 { opened = ($0 ~ /^---[[:blank:]]*$/); next }
    opened && !closed {
        if ($0 ~ /^---[[:blank:]]*$/) { closed = 1; next }
        if ($0 ~ /^name[[:blank:]]*:/) {
            multiline = 0
            sub(/^name[[:blank:]]*:[[:blank:]]*/, "")
            name = scalar($0)
            names++
        } else if ($0 ~ /^description[[:blank:]]*:/) {
            sub(/^description[[:blank:]]*:[[:blank:]]*/, "")
            multiline = ($0 ~ /^[|>][-+]?[[:blank:]]*(#.*)?$/)
            description = multiline ? "" : scalar($0)
            descriptions++
        } else if (multiline && $0 ~ /^ +[^ ]/) {
            description = description " " trim($0)
        } else if ($0 ~ /^[^[:blank:]#]/) {
            multiline = 0
        }
        next
    }
    closed {
        text = trim($0)
        if (match(text, fence_pattern)) {
            marker = substr(text, 1, 1)
            width = RLENGTH
            if (!fence) { fence = width; fence_marker = marker; next }
            if (marker == fence_marker && width >= fence && trim(substr(text, width + 1)) == "") {
                fence = 0
                next
            }
        }
        if (fence) next
        gsub(backtick "[^" backtick "]*" backtick, "codigo", text)
        if (match(text, /^\[[^]]+\]:[[:blank:]]*/)) {
            record_link(substr(text, RLENGTH + 1))
            next
        }
        while (match(text, /\[[^]]*\]\([[:blank:]]*/)) {
            text = substr(text, RSTART + RLENGTH)
            record_link(text)
        }
    }
    END {
        description = trim(description)
        # Cada byte de continuación UTF-8 pertenece al carácter anterior.
        gsub(/[\200-\277]/, "", description)
        if (!closed) print "ERROR: falta el frontmatter delimitado por ---."
        else if (names != 1 || length(name) > 64 || name !~ /^[a-z0-9]+(-[a-z0-9]+)*$/ || name != folder_name)
            print "ERROR: name debe aparecer una vez y coincidir con la carpeta en kebab-case (hasta 64 caracteres)."
        else if (descriptions != 1 || length(description) == 0 || length(description) >= 1024)
            print "ERROR: description debe aparecer una vez y contener entre 1 y 1023 caracteres."
    }
' "$skill_file") || fail "$skill_file: error al leer el archivo."

failed=0
while IFS= read -r link; do
    case "$link" in
        '') continue ;;
        'ERROR: '*)
            printf '%s: %s\n' "$skill_file" "${link#ERROR: }" >&2
            failed=1
            continue
            ;;
        /*) target=$link ;;
        *) target=$folder/$link ;;
    esac
    if [ ! -e "$target" ]; then
        printf '%s: no existe el destino del enlace %s\n' "$skill_file" "$link" >&2
        failed=1
    fi
done <<EOF
$local_links
EOF
[ "$failed" -eq 0 ] || exit 1
printf 'Skill válida: %s\n' "$folder_name"
