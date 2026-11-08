from nonebot.adapters.qq import Event


def is_owner(event: Event):
    return event.get_user_id() == "AD6F57DA1018159F99A318AA04F6BC79"
