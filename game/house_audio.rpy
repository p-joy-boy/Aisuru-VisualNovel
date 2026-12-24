# ======================================================================================================================================================
# 집 BGM 및 효과음
# ======================================================================================================================================================

init python:
    renpy.music.register_channel("house_bgm", mixer="music", loop=True)
    renpy.music.register_channel("house_click", mixer="sfx", loop=False)
    renpy.music.register_channel("error_sfx", mixer="sfx", loop=False)

    def start_house_bgm():
        if not renpy.music.get_playing(channel="house_bgm"):
            renpy.music.play(
                "audio/home/tmp_bgm.mp3",
                channel="house_bgm",
                loop=True,
                fadein=0.3,
                relative_volume=1.0
            )

    def stop_house_bgm():
        renpy.music.stop(channel="house_bgm", fadeout=0.3)

    def restart_house_bgm():
        renpy.music.play(
            "audio/home/tmp_bgm.mp3",
            channel="house_bgm",
            loop=True,
            fadein=0.3,
            if_changed=False,
            relative_volume=1.0
        )

    def play_house_click():
        renpy.music.play(
            "<to 0.3>audio/home/click.mp3",
            channel="house_click",
            loop=False,
            relative_volume=0.75
        )

    def sync_house_bgm():
        activity_screens = (
            "part_time",
            "exercise",
            "wash",
            "wash_mirror",
            "shop"
        )

        if renpy.get_screen("house_transition"):
            return
        if any(renpy.get_screen(s) for s in activity_screens):
            if renpy.music.get_playing(channel="house_bgm"):
                stop_house_bgm()
        else:
            start_house_bgm()

    def play_error_sound(area="home"):
        renpy.music.play(
            "audio/" + area + "/error_sound.mp3",
            channel="error_sfx",
            loop=False,
            relative_volume=1.0,
            fadein=0,
            fadeout=0
        )

    def error_notify(message, area="home"):
        play_error_sound(area)
        renpy.notify(message)