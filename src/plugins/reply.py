from nonebot import on_fullmatch

matcher = on_fullmatch("Z")


@matcher.handle()
async def _():
    await matcher.finish("ww")
