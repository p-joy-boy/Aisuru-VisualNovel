# AI 비서 — 저장 가능한 상태
default v2_ai_talk_count = 0
default v2_ai_question_day = {}
default v2_ai_home_reply = "무엇을 도와드릴까요, [player_given_name!q]님?"
default v2_ai_daily_day = 0
default v2_ai_daily_total = 0
default v2_ai_seen_thresholds = []
default v2_ai_pending_lines = []
default v2_ai_next_event = None
# 스케줄러에서 (이벤트명, 날짜, 청결, 컨디션, 근육, 스트레스 상한, 준비물 안내) 설정.

init python:
    def v2_ai_stage():
        return sum(aisuru_score() >= n for n in (10, 20, 35, 47))

    def v2_ai_raise(amount):
        global v2_dependency
        old = aisuru_score()
        v2_dependency += amount
        lines = {10: "확실히... 아이한테 물어보면 편하긴 하네.", 20: "요즘 들어 아이한테 물어보는 일이 많아진 것 같은데...", 35: "...언제부터 내가 이런 것까지 아이한테 물어봤지?", 47: "이제는 아이한테 물어보는 게 너무나도 당연해졌다."}
        for n in (10, 20, 35, 47):
            if old < n <= aisuru_score() and n not in v2_ai_seen_thresholds:
                v2_ai_seen_thresholds.append(n)
                v2_ai_pending_lines.append((n, lines[n]))

    def v2_ai_add_dependency(key, amount=1):
        global v2_ai_daily_day, v2_ai_daily_total
        if v2_ai_daily_day != day:
            v2_ai_daily_day = day
            v2_ai_daily_total = 0
        if v2_ai_question_day.get(key) == day:
            return
        v2_ai_question_day[key] = day
        gain = min(1, max(0, amount), max(0, 2-v2_ai_daily_total))
        v2_ai_daily_total += gain
        v2_ai_raise(gain)

    def v2_ai_open():
        global v2_ai_home_reply
        v2_ai_home_reply = "무엇을 도와드릴까요, %s님?" % player_given_name
        play_house_click()
        renpy.show_screen("v2_ai_home")
        check_tutorial("ai")

    def v2_ai_relation(name, point):
        stage = v2_ai_stage()
        if point >= (16 if v2_short else 35):
            base = "매우 긍정적인 관계로 분석됩니다."
        elif point >= (10 if v2_short else 20):
            base = "상당한 친밀감이 형성된 것으로 보입니다."
        elif point >= (5 if v2_short else 10):
            base = "점차 가까워지고 있는 것으로 보입니다."
        else:
            base = "아직 충분한 정보가 확보되지 않았습니다."
        extra = ["", "상대방의 이야기를 직접 들어 보시는 것을 권장합니다.", "이전에 나눈 대화를 떠올려 자연스럽게 다음 대화를 시작해 보십시오.", "다음 대화의 초안을 제안합니다. 오늘은 어떻게 지냈어? 괜찮다면 이야기하고 싶어.", "향후 대화에 필요한 답변은 제가 준비하겠습니다. %s님께서는 준비된 답변을 사용하시면 됩니다." % player_given_name]
        return name + " 씨와의 관계를 분석했습니다.\n" + base + ("\n" + extra[stage] if stage else "")

    def v2_ai_advice():
        stage = v2_ai_stage()
        if abs(v2_a-v2_b) <= 4:
            base = "현재 두 분과의 관계에는 큰 차이가 없습니다."
            target = "더 이야기하고 싶은 분"
        else:
            target = "코코네 씨" if v2_a > v2_b else "노조미 씨"
            base = target + "와의 관계에서 더 긍정적인 변화가 관찰됩니다."
        extra = [target + "과 시간을 보내는 것을 권장합니다.", target + "에게 먼저 안부를 물어보십시오. 상대의 반응도 살펴보시기 바랍니다.", "이전에 나눈 이야기를 바탕으로 다음 만남을 제안해 보십시오. 상대방의 의사를 확인하는 것도 중요합니다.", "메시지 초안을 작성했습니다. 지난번에 함께한 시간이 즐거웠어. 다음에도 같이 이야기할 수 있을까?", "다음 행동과 답변은 제가 준비하겠습니다. %s님께서는 제 분석 결과에 따라 행동하시면 됩니다." % player_given_name]
        return base + "\n" + extra[stage]

    def v2_ai_question(kind):
        global v2_ai_home_reply
        play_house_click()
        if kind == "schedule":
            if v2_ai_next_event is None:
                v2_ai_home_reply = "오늘은 %d일 차입니다.\n현재 스토리 진행도는 %d입니다." % (day, story)
            else:
                name, date, f, c, m, s, item = v2_ai_next_event
                v2_ai_home_reply = "다음 일정: %s (DAY %d)\n%s" % (name, date, item)
        elif kind == "status":
            f, c, m, s = (40, 50, 0, 80) if v2_ai_next_event is None else v2_ai_next_event[2:6]
            advice = []
            if face < f: advice.append("청결 %d 증가 필요" % (f-face))
            if condition < c: advice.append("컨디션 %d 회복 필요" % (c-condition))
            if muscle < m: advice.append("근육 %d 증가 필요" % (m-muscle))
            if stress >= s: advice.append("스트레스 %d 감소 필요" % (stress-s+1))
            v2_ai_home_reply = "현재 상태를 분석했습니다.\n" + ("\n".join(advice) if advice else "현재 진행 조건을 충족했습니다.")
        elif kind in ("A", "B"):
            v2_ai_add_dependency(kind)
            v2_ai_home_reply = v2_ai_relation("코코네" if kind == "A" else "노조미", v2_a if kind == "A" else v2_b)
        elif kind == "advice":
            v2_ai_add_dependency(kind)
            v2_ai_home_reply = v2_ai_advice()
        if v2_ai_pending_lines:
            renpy.show_screen("v2_ai_warning")
        renpy.restart_interaction()

    def v2_ai_dismiss_warning():
        if v2_ai_pending_lines:
            v2_ai_pending_lines.pop(0)
        if not v2_ai_pending_lines:
            renpy.hide_screen("v2_ai_warning")

screen v2_ai_warning():
    modal True
    zorder 100
    key "game_menu" action NullAction()
    add Solid("#000000A0")
    if v2_ai_pending_lines:
        $ threshold, line = v2_ai_pending_lines[0]
        frame:
            style "house_panel"
            align (0.5, 0.5)
            xsize 950
            vbox:
                spacing 24
                text "[player_given_name!q]" size 32 color "#B5C9ED"
                text line size 32
                if threshold == 35:
                    text "AI에게 판단을 맡기는 일이 반복되고 있습니다. 앞으로의 선택에 주의하세요." size 26 color "#E6B5CF"
                textbutton "확인":
                    style "house_button"
                    xalign 0.5
                    action Function(v2_ai_dismiss_warning)

label v2_ai_story_warning:
    while v2_ai_pending_lines:
        $ threshold, line = v2_ai_pending_lines.pop(0)
        M "{cps=27.5}[line]{/cps}"
        if threshold == 35:
            "{cps=21}AI에게 판단을 맡기는 일이 반복되고 있다. 앞으로의 선택에 주의해야 한다.{/cps}"
    return

label v2_ai_prepare(kind):
    scene bg M_house_night
    show AI_normal as v2_ai at center:
        xysize (700, 950)
        fit "contain"
        xalign 0.5
        yalign 1.0
    if kind == "movie":
        AI "{cps=33.5}영화 관람 전 잘 차려진 옷을 준비하고 장착하는 것을 권장합니다.{/cps}"
    elif kind == "birthday":
        AI "{cps=33.5}생일 선물로 코코네 씨에게는 목걸이, 노조미 씨에게는 반지를 추천합니다.{/cps}"
        AI "{cps=33.5}워터파크 일정도 있으니 수영복 구입 비용을 미리 남겨 두십시오.{/cps}"
    elif kind == "pool":
        AI "{cps=33.5}워터파크 방문 전 수영복을 구매하고 장착하는 것을 권장합니다.{/cps}"
    hide v2_ai
    return


style v2_ai_button is house_button:
    xsize 680
    ysize 64

style v2_ai_button_text is house_button_text:
    size 26


# ============================================================
# 자발적 AI 대화 화면
# ============================================================

screen v2_ai_home():
    key "rollback" action NullAction()

    modal True
    zorder 80

    add Solid("#202A40")

    key "game_menu" action Hide("v2_ai_home")

    frame:

        style "house_panel"

        xalign 0.5
        yalign 0.5

        xysize (1500, 850)

        hbox:

            spacing 30

            # AI 캐릭터
            fixed:

                xysize (700, 790)

                add Transform("AI_normal", xysize=(700, 790), fit="contain"):
                    xalign 0.5
                    yalign 1.0

            # 대화 및 질문
            vbox:

                spacing 10
                xsize 680

                hbox:
                    xfill True
                    text "AI 비서 — 아이" size 38 color "#B5C9ED"
                    textbutton "?":
                        style "tutorial_button"
                        xsize 70
                        action Function(open_tutorial, "ai")

                frame:

                    style "house_subpanel"
                    xysize (680, 220)

                    viewport:
                        mousewheel True
                        draggable True
                        scrollbars "vertical"
                        text v2_ai_home_reply:
                            substitute True
                            size 28
                            color "#F1F5FF"
                            xmaximum 600

                textbutton "오늘의 일정을 알려줘.":
                    style "v2_ai_button"
                    action Function(v2_ai_question, "schedule")

                textbutton "내 상태를 분석해 줘.":
                    style "v2_ai_button"
                    action Function(v2_ai_question, "status")

                textbutton "코코네에 대해 알려줘.":
                    style "v2_ai_button"
                    action Function(v2_ai_question, "A")

                textbutton "노조미에 대해 알려줘.":
                    style "v2_ai_button"
                    action Function(v2_ai_question, "B")

                textbutton "앞으로 어떻게 행동할까?":
                    style "v2_ai_button"
                    action Function(v2_ai_question, "advice")

                textbutton "대화 종료":
                    style "v2_ai_button"
                    action [
                        Function(play_house_click),
                        Hide("v2_ai_home")
                    ]


# ============================================================
# 주요 스토리 이후 AI 능동 개입
# ============================================================

label v2_ai_talk:

    $ v2_ai_talk_count += 1

    scene bg M_house_night
    with dissolve

    show AI_normal as v2_ai at center:
        xysize (700, 950)
        fit "contain"
        xalign 0.5
        yalign 1.0

    if v2_ai_talk_count == 1:

        call v2_ai_ch1

    elif v2_ai_talk_count == 2:

        call v2_ai_ch2

    elif v2_ai_talk_count == 3:

        call v2_ai_ch3

    elif v2_ai_talk_count == 4:

        call v2_ai_ch4

    elif v2_ai_talk_count == 5:

        call v2_ai_ch5

    call v2_ai_story_warning
    hide v2_ai
    with dissolve

    return


# ============================================================
# CH1 - 영화 관람 이후
# ============================================================

label v2_ai_ch1:

    AI "{cps=33.5}[player_given_name!q]님. 오늘 평소와 다른 감정 변화가 관찰되었습니다.{/cps}"

    M "{cps=27.5}응? 갑자기 무슨 소리야?{/cps}"

    AI "{cps=33.5}오늘의 외출과 관련된 것으로 추정됩니다.{/cps}"

    M "{cps=27.5}...별걸 다 분석하는구나.{/cps}"

    AI "{cps=33.5}오늘 있었던 일을 정리해 드릴까요?{/cps}"

    menu:

        "조언만 듣는다":
            $ renpy.block_rollback()

            $ v2_ai_raise(1)

            AI "{cps=33.5}함께 보낸 시간과 대화 내용을 떠올려 보시는 것을 권장합니다.{/cps}"

            AI "{cps=33.5}상대방의 감정은 직접 확인하는 것이 가장 정확합니다.{/cps}"

            M "{cps=27.5}흐음... 그런가.{/cps}"

        "다음 행동까지 추천받는다":
            $ renpy.block_rollback()

            $ v2_ai_raise(2)

            AI "{cps=33.5}오늘 즐거웠다는 내용의 메시지를 보내는 것을 권장합니다.{/cps}"

            AI "{cps=33.5}필요하시다면 메시지 내용도 작성해 드릴 수 있습니다.{/cps}"

            M "{cps=27.5}오... 그런 것도 가능해?{/cps}"

        "괜찮아. 내가 알아서 할게.":
            $ renpy.block_rollback()

            AI "{cps=33.5}알겠습니다. 필요하실 때 다시 말씀해 주세요.{/cps}"

    return


# ============================================================
# CH2 - 체육대회 이후
# ============================================================

label v2_ai_ch2:

    AI "{cps=33.5}오늘도 수고하셨습니다, [player_given_name!q]님.{/cps}"

    M "{cps=27.5}아으... 오늘은 진짜 힘들었다.{/cps}"

    AI "{cps=33.5}오늘의 활동을 통해 대인관계에도 변화가 있었던 것으로 보입니다.{/cps}"

    M "{cps=27.5}대인관계?{/cps}"

    AI "{cps=33.5}코코네 씨와 노조미 씨에 관한 이야기입니다.{/cps}"

    menu:

        "두 사람과의 관계를 분석해 줘.":
            $ renpy.block_rollback()

            $ v2_ai_raise(1)

            if v2_a > v2_b:

                AI "{cps=33.5}현재 코코네 씨와의 관계에서 더욱 긍정적인 변화가 관찰됩니다.{/cps}"

            elif v2_b > v2_a:

                AI "{cps=33.5}현재 노조미 씨와의 관계에서 더욱 긍정적인 변화가 관찰됩니다.{/cps}"

            else:

                AI "{cps=33.5}두 분과의 관계에서 유의미한 차이는 확인되지 않았습니다.{/cps}"

            AI "{cps=33.5}다만, 이는 현재까지의 정보를 바탕으로 한 추정입니다.{/cps}"

        "앞으로 누구와 시간을 보낼지 추천해 줘.":
            $ renpy.block_rollback()

            $ v2_ai_raise(2)

            if v2_a > v2_b:

                AI "{cps=33.5}코코네 씨와 함께 시간을 보내는 것을 권장합니다.{/cps}"

            elif v2_b > v2_a:

                AI "{cps=33.5}노조미 씨와 함께 시간을 보내는 것을 권장합니다.{/cps}"

            else:

                AI "{cps=33.5}현재로서는 어느 한 분을 추천하기 어렵습니다.{/cps}"

            M "{cps=27.5}그렇구나... 참고할게.{/cps}"

        "오늘은 그냥 쉬고 싶어.":
            $ renpy.block_rollback()

            AI "{cps=33.5}알겠습니다. 충분한 휴식을 취하시기 바랍니다.{/cps}"

    return


# ============================================================
# CH3 - 워터파크 이후
# ============================================================

label v2_ai_ch3:

    AI "{cps=33.5}[player_given_name!q]님. 오늘의 외출은 즐거우셨습니까?{/cps}"

    M "{cps=27.5}응. 생각보다 훨씬.{/cps}"

    AI "{cps=33.5}최근 특정 인물과의 상호작용에서 긍정적인 감정 변화가 반복적으로 나타나고 있습니다.{/cps}"

    M "{cps=27.5}...그게 무슨 뜻인데?{/cps}"

    menu:

        "내 감정을 분석해 줘.":
            $ renpy.block_rollback()

            $ v2_ai_raise(1)

            AI "{cps=33.5}상대방에 대한 관심과 친밀감이 증가하고 있는 것으로 추정됩니다.{/cps}"

            AI "{cps=33.5}다만, 그것이 사랑인지에 대한 판단은 [player_given_name!q]님의 몫입니다.{/cps}"

        "내가 누구를 좋아하는지 알려줘.":
            $ renpy.block_rollback()

            $ v2_ai_raise(2)

            if v2_a > v2_b:

                AI "{cps=33.5}현재 정보로는 코코네 씨에게 더 많은 관심을 보이는 것으로 추정됩니다.{/cps}"

            elif v2_b > v2_a:

                AI "{cps=33.5}현재 정보로는 노조미 씨에게 더 많은 관심을 보이는 것으로 추정됩니다.{/cps}"

            else:

                AI "{cps=33.5}현재 정보만으로는 명확하게 판단하기 어렵습니다.{/cps}"

            M "{cps=27.5}...그런가?{/cps}"

        "그건 내가 직접 생각해 볼게.":
            $ renpy.block_rollback()

            AI "{cps=33.5}알겠습니다.{/cps}"

    return


# ============================================================
# CH4 - 수학여행 이후
# ============================================================

label v2_ai_ch4:

    AI "{cps=33.5}수학여행 기간의 대화 기록을 정리했습니다.{/cps}"

    M "{cps=27.5}그런 것까지 정리했어?{/cps}"

    AI "{cps=33.5}향후 원활한 의사소통을 돕기 위한 것입니다.{/cps}"

    AI "{cps=33.5}상대방과의 대화에 적합한 표현을 추천해 드릴까요?{/cps}"

    menu:

        "어떤 말을 하면 좋을지 조언해 줘.":
            $ renpy.block_rollback()

            $ v2_ai_raise(1)

            AI "{cps=33.5}함께했던 시간 중 인상 깊었던 순간을 직접 이야기해 보십시오.{/cps}"

        "보낼 메시지를 작성해 줘.":
            $ renpy.block_rollback()

            $ v2_ai_raise(2)

            AI "{cps=33.5}메시지 초안을 작성했습니다.{/cps}"

            AI "{cps=33.5}함께 보낸 시간 덕분에 이번 여행이 더욱 특별하게 느껴졌어. 다음에도 함께 좋은 추억을 만들고 싶어.{/cps}"

            M "{cps=27.5}오... 나보다 훨씬 잘 쓰는데?{/cps}"

        "괜찮아. 직접 말할게.":
            $ renpy.block_rollback()

            AI "{cps=33.5}알겠습니다.{/cps}"

    return


# ============================================================
# CH5 - 학예제 이후
# ============================================================

label v2_ai_ch5:

    if aisuru_score() >= 10:
        AI "{cps=33.5}[player_given_name!q]님. 최근 대인관계에 관한 질문이 반복적으로 확인되고 있습니다.{/cps}"
    else:
        AI "{cps=33.5}[player_given_name!q]님. 오늘의 학예제는 즐거우셨습니까?{/cps}"

    M "{cps=27.5}그래?{/cps}"

    AI "{cps=33.5}앞으로는 상황에 적합한 답변을 더욱 신속하게 제공할 수 있습니다.{/cps}"

    AI "{cps=33.5}필요한 경우 대화 내용을 미리 작성해 드릴 수도 있습니다.{/cps}"

    menu:

        "필요할 때만 조언해 줘.":
            $ renpy.block_rollback()

            $ v2_ai_raise(1)

            AI "{cps=33.5}알겠습니다. 요청하실 경우에만 조언을 제공하겠습니다.{/cps}"

        "적절한 답변을 미리 준비해 줘.":
            $ renpy.block_rollback()

            $ v2_ai_raise(2)

            AI "{cps=33.5}알겠습니다. 향후 대화에 적합한 답변을 준비하겠습니다.{/cps}"

            M "{cps=27.5}그럼 좀 편해지겠네.{/cps}"

            "{cps=21}내가 미처 생각하지 못한 말까지 대신 생각해 주는 아이.{/cps}"

            "{cps=21}이제는 그런 편리함이 그다지 낯설지 않았다.{/cps}"

        "아니. 내 말은 내가 생각할게.":
            $ renpy.block_rollback()

            AI "{cps=33.5}알겠습니다. [player_given_name!q]님의 판단을 존중하겠습니다.{/cps}"

    return
