# ======================================================================================================================================================
# ======================================================================================================================================================
# tutorial.rpy — 공통 튜토리얼 시스템
# ======================================================================================================================================================
# ======================================================================================================================================================

# 1. 미니게임별 튜토리얼 완료 여부

default tutorial_completed = {
    "work": False,
    "exercise": False,
    "wash": False,
    "wash_mirror": False,
    "shop": False
}
default tutorial_active = False

# ======================================================================================================================================================
# ======================================================================================================================================================
# 2. 아르바이트 튜토리얼 데이터
# ======================================================================================================================================================
# ======================================================================================================================================================

define work_tutorial_data = [
    {
        "title": "편의점 아르바이트",
        "description": "편의점에 방문하는 손님들의 상품을 계산하고 급여를 받으세요.\n목표 인원을 모두 응대하면 아르바이트가 종료됩니다.",
        "highlight": []
    },

    {
        "title": "상품 스캔",
        "description": "손님이 계산대에 올려놓은 상품을 하나씩 클릭하세요.\n스캔한 상품의 가격은 왼쪽 계산기에 자동으로 합산됩니다.\n모든 상품을 스캔하면 결제가 시작됩니다.",
        "highlight": [
            (550, 680, 770, 370),
            (20, 650, 520, 420)
        ]
    },

    {
        "title": "현금 결제",
        "description": "손님이 건네는 현금을 클릭하여 받으세요.\n받은 금액에서 상품 합계를 뺀 거스름돈을 계산기에 입력하세요.\n확인 버튼을 누른 뒤 거스름돈을 클릭하여 반환하세요.",
        "highlight": [
            (20, 650, 520, 420),
            (840, 490, 240, 130)
        ]
    },

    {
        "title": "카드 결제",
        "description": "손님이 건네는 카드를 클릭하여 받으세요.\n카드리더기의 초록색 버튼을 눌러 결제를 승인하세요.\n결제가 완료되면 카드를 클릭하여 반환하세요.",
        "highlight": [
            (1400, 690, 240, 340),
            (840, 490, 240, 130)
        ]
    },

    {
        "title": "상품 포장",
        "description": "상품이 4개 이상이면 비닐봉투에 담아야 합니다.\n상품을 하나씩 비닐봉투 위로 드래그하세요.\n모든 상품을 담았다면 봉투를 클릭하여 손님에게 전달하세요.",
        "highlight": [
            (550, 680, 770, 370),
            (1654, 778, 230, 266)
        ]
    },

    {
        "title": "급여 및 주의사항",
        "description": "손님 한 명당 500원의 급여를 받습니다.\n거스름돈 계산 실수 또는 카드 결제 실패 시 100원이 차감됩니다.\n스토리 진행도 2단계마다 응대해야 하는 손님이 한 명씩 증가합니다.",
        "highlight": [
            (1500, 30, 380, 110)
        ]
    }
]

# ======================================================================================================================================================
# ======================================================================================================================================================
# 3. 미니게임별 튜토리얼 데이터 연결
# ======================================================================================================================================================
# ======================================================================================================================================================

define exercise_tutorial_data = [{'title': '운동하기', 'description': '장애물을 피하며 달리세요.\n운동을 완료하면 근육량이 증가합니다.', 'highlight': []}, {'title': '기본 조작', 'description': 'SPACE를 눌러 지상 장애물을 뛰어넘으세요.', 'highlight': [(270, 690, 140, 160), (930, 740, 110, 110)]}, {'title': '고속 장애물', 'description': 'FAST 장애물은 빠르게 접근합니다.\n경고음과 오른쪽 위 경고 표시를 확인하세요.', 'highlight': [(1500, 190, 388, 56), (930, 740, 110, 110)]}, {'title': '충돌 주의', 'description': '충돌하면 잠시 속도가 감소합니다.\n충돌마다 피로도 소모량이 20 증가합니다.', 'highlight': [(700, 430, 520, 110)]}, {'title': '화면 정보', 'description': '왼쪽에서 거리, 속도, 충돌과 콤보를 확인하세요.\n오른쪽에서 남은 장애물과 예상 피로도 소모를 확인하세요.', 'highlight': [(32, 30, 370, 174), (1500, 30, 388, 146)]}, {'title': '운동 결과', 'description': '회피 성과에 따라 S/A/B/C 등급이 결정됩니다.\nS는 근육 +2, A는 +1의 추가 보상을 받습니다.', 'highlight': []}]
define exercise_sprint_tutorial_data = [{'title': '가속 해금', 'description': 'SHIFT를 누르면 가속합니다.\n스태미나가 소모되며 키를 떼면 회복됩니다.', 'highlight': [(32, 216, 370, 110)]}, {'title': '긴 장애물', 'description': 'SHIFT를 누른 상태에서 SPACE로 점프하세요.\n긴 장애물은 가속 점프로 피할 수 있습니다.', 'highlight': [(820, 740, 330, 110)]}]
define exercise_slide_tutorial_data = [{'title': '슬라이딩 해금', 'description': '지면에서 아래 방향키(↓)를 누르고 있으면 슬라이딩합니다.\n머리 위 장애물이 완전히 지나갈 때까지 유지하세요.', 'highlight': [(270, 740, 140, 110), (930, 500, 110, 350)]}]

# 화장실 및 거울 튜토리얼 (실제 게임 상태를 변경하지 않는 예시)
define wash_tutorial_data = [
    {"title": "자기관리", "description": "화장실에서 청결도를 높이고 스트레스를 줄일 수 있습니다.\n시설을 이용할 때마다 스트레스가 5 감소합니다.", "highlight": [(30, 25, 345, 180)]},
    {"title": "시설 이용", "description": "시설을 직접 클릭하여 이용하세요.\n샤워 +20 / 세수 +10 / 용변 +1 / 거울 +10 (완료 시)", "highlight": [(15,55,580,960),(740,80,500,420),(720,510,560,475),(1440,525,310,480)]},
    {"title": "이용 제한", "description": "화장실은 하루 한 번, 서로 다른 시설을 최대 두 개 이용할 수 있습니다.\n이용한 시설은 검게 표시되며 다시 이용할 수 없습니다.", "highlight": [(30,25,345,180),(1440,525,310,480)]}
]
define wash_mirror_tutorial_data = [
    {"title": "거울 미니게임", "description": "화면에 나타난 원을 하나씩 클릭하세요.\n모든 원을 제거하면 자동으로 화장실로 돌아갑니다.", "highlight": [(665,300,590,340)]},
    {"title": "난이도와 보상", "description": "스트레스가 높거나 피로가 쌓일수록 원이 많아집니다.\n완료하면 청결도 +10, 스트레스 -5, 행동 횟수 1회 소모됩니다.", "highlight": [(30,25,345,145)]}
]

define tutorial_data = {"work": work_tutorial_data, 'exercise': exercise_tutorial_data, 'exercise_sprint': exercise_sprint_tutorial_data, 'exercise_slide': exercise_slide_tutorial_data, 'wash': wash_tutorial_data, 'wash_mirror': wash_mirror_tutorial_data}

# ======================================================================================================================================================
# ======================================================================================================================================================
# 4. 튜토리얼 관리 함수
# ======================================================================================================================================================
# ======================================================================================================================================================

init python:
    def open_tutorial(tutorial_type):
        global tutorial_active
        if tutorial_type not in tutorial_data:
            return
        if tutorial_active:
            return
        tutorial_active = True
        renpy.show_screen("tutorial", tutorial_type=tutorial_type)

    def close_tutorial(tutorial_type):
        global tutorial_active
        tutorial_completed[tutorial_type] = True
        tutorial_active = False
        renpy.hide_screen("tutorial")
        
        # 최초 아르바이트 튜토리얼 종료
        if tutorial_type == "work":
            if work_phase == "tutorial_wait":
                create_customer()

    def check_tutorial(tutorial_type):
        if not tutorial_completed.get(tutorial_type, False):
            open_tutorial(tutorial_type)

# ======================================================================================================================================================
# ======================================================================================================================================================
# 5. 튜토리얼 UI 스타일
# ======================================================================================================================================================
# ======================================================================================================================================================

style tutorial_button:
    background Solid("#5360A0")
    hover_background Solid("#7885D0")
    insensitive_background Solid("#30394F")
    xysize (180, 55)

style tutorial_button_text:
    color "#F1F5FF"
    hover_color "#FFFFFF"
    insensitive_color "#788399"
    size 25
    xalign 0.5
    yalign 0.5

# ======================================================================================================================================================
# ======================================================================================================================================================
# 6. 공통 튜토리얼 화면
# ======================================================================================================================================================
# ======================================================================================================================================================

screen tutorial(tutorial_type):
    modal True
    zorder 90
    default step = 0
    $ pages = tutorial_data[tutorial_type]
    $ page = pages[step]

    # 미니게임별 미리보기 화면
    if tutorial_type == "work":
        use work_tutorial_preview(step)
    elif tutorial_type.startswith("exercise"):
        use exercise_tutorial_preview(tutorial_type, step)
    elif tutorial_type in ("wash", "wash_mirror"):
        use wash_tutorial_preview(tutorial_type, step)

    # 전체 화면 어둡게 처리
    add Solid("#080F1D55"):
        xysize (1920, 1080)

    # 현재 설명 중인 영역 강조
    for hx, hy, hw, hh in page["highlight"]:
        use tutorial_highlight(hx, hy, hw, hh)

    # 설명 패널
    frame:
        xalign 0.5
        # 화장실에서는 시설과 원을 가리지 않도록 설명창을 하단에 배치
        ypos (680 if tutorial_type in ("wash", "wash_mirror") else 35)
        xysize (1160, 390)
        background Solid("#35415DF5")
        padding (35, 25)

        vbox:
            spacing 15
            # 페이지 번호
            text "안내  [step + 1] / [len(pages)]":
                size 23
                color "#B5C3E8"
            # 진행도
            bar:
                value StaticValue(step + 1, len(pages))
                xysize (1090, 8)
                left_bar Solid("#A8B5EF")
                right_bar Solid("#232D43")
            # 제목
            text page["title"]:
                size 42
                color "#F1F5FF"
            # 설명
            text page["description"]:
                size 28
                color "#E1E7F4"
                line_spacing 8
                xmaximum 1090

        # 이전, 다음, 건너뛰기 버튼
        hbox:
            xalign 1.0
            yalign 1.0
            spacing 15
            textbutton "건너뛰기":
                style "tutorial_button"
                text_style "tutorial_button_text"
                action Function(
                    close_tutorial,
                    tutorial_type
                )
            textbutton "이전":
                style "tutorial_button"
                text_style "tutorial_button_text"
                sensitive step > 0
                action SetScreenVariable("step", step - 1)

            if step < len(pages) - 1:
                textbutton "다음":
                    style "tutorial_button"
                    text_style "tutorial_button_text"
                    action SetScreenVariable("step", step + 1)
            else:
                textbutton "완료":
                    style "tutorial_button"
                    text_style "tutorial_button_text"
                    action Function(close_tutorial, tutorial_type)

# ======================================================================================================================================================
# ======================================================================================================================================================
# 7. 강조 테두리
# ======================================================================================================================================================
# ======================================================================================================================================================

transform tutorial_highlight_pulse:
    alpha 1.0
    linear 0.7 alpha 0.45
    linear 0.7 alpha 1.0
    repeat

screen tutorial_highlight(hx, hy, hw, hh):
    fixed at tutorial_highlight_pulse:
        xpos hx
        ypos hy
        xysize (hw, hh)
        # 위쪽
        add Solid("#F9D99B"):
            xpos 0
            ypos 0
            xysize (hw, 4)
        # 아래쪽
        add Solid("#F9D99B"):
            xpos 0
            ypos hh - 4
            xysize (hw, 4)
        # 왼쪽
        add Solid("#F9D99B"):
            xpos 0
            ypos 0
            xysize (4, hh)
        # 오른쪽
        add Solid("#F9D99B"):
            xpos hw - 4
            ypos 0
            xysize (4, hh)

# ======================================================================================================================================================
# ======================================================================================================================================================
# 8. 아르바이트 튜토리얼 전용 미리보기
# ======================================================================================================================================================
# ======================================================================================================================================================

screen work_tutorial_preview(step):
    # 편의점 배경
    add "images/work/store_bg.png":
        xysize (1920, 1080)
    # 예시 손님
    add "images/work/young_woman.png":
        xalign 0.5
        ypos 628
        yanchor 1.0
        xysize (500, 540)
        fit "contain"
    # 계산기
    add "images/work/calculator.png":
        xpos 20
        ypos 650
        xysize (520, 420)
    # 계산기 LCD
    vbox:
        xpos 150
        ypos 705
        xsize 265
        spacing 0
        text "상품 합계: 5500원":
            size 19
            color "#263F32"
        if step == 2:
            text "받은 금액: 10000원":
                size 18
                color "#263F32"
            text "4500":
                size 24
                color "#263F32"
                xalign 1.0
        else:
            text "0":
                size 24
                color "#263F32"
                xalign 1.0
    # 카드리더기
    add "images/work/card_reader.png":
        xpos 1400
        ypos 690
        xysize (240, 340)
    if step == 3:
        text "카드 인식":
            xpos 1520
            ypos 783
            xanchor 0.5
            yanchor 0.5
            size 17
            color "#EAF5FF"
    else:
        text "결제 대기":
            xpos 1520
            ypos 783
            xanchor 0.5
            yanchor 0.5
            size 17
            color "#EAF5FF"
    # 비닐봉투
    add "images/work/plastic_bag_empty.png":
        xpos 1654
        ypos 778
        xysize (230, 266)
        fit "contain"
    # 예시 상품
    if step in (0, 1, 4):
        $ preview_products = [
            "images/work/rice_ball.png",
            "images/work/milk.png",
            "images/work/cup_ramen.png",
            "images/work/chocolate.png"
        ]
        for i, img in enumerate(preview_products):
            add img:
                xpos 570 + (i % 3) * 260
                ypos 695 + (i // 3) * 180
                xysize (220, 150)
                fit "contain"
    # 현금 결제 예시
    if step == 2:
        add "images/work/cash.png":
            xpos 850
            ypos 500
            xysize (220, 110)
            fit "contain"
        text "10000원":
            xpos 960
            ypos 555
            xanchor 0.5
            yanchor 0.5
            size 26
            color "#FFFFFF"
            outlines [(2, "#354D40", 0, 0)]
        # 거스름돈 반환 예시
        add "images/work/cash.png":
            xpos 850
            ypos 800
            xysize (220, 110)
            fit "contain"
        text "4500원 반환":
            xpos 960
            ypos 855
            xanchor 0.5
            yanchor 0.5
            size 24
            color "#FFFFFF"
            outlines [(2, "#354D40", 0, 0)]
    # 카드 결제 예시
    if step == 3:
        add "images/work/card.png":
            xpos 850
            ypos 500
            xysize (220, 110)
            fit "contain"
        # 카드 반환 예시
        add "images/work/card.png":
            xpos 850
            ypos 800
            xysize (220, 110)
            fit "contain"
    # 손님 응대 진행도
    frame:
        xpos 1500
        ypos 30
        xysize (380, 110)
        background Solid("#35415DDD")
        padding (15, 10)
        vbox:
            spacing 10
            text "손님 응대: 0 / 3":
                size 28
            bar:
                value StaticValue(0, 3)
                xysize (350, 20)
                left_bar Solid("#7885D0")
                right_bar Solid("#232D43")

# ======================================================================================================================================================
# ======================================================================================================================================================
# 운동 전용 튜토리얼 미리보기
# ======================================================================================================================================================
# ======================================================================================================================================================

screen exercise_tutorial_preview(kind, step):
    add Transform("images/exercise/bg_city.webp", xysize=(3243,1080), matrixcolor=SaturationMatrix(0.75)*BrightnessMatrix(-0.12), blur=2.0)
    if kind != "exercise_slide":
        add Transform("images/exercise/player_idle.webp", xysize=(70,120)) xpos 305 ypos 730
    frame:
        xpos 32 ypos 30 xysize (370,174)
        background Solid("#232D43E8")
        text "러닝   예시\n거리 0.0m\n속도 4.4m/s\n충돌 0회" size 27
    frame:
        xpos 1500 ypos 30 xysize (388,146)
        background Solid("#232D43E8")
        text "남은 장애물  4개\n예상 피로도  -30" size 29
    if kind == "exercise_sprint":
        frame:
            xpos 32 ypos 216 xysize (370,110)
            background Solid("#232D43E8")
            vbox:
                text "SPRINT  50 / 50" size 24
                bar value StaticValue(50,50) xysize (330,13)
        add Transform("images/exercise/obstacle_long.webp", xysize=(330,70)) xpos 820 ypos 780
    elif kind == "exercise_slide":
        add Transform("images/exercise/obstacle_air.webp", xysize=(110,350)) xpos 930 ypos 500
        add Transform("images/exercise/player_slide.webp", xysize=(134,78)) xpos 273 ypos 772
    elif step == 2:
        add Transform("images/exercise/obstacle_fast.webp", xysize=(85,85)) xpos 940 ypos 765
        frame:
            xpos 1500 ypos 190 xysize (388,56)
            background Solid("#12656F")
            text "FAST 접근 주의!" xalign 0.5 size 28
    elif step == 3:
        frame:
            xpos 700 ypos 430 xysize (520,110)
            background Solid("#A62D36F5")
            text "충돌!  속도 감소 / 피로도 +20" size 30
    else:
        add Transform("images/exercise/obstacle_normal.webp", xysize=(85,85)) xpos 940 ypos 765


# 화장실 전용 정적 미리보기 (클릭 불가, 스탯 변화 없음)
screen wash_tutorial_preview(kind, step):
    if kind == "wash":
        add "images/wash/bathroom.png" xysize (1920,1080)
        if step == 2:
            add "images/wash/toilet_mask.webp" xpos 0 ypos 0
            text "이용 완료" xpos 1595 ypos 765 xanchor .5 yanchor .5 size 28 color "#FFFFFF"
        frame:
            style "wash_panel"
            xpos 30 ypos 25
            vbox:
                spacing 8
                text "화장실 (예시)" size 32 color "#F1F5FF"
                text ("남은 행동 횟수: 1 / 2" if step == 2 else "남은 행동 횟수: 2 / 2") size 25 color "#F1F5FF"
                text "청결도: 60" size 23 color "#F1F5FF"
                text "스트레스: 20" size 23 color "#F1F5FF"
    else:
        add "images/wash/face.png" xysize (1920,1080)
        frame:
            style "wash_panel"
            xpos 30 ypos 25
            vbox:
                spacing 10
                text "거울 (예시)" size 32 color "#F1F5FF"
                text "모든 원을 클릭하세요." size 25 color "#F1F5FF"
                text "남은 원: 5 / 5" size 25 color "#F1F5FF"
        for tx, ty in [(700,350),(920,350),(1220,350),(810,570),(1110,570)]:
            text "●":
                xpos tx ypos ty
                xanchor .5 yanchor .5
                size 60 color "#ec5e5e"
                outlines [(2,"#FFFFFF",0,0)]
