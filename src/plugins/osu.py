from arclet.alconna import Alconna, Args, Subcommand
from nonebot.adapters.qq import MessageSegment
from nonebot.rule import to_me
from nonebot_plugin_alconna import Match, on_alconna

matcher = on_alconna(
    Alconna(
        "osu",
        Subcommand("bg", Args["id", int]),
    ),
    rule=to_me(),
)


@matcher.handle()
async def _(id: Match[int]):
    await matcher.finish(
        MessageSegment.image(
            f"https://assets.ppy.sh/beatmaps/{id.result}/covers/fullsize.jpg"
        )
    )
