#!/bin/sh
# Run via /usr/bin/env -i PATH=/nonexistent /bin/sh SCRIPT DELIVERED_ROOT.
# Only shell built-ins, received product bytes, and explicitly fictional inputs.
set -eu
cd "$1"
test ! -e .git
for tool in python python3 git curl wget unzip; do
 if command -v "$tool" >/dev/null 2>&1; then exit 1; fi
done
tab='	'
for p in README.md  bootstrap/successor/PACKAGE_METADATA.md  bootstrap/successor/START_HERE.md  bootstrap/successor/protocol/GENERIC_PROJECT_CONTROL_PROTOCOL.md  bootstrap/successor/MIGRATION.md  bootstrap/successor/VERSIONING_POLICY.md  bootstrap/successor/templates/PROJECT_STATE.md  bootstrap/successor/templates/BOOTSTRAP_RETURN.md; do
 count=0
 while IFS= read -r line; do
  count=$((count+1))
 done < "$p"
 test "$count" -gt 0
 printf '%s%s%s\n' "$p" "$tab" "$count"
done
printf '\n%s\n'  'Borradores PROPOSED a partir de insumos ficticios y documentos entregados'  'A INITIALIZE. Caso Atlas confirmado nuevo; Owner por verificar. Proponer almacén de gobierno, registro vacío, roles y ref reservada de producto. Baseline NOT ESTABLISHED. Solicitar decisión sobre almacén y alcance antes de publicar.'  'B ADOPT. Caso Boreal con expedientes locales y tracker, sin pin adoptado. Comparar beneficio y costo de adopción completa, parcial y nula. Propuesta parcial de gobernar únicamente recepción y trazabilidad. Excluir flujo operativo existente sin debilitar invariantes de lo adoptado. Preparar mapeo y reversión.'  'C MIGRATE. Caso Cierzo con pin sintético v1.0 confirmado. Inventariar abiertos, decisiones congeladas y efectos UNKNOWN. Proponer mapa, corte y recuperación. Mantener caso UNKNOWN y su efecto dependiente retenido. Con pin idéntico, reconciliar.'  'Trecho de publicación pendiente de acceso real, estado, autoridad y evidencia. Ningún repositorio de proyecto fue escrito por esta sesión.'
