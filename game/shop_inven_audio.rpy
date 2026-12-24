# V5 — 편의점 및 인벤토리 사운드
init python:
    renpy.music.register_channel("shop_bgm", mixer="music", loop=True)
    renpy.music.register_channel("shop_click", mixer="sfx", loop=False, stop_on_mute=True)
    renpy.music.register_channel("shop_sfx", mixer="sfx", loop=False, stop_on_mute=True)

    shop_audio_path = "audio/shop & inventory/"
    # 앞부분 무음을 건너뛰고 클릭은 첫 번째 소리만 재생.
    shop_sounds = {
        "click": ("<from 0.05 to 0.34>", 0.8),
        "purchase": ("<from 0.20>", 0.85),
        "equip": ("<from 0.02 to 0.48>", 0.7),
        "can_open": ("<from 0.075 to 1.04>", 0.85),
        "drink": ("<from 0.08 to 0.48>", 1.0),
        "eat": ("<from 0.045 to 1.25>", 1.0),
    }

    def play_shop_sound(key):
        segment, volume = shop_sounds[key]
        path = shop_audio_path + key + ".mp3"
        # 이전 파일명 오타도 지원.
        if key == "purchase" and not renpy.loadable(path):
            path = shop_audio_path + "purcahse.mp3"
        channel = "shop_click" if key == "click" else "shop_sfx"
        renpy.music.play(segment + path, channel=channel, loop=False,
                        fadein=0, fadeout=0, relative_volume=volume)

    def start_shop_bgm():
        renpy.music.play("<from 0.49 to 71.5>" + shop_audio_path + "shop_bgm.mp3",
                        channel="shop_bgm", loop=True, fadein=0,
                        relative_volume=0.20, if_changed=True)

    def stop_shop_bgm():
        renpy.music.stop(channel="shop_bgm", fadeout=0.4)
