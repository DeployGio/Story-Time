"""Una tantum (Gio 30/12): mette l'etichetta IA ai post TikTok già programmati su Buffer. Tocca solo l'etichetta."""
import json
import sys

from . import tiktok
from .tiktok import _gql

CAMPI = "id text status dueAt channelService assets { __typename } metadata { __typename ... on TikTokPostMetadata { isAiGenerated } }"


def leggi(pid):
    return _gql("query { post(input: {id: %s}) { %s } }" % (json.dumps(pid), CAMPI))["post"]


org = tiktok.organizzazione()
q = "query { posts(input: {organizationId: %s, filter: {status: [scheduled]}}, first: 50) { edges { node { %s } } } }"
posts = [e["node"] for e in _gql(q % (json.dumps(org), CAMPI))["posts"]["edges"]]
print("programmati:", len(posts))
for p in posts:
    print("PRIMA", json.dumps(p, ensure_ascii=False))
    if "--metti" not in sys.argv or p["channelService"] != "tiktok" or p["metadata"].get("isAiGenerated"):
        continue
    d = _gql("mutation { editPost(input: {id: %s, mode: customScheduled, schedulingType: automatic, dueAt: %s, "
             "metadata: {tiktok: {isAiGenerated: true}}}) { __typename ... on MutationError { message } } }"
             % (json.dumps(p["id"]), json.dumps(p["dueAt"])))
    print("ESITO", d)
    n = leggi(p["id"])
    print("DOPO", json.dumps(n, ensure_ascii=False))
    uguali = all(n[k] == p[k] for k in ("text", "status", "dueAt", "assets"))
    print("OK" if uguali and n["metadata"].get("isAiGenerated") else "ATTENZIONE: qualcosa non torna")
    if not uguali:
        raise SystemExit(1)
