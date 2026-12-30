"""Automatio web search and page reading. API reference: https://automatio.ai/openapi.json"""

from typing import Any

import httpx

BASE_URL = "https://automatio.ai"


class AutomatioError(Exception):
    pass


async def call(key: str, tool: str, body: dict[str, Any]) -> dict[str, Any]:
    if not key:
        raise AutomatioError("未配置 AUTOMATIO_API_KEY / AUTOMATIO_API_KEY is not set")
    try:
        async with httpx.AsyncClient(timeout=90) as client:
            response = await client.post(
                f"{BASE_URL}/api/v1/tools/{tool}",
                json=body,
                headers={"Authorization": f"Bearer {key}", "User-Agent": "nonebot-plugin-automatio"},
            )
        payload = response.json()
    except (httpx.HTTPError, ValueError) as exc:
        raise AutomatioError(f"请求失败 / request failed ({type(exc).__name__})") from exc
    if response.status_code != 200 or payload.get("success") is False:
        raise AutomatioError(str(payload.get("error") or f"HTTP {response.status_code}"))
    data = payload.get("data")
    return data if isinstance(data, dict) else {}


async def search(key: str, query: str, limit: int = 5) -> str:
    data = await call(key, "web_search", {"query": query})
    rows = [row for row in data.get("results") or [] if isinstance(row, dict) and row.get("url")]
    if not rows:
        return "没有结果 / no results"
    return "\n\n".join(
        f"{n}. {row.get('title') or ''}\n{row['url']}\n{row.get('description') or ''}".rstrip()
        for n, row in enumerate(rows[:limit], 1)
    )


async def read(key: str, url: str, max_chars: int) -> str:
    data = await call(key, "web_read_url", {"url": url})
    text = str(data.get("content") or "")
    if len(text) > max_chars:
        text = text[:max_chars] + "…"
    return f"{data.get('title') or url}\n\n{text}".rstrip()
