from nonebot import on_message
from nonebot.adapters.qq import Event

from src.plugins.utils import is_owner

matcher = on_message()


@matcher.handle()
async def _(event: Event):
    raw = event.get_plaintext()
    text = raw.strip()

    if text.startswith("echo "):
        if not is_owner(event):
            message = "Exception: 你是谁 (后退)"

            if text[5:] == message:
                await matcher.finish(message[::-1])
            else:
                await matcher.finish(message)

        await matcher.finish(text[5:])
