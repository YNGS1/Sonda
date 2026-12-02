import asyncio
import httpx
from holehe.modules.social_media.instagram import instagram
from holehe.modules.programing.github import github
from holehe.modules.music.spotify import spotify


def analyze_holehe_results(results):
    found = []
    for site in results:
        if site["rateLimit"]:
            continue
        elif site["exists"]:
            found.append(site["name"])
        else:
            continue
    return found

async def run_holehe(email):
    results = []
    async with httpx.AsyncClient() as client:
        for check in (instagram, github, spotify):
            try:
                await check(email, client, results)
            except Exception as e:
                print(f"[skip] {check.__name__}: {e}")
    return results

out = asyncio.run(run_holehe("aleksandar.todorov03@gmail.com"))
print(analyze_holehe_results(out))


