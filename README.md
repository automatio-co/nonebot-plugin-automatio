# nonebot-plugin-automatio

在 [NoneBot2](https://nonebot.dev) 中用 [Automatio](https://automatio.ai) 搜索网页、读取网页正文。
Web search and page reading for NoneBot2, using [Automatio](https://automatio.ai).

## 安装 / Install

```bash
nb plugin install nonebot-plugin-automatio
# or: pip install nonebot-plugin-automatio
```

## 配置 / Configuration

| 配置项 / Setting | 默认 / Default | 说明 / Meaning |
| --- | --- | --- |
| `AUTOMATIO_API_KEY` | | 在 / create at [automatio.ai/integrations](https://automatio.ai/integrations?tab=api-keys) |
| `AUTOMATIO_EVERYONE` | `false` | 默认只有超级用户可用，因为每次调用都消耗你的额度。Only SUPERUSERS may call unless true, because every call uses your credits. |
| `AUTOMATIO_MAX_CHARS` | `1500` | `/read` 返回的最大字数 / longest page text in a reply |

## 指令 / Commands

- `/search <关键词>` (`/搜索`): 搜索网页 / search the web
- `/read <网址>` (`/读网页`): 读取网页正文 / read one page

NoneBot 的指令前缀由 `COMMAND_START` 决定。The command prefix follows `COMMAND_START`.

API: https://automatio.ai/openapi.json · support@automatio.ai
