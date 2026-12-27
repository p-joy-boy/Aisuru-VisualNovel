# Aisuru common ending credits. No story or character state changes.
define aisuru_credit_rows = [('title', 'Aisuru'), ('sub', '아이스루'), ('sub', 'ENDING CREDITS'), ('space', ''), ('head', '1차 공동 제작'), ('name', '최현성'), ('name', '김현민'), ('name', '정유빈'), ('space', ''), ('head', '2차 개발 및 최종 완성'), ('name', '최현성'), ('body', '프로그래밍 / 시스템 구현 / 스토리 개편 / 연출 / UI'), ('space', ''), ('head', 'MUSIC CREDITS'), ('artist', 'のる'), ('body', '日記帳 / 私の日課。'), ('body', '今日はゆっくり休もう。 / 風とドライブ・ウェイ'), ('body', '夏の夜の悪夢 / 私はまだ、約束を思い出せずにいる'), ('body', '落陽 / 愛したのは、誰。'), ('artist', 'MATSU / しゃろう'), ('body', '晴れた日は公園へ / 2:23 AM'), ('artist', 'Sound Of Incense / Anonyment'), ('body', 'BGM003-緊張、切迫1 / Last Farewell'), ('artist', 'Kyaai / ゆうり (Yuli Audio Craft)'), ('body', '感動をあなたに / つのる想い'), ('artist', 'もっぴーさうんど'), ('body', '疑心暗鬼'), ('artist', '蒲鉾さちこ / いまたく / kinono'), ('body', 'ドラマティック・シティ / Jet Flight / 日常'), ('head', 'OpenTracks (DOVA-SYNDROME)'), ('body', 'https://opentracks.com'), ('space', ''), ('artist', 'Kevin MacLeod'), ('body', 'Local Forecast - Slower'), ('body', 'https://incompetech.com'), ('body', 'Licensed under CC BY 4.0'), ('body', 'https://creativecommons.org/licenses/by/4.0/'), ('space', ''), ('head', 'GAME ENGINE'), ('name', "Ren'Py 8.5.3"), ('body', 'https://www.renpy.org'), ('space', ''), ('title', 'Aisuru'), ('sub', '2026')]

transform aisuru_credit_scroll:
    ypos 1080
    linear 85.0 ypos -3344

screen aisuru_credit_roll():
    modal True
    zorder 250
    add Solid("#000000")
    key "K_ESCAPE" action Return(True)
    key "game_menu" action Return(True)
    fixed:
        xsize 1920
        ysize 1080
        vbox:
            xalign 0.5
            spacing 0
            at aisuru_credit_scroll
            for kind, line in aisuru_credit_rows:
                fixed:
                    xsize 1800
                    ysize 76
                    if kind != "space":
                        text line:
                            xalign 0.5
                            yalign 0.5
                            text_align 0.5
                            font gui.interface_text_font
                            size (64 if kind == "title" else 42 if kind in ("head", "name") else 34 if kind == "artist" else 30)
                            color ("#D4C4DF" if kind in ("head", "artist", "sub") else "#FFFFFF")
    text "ESC  건너뛰기":
        xalign 0.98
        yalign 0.97
        size 22
        color "#888888"
    timer 85.0 action Return(False)

screen aisuru_credit_thanks():
    modal True
    zorder 250
    add Solid("#000000")
    text "플레이해 주셔서 감사합니다.":
        align (0.5, 0.5)
        size 48
        color "#FFFFFF"
        font gui.interface_text_font
    key "K_ESCAPE" action Return()
    key "game_menu" action Return()
    timer 5.0 action Return()

label aisuru_ending_credits:
    $ renpy.block_rollback()
    $ renpy.stop_skipping() if hasattr(renpy, "stop_skipping") else None
    $ story_clear_fx()
    $ story_stop(fade=0.8)
    window hide
    scene black
    with Fade(0.8, 0.2, 0.5)
    $ renpy.music.play("audio/story/bgm/happy.mp3", channel="music", loop=True, fadein=1.0, relative_volume=story_audio_gain.get("happy", 0.251))
    call screen aisuru_credit_roll
    if not _return:
        call screen aisuru_credit_thanks
    $ renpy.music.stop(channel="music", fadeout=1.0)
    $ renpy.block_rollback()
    return
