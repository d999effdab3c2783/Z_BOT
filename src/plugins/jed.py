import random

from nonebot import on_fullmatch
from nonebot.adapters.qq import Event
from nonebot.rule import to_me

from src.plugins.utils import is_owner

matcher = on_fullmatch(
    "揪耳朵",
    rule=to_me(),
)


@matcher.handle()
async def _(event: Event):
    if is_owner(event):
        await matcher.finish("呜汪")

    await matcher.finish(
        random.choice(
            [
                "呜",
                "呜呜",
                "呜呜呜",
                "咬你",
                "咬死你",
                "我咬死你",
                "杀了你",
                "我杀了你",
            ]
        )
    )
