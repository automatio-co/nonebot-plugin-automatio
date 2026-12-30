import asyncio

import nonebot
import pytest

nonebot.init(driver="~none")
assert nonebot.load_plugin("nonebot_plugin_automatio")

from nonebot_plugin_automatio import client  # noqa: E402


class Reply:
    def __init__(self, status, payload):
        self.status_code, self.payload = status, payload

    def json(self):
        return self.payload


def fake(monkeypatch, status, payload, seen):
    async def post(self, url, **kwargs):
        seen.append((url, kwargs["json"]))
        return Reply(status, payload)

    monkeypatch.setattr(client.httpx.AsyncClient, "post", post)


def test_search(monkeypatch):
    seen = []
    rows = [{"url": "https://example.com", "title": "T", "description": "D"}]
    fake(monkeypatch, 200, {"success": True, "data": {"results": rows}}, seen)
    assert asyncio.run(client.search("made-up", "q")) == "1. T\nhttps://example.com\nD"
    assert seen == [("https://automatio.ai/api/v1/tools/web_search", {"query": "q"})]


def test_read_cuts_long_text(monkeypatch):
    fake(monkeypatch, 200, {"success": True, "data": {"title": "T", "content": "abcdef"}}, [])
    assert asyncio.run(client.read("made-up", "https://example.com", 3)) == "T\n\nabc…"


def test_errors(monkeypatch):
    fake(monkeypatch, 401, {"success": False, "error": "Invalid API key"}, [])
    with pytest.raises(client.AutomatioError, match="Invalid API key"):
        asyncio.run(client.search("made-up", "q"))
    with pytest.raises(client.AutomatioError, match="AUTOMATIO_API_KEY"):
        asyncio.run(client.search("", "q"))
