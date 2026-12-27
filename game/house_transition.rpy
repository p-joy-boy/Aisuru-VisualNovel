# ======================================================================================================================================================
# 활동 전환 및 취침 연출
# ======================================================================================================================================================

init python:
    def request_house_activity(kind):
        if renpy.get_screen("house_transition"):
            return

        if kind == "work":
            if v2_due():
                error_notify("오늘은 스토리 준비에 집중하자.")
                return
            if last_work_day == day:
                error_notify("오늘의 아르바이트는 끝났다.")
                return
            if stress >= 80:
                error_notify("스트레스가 너무 높습니다!")
                return
            if condition < 50:
                error_notify("피로가 너무 많이 쌓였습니다!")
                return

        elif kind == "exercise":
            if last_exercise_day == day:
                error_notify("오늘의 운동은 끝났다.")
                return
            if stress >= 80:
                error_notify("스트레스가 너무 높습니다!")
                return
            if condition < 50:
                error_notify("피로가 너무 많이 쌓였습니다!")
                return

        elif kind == "wash":
            if last_wash_day == day:
                error_notify("오늘의 화장실 이용은 끝났다.")
                return

        # 활동이 가능한 경우에만 일반 클릭음 재생
        play_house_click()

        if kind != "inventory":
            stop_house_bgm()

        renpy.show_screen("house_transition", kind=kind)

    def finish_house_activity(kind):
        global story, day, last_story_day, face, condition

        if kind == "work":
            start_work()
            renpy.show_screen("part_time")

        elif kind == "exercise":
            start_exercise()
            renpy.show_screen("exercise")

        elif kind == "wash":
            start_wash()

        elif kind == "shop":
            start_shop()

        elif kind == "inventory":
            renpy.show_screen("inventory")


    def close_house_transition():
        renpy.hide_screen("house_transition")

    def apply_house_sleep():
        global day, condition, face, stress

        global last_exercise_day, last_wash_day
        recovery = v2_due()
        if recovery:
            last_exercise_day = 0
            last_wash_day = 0
        else:
            day = min(max_day, day + 1)
        condition = 100

        pillow = inventory_is_equipped("pillow")

        if not recovery:
            face = max(0, face - (2 if pillow or v2_short else 10))
        stress = max(0, stress - (13 if pillow else 10))

    def finish_house_sleep(recovery=False):
        renpy.hide_screen("house_transition")
        restart_house_bgm()
        if recovery:
            renpy.notify("회복 완료: 컨디션 100 / 스트레스 감소 / 날짜 유지")

# ======================================================================================================================================================
# 화면 전환 애니메이션
# ======================================================================================================================================================

transform house_activity_fade:
    alpha 0.0
    linear 0.25 alpha 1.0
    pause 0.4
    linear 0.25 alpha 0.0


transform house_sleep_fade:
    alpha 0.0
    linear 0.4 alpha 1.0
    pause 1.1
    linear 0.4 alpha 0.0


transform house_day_fade:
    alpha 0.0
    linear 0.2 alpha 1.0
    pause 0.5
    linear 0.2 alpha 0.0


# ======================================================================================================================================================
# 전환 화면
# ======================================================================================================================================================

screen house_transition(kind):
    key "rollback" action NullAction()
    modal True
    zorder 200

    default recovery = kind == "sleep" and v2_due()
    default sleep_applied = False
    default activity_applied = False

    if kind == "sleep":
        add Solid("#000000") at house_sleep_fade

        if not sleep_applied:
            timer 0.6 action [
                Function(apply_house_sleep),
                SetScreenVariable("sleep_applied", True)
            ]

        if sleep_applied:
            text ("휴식 완료" if recovery else "DAY %d" % day):
                align (0.5, 0.5)
                size 76
                color "#FFFFFF"
                at house_day_fade

        timer 1.9 action Function(finish_house_sleep, recovery)

    elif kind == "story":
        add Solid("#000000") at house_activity_fade
        timer 0.65 action [Hide("house_transition"), Return("story")]

    else:
        add Solid("#000000") at house_activity_fade

        if not activity_applied:
            timer 0.65 action [
                SetScreenVariable("activity_applied", True),
                Function(finish_house_activity, kind)
            ]

        timer 0.9 action Function(close_house_transition)


screen house_recovery_confirm():
    key "rollback" action NullAction()
    modal True
    zorder 180
    add Solid("#000000A0")
    key "game_menu" action Hide("house_recovery_confirm")
    frame:
        style "house_panel"
        align (.5, .5)
        xsize 900
        vbox:
            spacing 24
            text "휴식하기" size 40 color "#B5C9ED"
            text "예정된 일정에 도달했습니다. 휴식해도 날짜는 바뀌지 않습니다.\n컨디션은 100으로 회복되고 스트레스가 감소합니다.\n운동과 화장실을 다시 이용할 수 있습니다." size 28
            textbutton "휴식" style "house_button" action [Hide("house_recovery_confirm"), Function(request_house_activity, "sleep")]
            textbutton "취소" style "house_button" action Hide("house_recovery_confirm")
