
# ==========================================
# 스토리 시스템 변수
# ==========================================

default v2_festival_prep = "none"
default v2_a = 0
default v2_b = 0
default v2_dependency = 0
default v2_short = False
default v2_focus = "A"
default v2_movie = "A"
default v2_final = "none"
default v2_delegate = False
default v2_use_house = True
default v2_index = 0

# 생일 이벤트 관련 변수
default v2_birthday_target = None
default v2_birthday_day = 0


init python:

    # 호감도 증감
    def v2_gain(who, amount):
        global v2_a, v2_b

        if who == "A":
            v2_a += amount

        elif who == "B":
            v2_b += amount


    # 호감도가 높은 히로인 반환
    def v2_higher():
        return "A" if v2_a >= v2_b else "B"


    # 개별 엔딩 선택 가능 여부
    def v2_eligible(who):
        return (v2_a if who == "A" else v2_b) >= (10 if v2_short else 20)


    # 동시 엔딩 선택 가능 여부
    def v2_harem_eligible():
        return min(v2_a, v2_b) >= (16 if v2_short else 35) and abs(v2_a - v2_b) <= 4


    # 최종 엔딩 판정
    def v2_outcome():

        if aisuru_score() >= 47:
            return "dependency"

        # 미선택 엔딩
        if v2_final == "none":
            return "reject"

        # AI에게 고백을 위임한 경우
        if v2_delegate:
            return "dependency"

        # 두 히로인 동시 선택
        if v2_final == "both":
            return "both" if v2_harem_eligible() else "reject"

        # 개별 히로인 선택
        if v2_final in ("A", "B") and v2_eligible(v2_final):

            # 역루트 실패
            if abs(v2_a - v2_b) >= 5 and v2_final != v2_higher():
                return "wrong"

            # 개별 해피엔딩
            return v2_final

        return "reject"


# ==========================================
# 육성 시스템 진입
# ==========================================

label v2_break:

    if v2_use_house:
        if hasattr(renpy, "stop_skipping"):
            $ renpy.stop_skipping()
        else:
            $ config.skipping = None
        call screen house

    return

default v2_schedule_pos = 0
default v2_block_reasons = []
define v2_schedule = [(1, '첫 등교', 'normal', ['v2_intro', 'v2_c1', 'v2_a7', 'v2_a4', 'v2_b1']), (3, '영화 약속', 'normal', ['v2_c13', 'prepare:movie']), (9, '영화', 'movie', ['v2_movie', 'v2_ai_talk']), (11, '점심시간', 'normal', ['v2_c2']), (13, '체육대회 준비', 'normal', ['v2_b4']), (17, '체육대회', 'sports', ['v2_sports', 'v2_ai_talk']), (19, '하굣길', 'normal', ['v2_b2']), (21, '비 오는 날', 'normal', ['v2_a1']), (22, '생일 소식', 'normal', ['v2_c17']), (26, '생일', 'birthday', ['v2_birthday', 'prepare:pool']), (28, '워터파크', 'pool', ['v2_pool', 'v2_ai_talk']), (30, '자전거', 'normal', ['v2_b5']), (32, '수학여행', 'trip', ['v2_trip', 'v2_ai_talk']), (34, '어린 시절', 'normal', ['v2_b16_17']), (35, '음악실', 'normal', ['v2_a2']), (37, '학예제 준비', 'normal', ['v2_c12']), (38, '공연 준비', 'normal', ['v2_a11_12']), (40, '학예제', 'festival', ['v2_festival', 'v2_ai_talk']), (41, '전화와 문자', 'normal', ['v2_c31']), (42, '두 사람의 고민', 'normal', ['v2_a19', 'v2_b19', 'v2_c21']), (44, 'AI 서버 장애', 'normal', ['v2_c26']), (45, '갈등과 고민', 'normal', ['v2_a20', 'v2_b20', 'v2_concern']), (47, 'AI 사용 고백', 'normal', ['v2_c28']), (49, '최종 판단', 'normal', ['v2_c30']), (50, '놀이공원', 'park', ['v2_park'])]
define v2_requirements = {'normal': (40, 50, 0, 80), 'movie': (60, 50, 0, 80), 'sports': (40, 70, 15, 80), 'birthday': (60, 50, 0, 80), 'pool': (60, 70, 25, 80), 'trip': (50, 70, 25, 80), 'festival': (60, 50, 0, 70), 'park': (70, 70, 0, 60)}

init python:
    def aisuru_score():
        return v2_dependency

    def aisuru_calendar():
        return v2_schedule

    def v2_next():
        if v2_schedule_pos < len(aisuru_calendar()):
            return aisuru_calendar()[v2_schedule_pos]
        return None

    def v2_due():
        event = v2_next()
        return event is not None and day >= event[0]

    def v2_missing():
        event = v2_next()
        if event is None:
            return []
        f, c, m, s = v2_requirements[event[2]]
        return [msg for needed, msg in [
            (face < f, "청결 +%d" % (f-face)),
            (condition < c, "컨디션 +%d" % (c-condition)),
            (muscle < m, "근육 +%d" % (m-muscle)),
            (stress >= s, "스트레스 -%d" % (stress-s+1))
        ] if needed]

    def v2_sync_next():
        global v2_ai_next_event
        event = v2_next()
        if event is None:
            v2_ai_next_event = None
            return
        date, name, kind, labels = event
        hint = {"movie":"정장 9,000원 (선택)", "birthday":"목걸이 반지 각 5,000원 (선택)", "pool":"수영복 8,000원 (선택)"}.get(kind, "별도 필수 준비물 없음")
        v2_ai_next_event = (name, date) + v2_requirements[kind] + (hint,)

    def v2_request_story():
        global v2_block_reasons
        v2_block_reasons = v2_missing()
        play_house_click()
        if v2_block_reasons:
            renpy.show_screen("v2_story_block")
        else:
            renpy.show_screen("house_transition", kind="story")

screen v2_story_block():
    modal True
    zorder 110
    add Solid("#000000A0")
    frame:
        style "house_panel"
        align (.5, .5)
        xsize 1000
        vbox:
            spacing 18
            text "[player_given_name!q]: 슬슬 나가볼까..." size 30
            if face < v2_requirements[v2_next()[2]][0]:
                text "아이: 외출 전에 세안이나 샤워를 권장합니다." size 27
            if condition < v2_requirements[v2_next()[2]][1]:
                text "아이: 피로가 누적되었습니다. 휴식을 권장합니다." size 27
            if muscle < v2_requirements[v2_next()[2]][2]:
                text "아이: 예정된 활동을 위해 체력 훈련이 필요합니다." size 27
            if stress >= v2_requirements[v2_next()[2]][3]:
                text "아이: 잠시 쉬면서 스트레스를 줄이는 것이 좋겠습니다." size 27
            for reason in v2_block_reasons:
                text reason size 27 color "#E6B5CF"
            text "[player_given_name!q]: ...조금만 더 준비하고 가자." size 28
            textbutton "확인":
                style "house_button"
                action Hide("v2_story_block")
