import json

MC = "/servicesNS/nobody/missioncontrol/public/v2"


def _v(row, *keys):
    for k in keys:
        v = row.get(k)
        if isinstance(v, list):
            v = v[0] if v else None
        if v not in (None, ""):
            return str(v)
    return ""


def _members(row):
    return [m.strip() for m in _v(row, "members").split(",") if m.strip()]


def collaborators(service, row):
    inv, members = _v(row, "inv_id"), _members(row)
    if not inv or not members:
        return []
    return [("POSTJSON", MC + "/investigations/" + inv, {"collaborators": members}, "collaborators = " + ", ".join(members))]


def round_robin(service, row):
    inv, members = _v(row, "inv_id"), _members(row)
    if not inv or not members:
        return []
    loads = {}
    raw = row.get("loads") or []
    for pair in (raw if isinstance(raw, list) else [raw]):
        if "=" in str(pair):
            k, v = str(pair).rsplit("=", 1)
            loads[k] = int(v) if v.isdigit() else 0
    pick = sorted(members, key=lambda m: (loads.get(m, 0), m))[0]
    return [("POSTJSON", MC + "/investigations/" + inv, {"owner": pick}, "owner = " + pick + " (load " + str(loads.get(pick, 0)) + ")")]


OPS = {"collaborators": collaborators, "round_robin": round_robin}


if __name__ == "__main__":
    from restops import make_command, dispatch
    import sys
    dispatch(make_command(OPS), sys.argv, sys.stdin, sys.stdout, __name__)
