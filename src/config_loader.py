# -*- coding: utf-8 -*-
# 欧洲区云仓接入配置装载
import os

CLUSTER = {
    "eu-west-1": "JT-CloudWarehouse-Europe / eu-west",
    "eu-central-1": "JT-CloudWarehouse-Europe / eu-central",
}
CONFIG_DIR = os.path.join(os.path.dirname(__file__), "..", "config")


def load(cluster="eu-west-1"):
    if cluster not in CLUSTER:
        raise SystemExit("unknown cluster: %s" % cluster)
    path = os.path.join(CONFIG_DIR, "%s-prod.yaml" % cluster.split("-")[0] + "-prod.yaml")
    if not os.path.exists(path):
        path = os.path.join(CONFIG_DIR, "eu-prod.yaml")
    with open(path, encoding="utf-8") as f:
        return f.read()


def summary(cluster="eu-west-1"):
    body = load(cluster)
    return {
        "cluster": CLUSTER[cluster],
        "has_settle_key": "app_key" in body,
        "topics": [l.split(":", 1)[1].strip() for l in body.splitlines() if "topic:" in l],
    }


if __name__ == "__main__":
    import sys
    c = sys.argv[2] if len(sys.argv) > 2 else "eu-west-1"
    print(summary(c))
