# ======================================================================================================================================================
# 변수 지정
# ======================================================================================================================================================

default day = 1
default max_day = 66
define max_free_day = 5 # 자유 육성 최대날짜
default last_story_day = 1
default story = 1
default money = 0
default condition = 100
default face = 100
default muscle = 5
default stress = 0

# ======================================================================================================================================================
#  UI 정의 
# ======================================================================================================================================================

# 기본 활동 버튼
style house_button is button:
    background Solid("#5360A0")
    hover_background Solid("#7885D0")
    insensitive_background Solid("#30394F")
    xsize 644
    ysize 70

# 버튼 내부 텍스트
style house_button_text is button_text:
    color "#F1F5FF"
    hover_color "#FFFFFF"
    insensitive_color "#8791A8"
    size 28
    xalign 0.5
    yalign 0.5

# 스토리 진행 버튼
style house_story_button is house_button: # 하우스버튼 상속
    background Solid("#796A9C")
    hover_background Solid("#9B8BC2")

style house_story_button_text is house_button_text:
    color "#FFFFFF"

# 기본 패널
style house_panel is frame:
    background Solid("#35415DDD")
    padding (28, 28)

# 패널 내부의 작은 패널
style house_subpanel is frame:
    background Solid("#28344C")
    padding (20, 20)

# 상태창 기본 텍스트
style house_status_text is default:
    color "#F1F5FF"
    size 24

# ======================================================================================================================================================
# 공동 스텟 창 게이지
# ======================================================================================================================================================

screen house_stat(name, stat, bar_color):
    vbox:
        spacing 10

        hbox:
            xsize 394
            text name:
                style "house_status_text"
            text "[stat] / 100":
                style "house_status_text"
                xalign 1.0

        bar:
            value stat
            range 100
            xsize 394
            ysize 16
            left_bar Solid(bar_color)
            right_bar Solid("#465473")
            thumb None

# ======================================================================================================================================================
# 집 로비
# ======================================================================================================================================================

screen house():
    # 자유 육성 기간 및 스토리 강제 진행 판정
    $ free_day = day - last_story_day
    $ force_story = free_day >= max_free_day
    # 집 배경
    add "bg M_house_room":
        blur 5
    # 배경 어둡게 처리
    add Solid("#00000085")

# ======================================================================================================================================================
# 상단 제목
# ======================================================================================================================================================

    vbox:
        xpos 40
        ypos 20
        spacing 5
        text "집에서 보내는 시간":
            size 36
            color "#F1F5FF"

# ======================================================================================================================================================
# 왼쪽 상태창
# ======================================================================================================================================================

    frame:
        style "house_panel"
        xpos 40
        ypos 140
        xysize (450, 880)

        vbox:
            spacing 24
            text "현재 상태":
                size 36
                color "#F1F5FF"
            # 날짜
            text "DAY [day] / [max_day]":
                size 32
                color "#B5C9ED"
            # 소지금 및 스토리 진행도
            frame:
                style "house_subpanel"
                xfill True

                vbox:
                    spacing 12
                    text "소지금":
                        size 22
                        color "#B9C8DF"
                    text "[money]원":
                        size 38
                        color "#F1F5FF"
                    add Solid("#465473"):
                        xsize 354
                        ysize 2
                    text "스토리 진행도: [story]":
                        size 22
                        color "#B9C8DF"
            text "STATUS":
                size 20
                color "#B9C8DF"
            # 공통 스탯 게이지 호출
            use house_stat("청결", face, "#B5C9ED")
            use house_stat("근육", muscle, "#B4D8C5")
            use house_stat("스트레스", stress, "#E6B5CF")
            use house_stat("피로도", condition, "#9AC6ED")
            # 구분선
            add Solid("#596780"):
                xsize 394
                ysize 2
            # 현재 활동 가능 여부
            if force_story:
                text "스토리 진행 필요":
                    size 24
                    color "#E6B5CF"
            elif stress >= 100:
                text "스트레스 과다":
                    size 24
                    color "#E6B5CF"
            elif condition < 50:
                text "휴식 필요":
                    size 24
                    color "#E6B5CF"
            else:
                text "활동 가능":
                    size 24
                    color "#B4D8C5"
            text "자유 육성: [free_day] / [max_free_day]일":
                size 22
                color "#B9C8DF"

# ======================================================================================================================================================
# 오른쪽 활동 패널
# ======================================================================================================================================================

    frame:
        style "house_panel"
        xpos 1100
        ypos 140
        xysize (700, 880)
        vbox:
            spacing 20
            text "오늘의 활동":
                size 36
                color "#F1F5FF"
            text "무엇을 하며 시간을 보낼까?":
                size 22
                color "#B9C8DF"
            # 아르바이트
            textbutton "아르바이트":
                style "house_button"
                text_style "house_button_text"
                sensitive not force_story

                if last_work_day == day:
                    action Notify("오늘의 아르바이트는 끝났다.")

                elif stress >= 100:
                    action Notify("스트레스가 너무 높습니다!")

                elif condition < 50:
                    action Notify("피로도가 너무 높습니다!")

                else:
                    action [
                        Function(start_work),
                        Show("part_time")
                    ]
                    
                # action [
                #         SetVariable("money", money + 1000),
                #         SetVariable("condition", condition - 50),
                #         SetVariable("stress", min(100, stress + 10)),
                #         SetVariable("face", max(0, face - 5)),
                #         Hide("part_time")
                #     ]
            # 상점 및 외출
            textbutton "편의점":
                style "house_button"
                text_style "house_button_text"
                sensitive not force_story

                if stress >= 100:
                    action Notify("스트레스가 너무 높습니다!") # 화면에 띙 하고 띄워줌

                elif condition < 50:
                    action Notify("피로도가 너무 높습니다!")
            # 운동
            textbutton "운동":
                style "house_button"
                text_style "house_button_text"
                sensitive not force_story

                if stress >= 100:
                    action Notify("스트레스가 너무 높습니다!") # 화면에 띙 하고 띄워줌

                elif condition < 50:
                    action Notify("피로도가 너무 높습니다!")
                    
                else:
                    action NullAction() # 운동 만들면 수정
            # 세안
            textbutton "세안":
                style "house_button"
                text_style "house_button_text"
                sensitive not force_story
                action NullAction() # 세안 만들면 수정
            # 취침
            textbutton "취침":
                style "house_button"
                text_style "house_button_text"
                sensitive not force_story
                action [
                    SetVariable("day", day + 1),
                    SetVariable("condition", 100),
                    SetVariable("face", max(0, face - 5)),
                    SetVariable("stress", max(0, stress - 3))
                ]
            # 구분선
            add Solid("#596780"):
                xsize 644
                ysize 2
            # 스토리 진행
            textbutton "스토리 진행":
                style "house_story_button"
                text_style "house_story_button_text"
                action [
                    SetVariable("story", story + 1),
                    SetVariable("day", day + 1),
                    SetVariable("last_story_day", day + 1)
                ]