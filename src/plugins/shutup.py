from nonebot import on_regex
from nonebot.adapters.qq import MessageSegment

matcher = on_regex(r"^汪+$")


@matcher.handle()
async def _():
    await matcher.finish(
        MessageSegment.image(
            "https://i.gtimg.cn/club/item/parcel/item/ef/eff8e099074ceea1769793c1a82e7721/raw300.gif"
        )
    )
