#!/usr/bin/env bash
# Nahrání pravidel na web (FTP) – volá workflow .github/workflows/publikace.yml.
#
# Použití: publikace.sh <navrh|release> <rok> <adresář s webem>
#
#   navrh   – web se nahraje do <FTP_DIR>/<rok>/ (snapshot návrhu, obsah složky se synchronizuje včetně mazání)
#   release – 1. Je-li v rootu verze z minulého roku (1.<rok-2020>.x), zkopíruje root do <FTP_DIR>/<minulý rok>/
#                a v archivovaném index.html přesměruje odkazy na předchozí roky o úroveň výš (../2025).
#             2. Nahraje web do rootu. Složky 20xx/ ani jiné soubory v rootu (např. .htaccess) nemaže.
#             3. Smaže složku s návrhem <FTP_DIR>/<rok>/.
#             Opakované spuštění je bezpečné: archiv se vytvoří jen jednou (podle verze v rootu).
#
# Proměnné prostředí:
#   FTP_URL       např. ftp://ftp.example.cz nebo sftp://example.cz (protokol podle hostingu)
#   FTP_USER      uživatel
#   LFTP_PASSWORD heslo (lftp ho čte přes --env-password, nedostane se do příkazové řádky)
#   FTP_DIR       cesta ke složce pravidel na serveru, např. /www/pravidla-sportovniho-lezeni
#   FTP_SSL       "force" (výchozí, vyžaduje FTPS) nebo "allow" (zkusí TLS, jinak čisté FTP)
set -euo pipefail

MODE=${1:?navrh|release}
YEAR=${2:?rok}
SITE=${3:?adresář s webem}
: "${FTP_URL:?}" "${FTP_USER:?}" "${LFTP_PASSWORD:?}" "${FTP_DIR:?}"
FTP_DIR=${FTP_DIR%/}          # pro skládání cest ("" = kořen FTP)
ROOT=${FTP_DIR:-/}            # složka pravidel samotná
case "$FTP_URL" in *://*) ;; *) FTP_URL="ftp://$FTP_URL" ;; esac   # samotný hostname → ftp://

case "${FTP_SSL:-force}" in
  force) SSL="set ftp:ssl-force true; set ftp:ssl-protect-data true" ;;
  allow) SSL="set ftp:ssl-allow true" ;;
  *) echo "FTP_SSL musí být force nebo allow" >&2; exit 2 ;;
esac

# Každé volání má tvrdý limit: lftp při výpadku spojení jinak zkouší znovu donekonečna a job by visel.
NET="set net:timeout 20; set net:max-retries 5; set net:reconnect-interval-base 5; set net:reconnect-interval-max 10; set net:persist-retries 0"
ftp() {
  timeout "${2:-900}" lftp -u "$FTP_USER" --env-password -e "$SSL; $NET; set cmd:fail-exit true; $1; bye" "$FTP_URL"
}
exists() { ftp "cls -d '$1'" 60 >/dev/null 2>&1; }
# Přenosy (mirror) se při chybě opakují; mirror napodruhé přenese jen soubory, které se liší (i useknuté).
ftp_retry() {
  local i
  for i in 1 2 3; do
    ftp "$1" && return 0
    echo "::warning::Přenos selhal (pokus $i/3), opakuji…" >&2
    sleep 10
  done
  return 1
}

# Ověření připojení hned na začátku (rychlá a srozumitelná chyba při špatném hostu/heslu/TLS)
if ! ftp "cls -d '$ROOT'" 60 >/dev/null; then
  echo "Nelze se připojit k FTP nebo neexistuje složka '$ROOT' (zkontroluj hostname, jméno, heslo, FTP_SSL a CHS_PRAVIDLA_DIR)" >&2
  exit 1
fi

case "$MODE" in
  navrh)
    echo "Návrh $YEAR → $FTP_DIR/$YEAR/"
    ftp_retry "mkdir -p -f '$FTP_DIR/$YEAR'; mirror -R --delete --no-perms --verbose=1 '$SITE' '$FTP_DIR/$YEAR'"
    ;;

  release)
    # 1. Archiv minulého roku podle verze, která je teď v rootu ("verze 1.6.167" → 2026)
    LIVE=""
    if exists "$FTP_DIR/pravidla_sl.html"; then
      LIVE=$(ftp "cat '$FTP_DIR/pravidla_sl.html'" 60 | grep -o 'id="revnumber">verze [0-9]*\.[0-9]*\.[0-9]*' | grep -o '[0-9]*\.[0-9]*\.[0-9]*$' || true)
    fi
    if [ -z "$LIVE" ]; then
      # Pojistka proti špatně nastavené FTP_DIR: release do složky bez pravidel jen při výslovném PRVNI_NASAZENI=1
      if [ "${PRVNI_NASAZENI:-0}" != 1 ]; then
        echo "V '$ROOT' není pravidla_sl.html s verzí – zkontroluj CHS_PRAVIDLA_DIR (release zastaven)" >&2
        exit 1
      fi
      echo "První nasazení do '$ROOT' – archiv se nevytváří"
    else
      LIVE_YEAR=$(( 2020 + $(echo "$LIVE" | cut -d. -f2) ))
      echo "V rootu je verze $LIVE (rok $LIVE_YEAR), vydává se rok $YEAR"
      if [ "$LIVE_YEAR" -lt "$YEAR" ]; then
        TMP=$(mktemp -d)
        echo "Archivace rootu → $FTP_DIR/$LIVE_YEAR/"
        ftp_retry "mirror --no-perms --exclude-glob 20??/ --exclude-glob .* '$ROOT' '$TMP/archiv'"
        # Odkazy na předchozí roky jsou v indexu relativní ("2025") – v archivu musí vést o úroveň výš
        sed -i -E 's#href="(20[0-9]{2})/?"#href="../\1/"#g' "$TMP/archiv/index.html"
        ftp_retry "mkdir -p -f '$FTP_DIR/$LIVE_YEAR'; mirror -R --no-perms --verbose=1 '$TMP/archiv' '$FTP_DIR/$LIVE_YEAR'"
        rm -rf "$TMP"
      fi
    fi

    # 2. Nový web do rootu (bez --delete: složky 20xx/ a cizí soubory zůstávají)
    echo "Release $YEAR → $ROOT"
    ftp_retry "mirror -R --no-perms --exclude-glob 20??/ --verbose=1 '$SITE' '$ROOT'"

    # 3. Úklid návrhu
    if exists "$FTP_DIR/$YEAR"; then
      echo "Mazání návrhu $FTP_DIR/$YEAR/"
      ftp "rm -r '$FTP_DIR/$YEAR'"
    fi
    ;;

  *) echo "Neznámý režim: $MODE" >&2; exit 2 ;;
esac
echo "Hotovo."
