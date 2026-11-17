from arclet.alconna import Alconna
from nonebot_plugin_alconna import on_alconna

matches = ("kkg", "看看狗")
matcher = on_alconna(
    Alconna(matches),
)


@matcher.handle()
async def _():
    await matcher.finish("没有找到符合条件的狗")
