"""Read a local synthetic SMAX exchange. Never import its commands or infer authority."""
import argparse
import json
import re
import sys
from pathlib import Path


def require(ok, explanation):
    if not ok:
        raise ValueError(explanation)


def pairs(items):
    d = {}
    for k, v in items:
        require(k not in d,"duplicate field")
        d[k] = v
    return d


def ident(v):
    require(type(v) is str and re.fullmatch(r"[a-zA-Z0-9][a-zA-Z0-9_.-]{0,79}",v),"invalid id")
    return v


def read(path):
    with path.open("rb") as f:
        raw = f.read(262145)
    require(len(raw) <= 262144,"input too large")
    return json.loads(raw.decode("utf-8-sig"),object_pairs_hook=pairs)


def trace(data,withdrawn=()):
    require(type(data) is dict and data.get("contract")=="smax.square.exchange.v1"
            and data.get("scope")=="SYNTHETIC_DESIGN_ONLY"
            and data.get("permissions")==[] and data.get("adoptions")==[]
            and data.get("execution")=="NOT_RUN" and data.get("independent")=="NOT_RUN"
            and "observed" in data and data["observed"] is None,"outside synthetic scope")
    ident(data.get("study_id"))
    source = data.get("source")
    require(type(source) is dict and type(source.get("revision")) is int
            and source["revision"] > 0 and type(source.get("question")) is str
            and source["question"].strip(),"missing source")
    roles = {"source":ident(source.get("role"))}
    paths = {"source":["source"]}
    seen = {}
    offers = data.get("offers")
    require(type(offers) is list and len(offers)<=256,"offer limit")
    for item in offers:
        require(type(item) is dict and type(item.get("idea")) is str
                and item["idea"].strip(),"invalid offer")
        k = ident(item.get("id"))
        if k in seen:
            require(seen[k] == item,"conflicting id")
            continue
        parent = ident(item.get("uses"))
        require(k!="source" and k not in roles and parent in paths and k!=parent,
                "missing, cyclic or forward reference")
        seen[k] = item
        roles[k] = ident(item.get("role"))
        paths[k] = paths[parent]+[k]
    gone = set(withdrawn)
    require(gone <= paths.keys(),"unknown withdrawal target")
    return [{"id":k,"role":roles[k],"path":path,"back":path[::-1],
             "status":"WITHDRAWN" if gone.intersection(path) else "LINK_ONLY"}
            for k,path in paths.items()]


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("path",type=Path)
    parser.add_argument("--withdraw",action="append",default=[])
    args = parser.parse_args()
    try:
        for row in trace(read(args.path),args.withdraw):
            print(row["role"],row["status"]," → ".join(row["path"])," / "," → ".join(row["back"]))
    except (OSError,ValueError,RecursionError) as exc:
        sys.exit("UNVERIFIED | " + str(exc))
