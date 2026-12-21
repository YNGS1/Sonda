import maigret
import logging
from maigret import search
from maigret.sites import MaigretDatabase
from core import base_module
import os
import asyncio

DATA_PATH = os.path.join(os.path.dirname(maigret.__file__), "resources/data.json")
catalog = MaigretDatabase().load_from_path(DATA_PATH)
logger = logging.getLogger("maigret")

class MaigretSearch(base_module.BaseModule):
    def run(self, target):
        hits = asyncio.run(search(username=target, site_dict=catalog.ranked_sites_dict(top=30), logger=logger))
        found = []
        not_found = []
        inconclusive = []
        for name, info in hits.items():
            status_text = str(info["status"])
            if "Illegal" in status_text:
                continue
            elif "Claimed" in status_text:
                found.append({"site": name, "url": info.get("url_user")})

            elif "Available" in status_text:
                not_found.append(name)
            else:
                inconclusive.append(name)
        return {"accounts_found": found, "not_found": not_found, "inconclusive": inconclusive}


if __name__ == "__main__":
    print(MaigretSearch().run("YNGS"))