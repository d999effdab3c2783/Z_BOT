from nonebot import on_fullmatch
from nonebot.adapters.qq import Bot, GroupMessageCreateEvent
from nonebot.rule import to_me

from src.plugins.utils import is_owner

matcher = on_fullmatch(
    "咬你",
    rule=to_me(),
)


@matcher.handle()
async def _(bot: Bot, event: GroupMessageCreateEvent):
    if is_owner(event):
        await matcher.finish("嗷呜")

    await bot.delete_group_message(
        group_openid=event.group_openid,
        message_id=event.id,
    )

    await matcher.finish("略")
