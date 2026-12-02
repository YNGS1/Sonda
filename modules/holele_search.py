import asyncio
import httpx
from holehe.modules.social_media.instagram import instagram
from holehe.modules.programing.github import github
from holehe.modules.music.spotify import spotify
from holehe.modules.porn.pornhub import pornhub
from holehe.modules.social_media.tellonym import tellonym
from core.base_module import BaseModule
from core.validators import is_valid_email

def analyze_holehe_results(results):
    blocked = []
    found = []
    missing = []
    for site in results:
        if site["rateLimit"]:
            blocked.append(site["name"])
        elif site["exists"]:
            found.append(site["name"])
        else:
            missing.append(site["name"])
    return {"Probes blocked for": blocked, "Accounts found on": found, "Missing accounts for": missing}

async def run_holehe(email):
    results = []
    async with httpx.AsyncClient() as client:
        for check in (instagram, github, spotify, pornhub, tellonym):
            try:
                await check(email, client, results)
            except Exception as e:
                print(f"[skip] {check.__name__}: {e}")
    return results

class HoleheModule(BaseModule):
    def run(self, target):
        if not is_valid_email(target):
            return {"valid": False, "message": "Invalid Email Address"}
        else:
            raw = asyncio.run(run_holehe(target))
            found = analyze_holehe_results(raw)
            return {"valid": True, "results": found}

if __name__ == "__main__":
    out = asyncio.run(run_holehe("ivailo.ivanov.st.z@gmail.com"))
    print(analyze_holehe_results(out))
