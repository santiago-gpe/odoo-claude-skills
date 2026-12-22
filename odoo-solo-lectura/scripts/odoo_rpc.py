"""Cliente JSON-RPC mínimo para Odoo con escritura bloqueada por defecto.

Uso:
  python odoo_rpc.py --base mi_base --clave RUTA_CLAVE MODELO METODO 'ARGS_JSON' ['KWARGS_JSON']
  python odoo_rpc.py --url https://tu.odoo.com --db tu_base --uid 2 --clave RUTA ...

La clave se lee de un archivo (o de la variable de entorno ODOO_CLAVE) y nunca se imprime.
Los métodos de escritura se rechazan salvo --permitir-escritura.
"""
import argparse
import json
import os
import sys
import urllib.request

BASES = {}  # agrega aquí tus bases: "nombre": ("https://url", "base_de_datos", uid)

LECTURA = {"search", "search_read", "read", "read_group", "fields_get", "search_count", "name_search", "default_get"}


def leer_clave(ruta=None):
    """Lee la clave de un archivo o de ODOO_CLAVE. Nunca la imprime."""
    clave = open(ruta, encoding="utf-8").read().strip() if ruta else os.environ.get("ODOO_CLAVE", "")
    if not clave:
        sys.exit("Falta la clave (archivo o variable ODOO_CLAVE)")
    return clave


def conectar(url, db, uid, clave, permitir_escritura=False):
    """Devuelve x(modelo, metodo, args, kwargs) listo para usar."""

    def x(modelo, metodo, args, kwargs=None):
        if metodo not in LECTURA and not permitir_escritura:
            raise PermissionError(f"'{metodo}' no es de lectura. Requiere --permitir-escritura y la aprobación de una persona.")
        payload = {
            "jsonrpc": "2.0",
            "method": "call",
            "params": {"service": "object", "method": "execute_kw",
                       "args": [db, uid, clave, modelo, metodo, args, kwargs or {}]},
            "id": 1,
        }
        req = urllib.request.Request(url + "/jsonrpc", json.dumps(payload).encode(), {"Content-Type": "application/json"})
        r = json.loads(urllib.request.urlopen(req, timeout=120).read())
        if "error" in r:
            raise RuntimeError(r["error"].get("data", {}).get("message", r["error"]))
        return r["result"]

    return x


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--base", choices=sorted(BASES) or None)
    p.add_argument("--url")
    p.add_argument("--db")
    p.add_argument("--uid", type=int)
    p.add_argument("--clave", help="archivo con la clave (o variable ODOO_CLAVE)")
    p.add_argument("--permitir-escritura", action="store_true")
    p.add_argument("modelo")
    p.add_argument("metodo")
    p.add_argument("args", nargs="?", default="[]")
    p.add_argument("kwargs", nargs="?", default="{}")
    a = p.parse_args()

    if a.base:
        url, db, uid = BASES[a.base]
    else:
        url, db, uid = a.url, a.db, a.uid
    if not (url and db and uid):
        sys.exit("Falta --base o --url/--db/--uid")
    clave = open(a.clave, encoding="utf-8").read().strip() if a.clave else os.environ.get("ODOO_CLAVE", "")
    if not clave:
        sys.exit("Falta la clave (--clave archivo o ODOO_CLAVE)")

    x = conectar(url.rstrip("/"), db, uid, clave, a.permitir_escritura)
    res = x(a.modelo, a.metodo, json.loads(a.args), json.loads(a.kwargs))
    print(json.dumps(res, ensure_ascii=False, indent=1, default=str))


if __name__ == "__main__":
    main()
