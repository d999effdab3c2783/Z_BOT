from nonebot import on_fullmatch
from nonebot.adapters.qq import Event
from nonebot.rule import to_me

from src.plugins.utils import is_owner

matcher = on_fullmatch(
    "kill",
    rule=to_me(),
)


@matcher.handle()
async def _(event: Event):
    if not is_owner(event):
        await matcher.finish("Exception: 你是谁 (咬你)")

    await matcher.finish("呜 死掉了")
