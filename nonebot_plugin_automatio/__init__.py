from nonebot import get_plugin_config, on_command
from nonebot.adapters import Bot, Event, Message
from nonebot.params import CommandArg
from nonebot.permission import SUPERUSER
from nonebot.plugin import PluginMetadata

from .client import AutomatioError, read, search
from .config import Config

__plugin_meta__ = PluginMetadata(
    name="Automatio",
    description="用 Automatio 搜索网页和读取网页正文 (web search and page reading)",
    usage="/search <关键词>  搜索网页\n/read <网址>  读取网页正文",
    type="application",
    homepage="https://github.com/automatio-co/nonebot-plugin-automatio",
    config=Config,
    supported_adapters=None,
)

config = get_plugin_config(Config)


async def allowed(bot: Bot, event: Event) -> bool:
    return config.automatio_everyone or await SUPERUSER(bot, event)


search_command = on_command("search", aliases={"搜索"}, rule=allowed, priority=10, block=True)
read_command = on_command("read", aliases={"读网页"}, rule=allowed, priority=10, block=True)


@search_command.handle()
async def handle_search(args: Message = CommandArg()) -> None:
    query = args.extract_plain_text().strip()
    if not query:
        await search_command.finish("用法 / usage: /search <关键词>")
    try:
        reply = await search(config.automatio_api_key, query)
    except AutomatioError as exc:
        reply = str(exc)
    await search_command.finish(reply)


@read_command.handle()
async def handle_read(args: Message = CommandArg()) -> None:
    url = args.extract_plain_text().strip()
    if not url.startswith(("http://", "https://")):
        await read_command.finish("用法 / usage: /read https://example.com")
    try:
        reply = await read(config.automatio_api_key, url, config.automatio_max_chars)
    except AutomatioError as exc:
        reply = str(exc)
    await read_command.finish(reply)
