#!/usr/bin/env bash
# Revisão cruzada. Uso: squad/bin/revisar.sh codex|claude projeto/secoes/01-x.md
set -euo pipefail
cd "$(dirname "$0")/../.."
quem="${1:-}"; alvo="${2:-}"
[[ "$quem" == codex || "$quem" == claude ]] && [[ -f "$alvo" ]] || { echo "Uso: $0 codex|claude <arquivo da seção, a partir da raiz da squad>" >&2; exit 2; }
command -v "$quem" >/dev/null || { echo "$quem não está instalado. Marque a seção como 'sem revisão cruzada'." >&2; exit 3; }
saida="projeto/revisoes/$(basename "$alvo" .md)--$quem--$(date +%Y%m%d-%H%M%S).md"
tmp="$(mktemp)"; trap 'rm -f "$tmp"' EXIT
pedido="$(cat squad/revisao.md)

Seção a revisar: $alvo"
if [[ "$quem" == codex ]]; then
  printf '%s' "$pedido" | codex exec --sandbox read-only --skip-git-repo-check --ephemeral -o "$tmp" - >&2
else
  printf '%s' "$pedido" | claude -p --tools "Read,Glob,Grep" --allowedTools "Read,Glob,Grep" > "$tmp"
fi
[[ -s "$tmp" ]] || { echo "$quem não devolveu revisão." >&2; exit 4; }
cp "$tmp" "$saida"; echo "$saida"
