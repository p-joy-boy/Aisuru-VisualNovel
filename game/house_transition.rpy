# ======================================================================================================================================================
# 활동 전환 및 취침 연출
# ======================================================================================================================================================

init python:
    def request_house_activity(kind):
        if renpy.get_screen("house_transition"):
            return

        if kind == "work":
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

        elif kind == "story":
            story += 1
            day += 1
            last_story_day = day
            face = max(0, face - 20)
            condition = max(0, condition - 50)

    def close_house_transition():
        renpy.hide_screen("house_transition")

    def apply_house_sleep():
        global day, condition, face, stress

        day += 1
        condition = 100

        pillow = inventory_is_equipped("pillow")

        face = max(0, face - (2 if pillow else 10))
        stress = max(0, stress - (13 if pillow else 10))

    def finish_house_sleep():
        renpy.hide_screen("house_transition")
        restart_house_bgm()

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
    modal True
    zorder 200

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
            text "DAY [day]":
                align (0.5, 0.5)
                size 76
                color "#FFFFFF"
                at house_day_fade

        timer 1.9 action Function(finish_house_sleep)

    else:
        add Solid("#000000") at house_activity_fade

        if not activity_applied:
            timer 0.65 action [
                SetScreenVariable("activity_applied", True),
                Function(finish_house_activity, kind)
            ]

        timer 0.9 action Function(close_house_transition)
