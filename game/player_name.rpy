# Aisuru — player name (new game only).
# Store defaults also let older saves without these variables use the original name.
default player_surname = "마세"
default player_given_name = "센토"

init python:
    def aisuru_normalize_name(value):
        import unicodedata
        return unicodedata.normalize("NFC", value).strip()

    def aisuru_name_error(value):
        value = aisuru_normalize_name(value)
        if not value:
            return ""
        if len(value) > 10:
            return "성·이름은 각각 10자까지 입력할 수 있습니다."
        if not all(ch.isalpha() or ch in " -'·" for ch in value):
            return "이름에는 문자, 공백, 하이픈, 아포스트로피, 가운데점만 사용할 수 있습니다."
        if any(ch.isalpha() and ord(ch) not in gui.aisuru_name_supported for ch in value):
            return "게임 글꼴에서 지원하지 않는 문자가 있습니다."
        if not value[0].isalpha() or not value[-1].isalpha():
            return "성·이름의 처음과 끝은 문자로 입력해 주세요."
        return ""

    def aisuru_resolved_name(value, fallback):
        value = aisuru_normalize_name(value)
        return value or fallback

    def aisuru_player_full_name():
        return player_surname + " " + player_given_name

    def aisuru_name_has_batchim(name):
        # Korean syllables: last consonant index 0 means no batchim.
        # Other scripts use the no-batchim form because pronunciation is ambiguous.
        name = aisuru_normalize_name(name)
        if not name:
            return False
        last = ord(name[-1])
        return 0xAC00 <= last <= 0xD7A3 and (last - 0xAC00) % 28 != 0

    def aisuru_name_with(vowel_form, consonant_form):
        return player_given_name + (consonant_form if aisuru_name_has_batchim(player_given_name) else vowel_form)

    def aisuru_name_stutter():
        # Preserve the original performance for the original name.
        return "세" if player_given_name == "센토" else player_given_name[0]

    def aisuru_name_stretched(count):
        # Preserve the original drawn-out reading. Custom names keep the shout punctuation.
        return player_given_name + ("오" * count if player_given_name == "센토" else "")

style aisuru_name_field is button:
    xysize (430, 78)
    background Solid("#263652")
    hover_background Solid("#3B4D72")
    padding (18, 10)

style aisuru_name_input is input:
    font gui.interface_text_font
    size 36
    color "#F4EFFF"
    yalign 0.5

style aisuru_name_secondary is button:
    xysize (250, 68)
    background Solid("#35415D")
    hover_background Solid("#796A9C")
    insensitive_background Solid("#243046")
    padding (16, 8)

style aisuru_name_secondary_text is button_text:
    font gui.interface_text_font
    size 28
    color "#F1F5FF"
    hover_color "#FFFFFF"
    xalign 0.5
    yalign 0.5

style aisuru_name_start is aisuru_name_secondary:
    xysize (340, 68)
    background Solid("#76679C")
    hover_background Solid("#9989C1")
    insensitive_background Solid("#46516A")

style aisuru_name_start_text is aisuru_name_secondary_text:
    color "#FFFFFF"
    insensitive_color "#9CA5B8"

screen aisuru_player_name():
    modal True
    zorder 220
    default family_text = ""
    default given_text = ""
    $ family_value = ScreenVariableInputValue("family_text", default=True, returnable=False)
    $ given_value = ScreenVariableInputValue("given_text", default=False, returnable=False)
    $ family = aisuru_resolved_name(family_text, "마세")
    $ given = aisuru_resolved_name(given_text, "센토")
    $ name_error = aisuru_name_error(family_text) or aisuru_name_error(given_text)

    # Escape returns to the title; don't open save/load or roll back during setup.
    key "game_menu" action MainMenu(confirm=False)
    key "rollback" action NullAction()

    add gui.main_menu_background
    add Solid("#101A38B8")
    frame:
        align (0.5, 0.5)
        xysize (1020, 880)
        background Solid("#101A35F2")
        padding (64, 46)
        vbox:
            spacing 20
            xfill True

            text "Aisuru" font gui.interface_text_font size 72 color "#F4E7FF" xalign 0.5
            text "이름을 입력해 주세요." font gui.interface_text_font size 37 color "#F1F5FF" xalign 0.5
            add Solid("#A9B5E0") xysize (892, 2)
            text "비워 두면 기본 이름을 사용합니다. 각각 최대 10자." size 25 color "#B5C9ED" xalign 0.5

            hbox:
                spacing 28
                vbox:
                    spacing 10
                    text "성  (기본: 마세)" size 28 color "#D6C5EF"
                    button:
                        style "aisuru_name_field"
                        action family_value.Enable()
                        input:
                            value family_value
                            style "aisuru_name_input"
                            length 10
                            pixel_width 390
                            exclude "{}[]〖〗\n\r\t"
                vbox:
                    spacing 10
                    text "이름  (기본: 센토)" size 28 color "#D6C5EF"
                    button:
                        style "aisuru_name_field"
                        action given_value.Enable()
                        input:
                            value given_value
                            style "aisuru_name_input"
                            length 10
                            pixel_width 390
                            exclude "{}[]〖〗\n\r\t"

            frame:
                xysize (892, 145)
                background Solid("#202D48")
                padding (24, 18)
                vbox:
                    spacing 6
                    text "게임 내 이름" size 23 color "#B5C9ED"
                    if name_error:
                        text "입력 내용을 확인해 주세요." size 36 color "#E6B5CF"
                    else:
                        text "[family!q] [given!q]" size 40 color "#F4E7FF" xmaximum 844

            fixed:
                xysize (892, 56)
                if name_error:
                    text name_error size 24 color "#F2B8C8" xmaximum 892
                else:
                    text "입력란을 클릭해서 수정할 수 있습니다." size 24 color "#B5C9ED"

            hbox:
                spacing 26
                textbutton "뒤로":
                    style "aisuru_name_secondary"
                    action MainMenu(confirm=False)
                textbutton "기본 이름":
                    style "aisuru_name_secondary"
                    action [SetScreenVariable("family_text", "마세"), SetScreenVariable("given_text", "센토")]
                textbutton "게임 시작":
                    style "aisuru_name_start"
                    sensitive not name_error
                    action Return((family, given))
