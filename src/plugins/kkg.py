from nonebot import on_shell_command

matches = ("kkg", "看看狗")
matcher = on_shell_command(matches)


@matcher.handle()
async def _():
    await matcher.finish("没有找到符合条件的狗")
