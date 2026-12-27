# ======================================================================================================================================================
# ======================================================================================================================================================
# 설정값
# ======================================================================================================================================================
# ======================================================================================================================================================

# 화장실 이용 관련 변수
default last_wash_day = 0           # 마지막으로 화장실에 입장한 날짜
default wash_action_count = 0       # 현재까지 이용한 시설 개수
default wash_used_facilities = []   # 이미 이용한 시설 목록

# 거울 미니게임 관련 변수
default wash_targets = []           # 현재 남아 있는 원의 정보 (ID, X좌표, Y좌표)
default wash_target_count = 0       # 처음 생성된 전체 원의 개수

# 화장실 이용 제한 및 스트레스 감소량
define wash_max_actions = 2          # 하루 최대 행동 횟수
define wash_stress_reduction = 5     # 시설 이용 1회당 스트레스 감소량

# 시설별 이름 및 청결도 증가량
# 구조: "시설 ID": ("표시 이름", 청결도 증가량)
define wash_facilities = {
    "shower": ("샤워", 25),
    "sink": ("세수", 20),
    "toilet": ("용변", 10),
    "mirror": ("거울", 35)
}

# 거울 미니게임 난이도 설정
define wash_target_base = 3                # 기본 원 개수
define wash_target_stress_step = 10        # 스트레스 10당 원 1개 추가
define wash_target_condition_step = 10     # condition 10 감소당 원 1개 추가

# ======================================================================================================================================================
# ======================================================================================================================================================
# 기본 로직
# ======================================================================================================================================================
# ======================================================================================================================================================

init python:
    # 효과음 재생 채널 등록
    # 시설 효과음과 원 클릭 효과음을 분리하여 동시에 재생할 수 있도록 함
    renpy.music.register_channel("wash_facility_sfx", mixer="sfx", loop=False)
    renpy.music.register_channel("wash_pop_sfx", mixer="sfx", loop=False)
    renpy.music.register_channel("wash_bgm", mixer="music", loop=True)

    def wash_sound(facility):
        # 시설별 효과음 파일 이름 및 상대 음량
        # 구조: "시설 ID": ("파일 이름", 음량)
        # 음량 1.0 = 100%
        clips = {
            "shower": ("shawer", 0.85),
            "sink": ("wash_hands", 1.0),
            "toilet": ("toilet", 0.8),
            "pop": ("bubble_pop", 1.0)
        }
        name, volume = clips[facility]
        # 원 클릭 효과음은 전용 채널에서 재생
        # fadein, fadeout을 0으로 설정하여 클릭 즉시 재생
        renpy.music.play(
            "audio/wash/" + name + "_v2.wav",
            channel="wash_pop_sfx" if facility == "pop" else "wash_facility_sfx",
            loop=False,
            relative_volume=volume,
            fadein=0,
            fadeout=0
        )

    def start_wash():
        global last_wash_day, wash_action_count, wash_used_facilities
        # 하루에 한 번만 화장실에 입장할 수 있음
        if last_wash_day == day:
            error_notify("오늘은 이미 화장실을 이용했습니다.", "wash")
            return
        # 입장 날짜 기록
        last_wash_day = day
        # 행동 횟수 및 이용 시설 목록 초기화
        wash_action_count = 0
        wash_used_facilities = []
        # 화장실 화면 표시
        renpy.show_screen("wash")

        renpy.music.play(
        "audio/wash/shawer_bgm.mp3",
        channel="wash_bgm",
        loop=True,
        fadein=0.3,
        relative_volume=0.25
        )

    def can_use_wash(facility):
        # 남은 행동 횟수가 있고, 아직 이용하지 않은 시설인 경우에만 True 반환
        return (wash_action_count < wash_max_actions and facility not in wash_used_facilities)

    def complete_wash(facility):
        global wash_action_count, face, stress
        # 이용할 수 없는 시설이면 함수 종료
        if not can_use_wash(facility):
            return
        # 시설 이름 및 청결도 증가량 가져오기
        name, gain = wash_facilities[facility]
        if inventory_is_equipped("soap"):
            gain += {"sink": 10, "mirror": 5}.get(facility, 0)
        elif inventory_is_equipped("shampoo") and facility == "shower":
            gain += 15
        # 청결도 증가 (최대 100)
        face = min(100, face + gain)
        # 스트레스 감소 (최소 0)
        stress = max(0, stress - wash_stress_reduction)
        # 행동 횟수 1회 소모
        wash_action_count += 1
        # 이용한 시설을 목록에 추가하여 중복 이용 방지
        wash_used_facilities.append(facility)
        # 이용 완료 알림 표시
        renpy.notify(name + " 완료!")

    def use_wash(facility):
        if tutorial_active:
            return
        # 시설 이용 가능 여부 확인
        if not can_use_wash(facility):
            return
        # 거울은 별도의 미니게임을 실행
        if facility == "mirror":
            start_wash_mirror()
        # 샤워, 세수, 용변은 효과음 재생 후 즉시 이용 완료
        else:
            wash_sound(facility)
            complete_wash(facility)

    def finish_wash():
        # 재생 중인 효과음 정지
        renpy.music.stop(channel="wash_facility_sfx", fadeout=.15)
        renpy.music.stop(channel="wash_pop_sfx", fadeout=.05)
        # 화장실 화면 숨기기
        # 기존 집 화면이 다시 나타남
        renpy.hide_screen("wash")
        
        renpy.music.stop(channel="wash_bgm", fadeout=0.5)

    # ==================================================================================================================================================
    # 거울 미니게임 로직
    # ==================================================================================================================================================

    def start_wash_mirror():
        global wash_targets, wash_target_count
        # 거울 이용 가능 여부 확인
        if not can_use_wash("mirror"):
            return
        # 원 개수 계산
        # 기본 개수 + 스트레스에 따른 추가 개수 + 피로 상태에 따른 추가 개수
        # condition은 높을수록 충분히 휴식한 상태이므로 100-condition을 사용
        wash_target_count = (wash_target_base + int(stress // wash_target_stress_step) + int((100-condition) // wash_target_condition_step))
        # 원이 생성될 수 있는 좌표 목록
        # X좌표: 480 이상 1450 미만
        # Y좌표: 250 이상 850 미만
        # 각 좌표 사이의 간격: 110픽셀
        # 일정한 간격을 두어 원끼리 겹치는 현상 방지
        positions = [
            (x, y)
            for y, left, right in [
                (250, 480, 1440),
                (360, 480, 1440),
                (470, 590, 1330),
                (580, 700, 1220),
                (690, 810, 1110),
            ]
            for x in range(left, right, 110)
        ]
        # 원 개수를 최소 1개, 최대 생성 가능한 좌표 개수로 제한
        wash_target_count = min(len(positions), max(1, wash_target_count))
        # 좌표 목록에서 중복 없이 무작위 좌표 선택
        selected = renpy.random.sample(positions, wash_target_count)
        # 각 원에 고유 ID 부여
        # 구조: (원 ID, X좌표, Y좌표)
        wash_targets = [
            (i, x, y)
            for i, (x, y) in enumerate(selected)
        ]
        # 거울 미니게임 화면 표시
        renpy.show_screen("wash_mirror")

    def remove_wash_target(target_id):
        global wash_targets
        if tutorial_active:
            return
        # 이미 제거된 원인지 확인
        # 중복 클릭에 따른 오류 방지
        if not any(t[0] == target_id for t in wash_targets):
            return
        # 원 클릭 효과음 즉시 재생
        wash_sound("pop")
        # 클릭한 원을 목록에서 제거
        wash_targets = [
            t for t in wash_targets
            if t[0] != target_id
        ]
        # 모든 원을 제거했을 경우 미니게임 종료
        if not wash_targets:
            # 거울 화면 숨기기
            renpy.hide_screen("wash_mirror")
            # 거울 이용 완료 처리
            # 청결도 증가, 스트레스 감소, 행동 횟수 소모
            complete_wash("mirror")

# ======================================================================================================================================================
# ======================================================================================================================================================
# UI 스타일
# ======================================================================================================================================================
# ======================================================================================================================================================

# 공통 버튼 스타일
style wash_button:
    background Solid("#35415DDD")             # 기본 배경색
    hover_background Solid("#5360A0")         # 마우스 호버 배경색
    insensitive_background Solid("#30394F")   # 비활성화 배경색
    xysize (260, 60)                           # 버튼 크기
# 공통 버튼 글자 스타일
style wash_button_text:
    color "#F1F5FF"
    size 25
    xalign 0.5
    yalign 0.5
# 상태 정보 표시 패널 스타일
style wash_panel:
    background Solid("#35415DDD")
    padding (25, 18)

# ======================================================================================================================================================
# ======================================================================================================================================================
# 시설 이용 완료 애니메이션
# ======================================================================================================================================================
# ======================================================================================================================================================

# 시설 이용 완료 시 검은색 마스크가 서서히 나타나는 효과
transform wash_mask_appear:
    alpha 0.0
    linear .3 alpha 1.0

# ======================================================================================================================================================
# ======================================================================================================================================================
# 시설 클릭 영역
# ======================================================================================================================================================
# ======================================================================================================================================================

screen wash_facility(facility, x, y, w, h):
    # 시설 ID에 대응하는 검은색 마스크 이미지 경로
    $ mask = "images/wash/" + facility + "_mask.webp"
    # 이미 이용한 시설인 경우
    if facility in wash_used_facilities:
        # 시설 윤곽에 맞춰 제작한 검은색 마스크 표시
        # 마스크는 전체 화면 좌표를 기준으로 제작되었으므로
        # 화면 좌측 상단 (0, 0)에 배치
        add mask at wash_mask_appear:
            xpos 0
            ypos 0
        # 시설 중앙에 이용 완료 문구 표시
        text "이용 완료":
            xpos x+w//2
            ypos y+h//2
            xanchor .5
            yanchor .5
            size 28
            color "#FFFFFF"
    # 아직 이용하지 않은 시설인 경우
    else:
        # 배경 이미지 위에 투명한 클릭 영역 배치
        button:
            xpos x
            ypos y
            xysize (w, h)
            # 기본 상태에서는 버튼이 보이지 않음
            background None
            # 마우스를 올리면 클릭 영역을 밝게 표시
            hover_background Solid("#FFFFFF25")
            # 비활성화 상태에서는 별도 배경 표시 없음
            insensitive_background None
            # 남은 행동 횟수 및 이용 여부에 따라 클릭 제한
            sensitive can_use_wash(facility)
            # 클릭 시 해당 시설 이용
            action Function(use_wash, facility)

# ======================================================================================================================================================
# ======================================================================================================================================================
# 화장실 메인 화면
# ======================================================================================================================================================
# ======================================================================================================================================================

screen wash():
    key "rollback" action NullAction()
    # 하위 화면에 대한 입력 차단
    modal True
    # 화면 표시 우선순위
    zorder 50
    on "show" action Function(check_tutorial, "wash")
    # 화장실 배경 이미지
    add "images/wash/bathroom.png":
        xysize (1920, 1080)
    # 샤워부스 (좌측)
    use wash_facility("shower", 15, 55, 580, 960)
    # 거울 (중앙 상단)
    use wash_facility("mirror", 740, 80, 500, 420)
    # 세면대 (중앙 하단)
    use wash_facility("sink", 720, 510, 560, 475)
    # 변기 (우측)
    use wash_facility("toilet", 1440, 525, 310, 480)
    frame:
        style "wash_panel"
        xpos 30
        ypos 25
        vbox:
            spacing 8
            # 화면 제목
            text "화장실" size 32 color "#F1F5FF"
            # 남은 행동 횟수 표시
            text "남은 행동 횟수: [wash_max_actions - wash_action_count] / [wash_max_actions]" size 25 color "#F1F5FF"
            # 현재 청결도 표시
            text "청결도: [face]" size 23 color "#F1F5FF"
            # 현재 스트레스 표시
            text "스트레스: [stress]" size 23 color "#F1F5FF"
    # 도움말 다시 보기
    textbutton "?":
        style "tutorial_button"
        xpos 1810
        ypos 100
        xysize (70, 55)
        action Function(open_tutorial, "wash")
    textbutton "집으로 돌아가기":
        style "wash_button"
        xpos 1630
        ypos 25
        action Function(finish_wash)
    if wash_action_count >= wash_max_actions:
        frame:
            xalign .5
            ypos 970
            style "wash_panel"

            text "오늘의 자기관리를 완료했습니다." size 28 color "#F1F5FF"

# ======================================================================================================================================================
# ======================================================================================================================================================
# 거울 미니게임 애니메이션
# ======================================================================================================================================================
# ======================================================================================================================================================

# 원이 초기 크기에서 최대 크기까지 점차 커지는 효과
transform wash_target_grow:
    # 초기 크기: 원래 크기의 55%
    zoom .55
    # 5초에 걸쳐 원래 크기의 100%까지 증가
    linear 5.0 zoom 1.0

# ======================================================================================================================================================
# ======================================================================================================================================================
# 거울 미니게임 화면
# ======================================================================================================================================================
# ======================================================================================================================================================

screen wash_mirror():
    key "rollback" action NullAction()
    # 화장실 메인 화면에 대한 입력 차단
    modal True
    # 화장실 메인 화면(zorder 50)보다 위에 표시
    zorder 60
    on "show" action Function(check_tutorial, "wash_mirror")
    # 센토 얼굴 이미지 표시
    add "images/wash/face.png":
        xysize (1920, 1080)
    frame:
        style "wash_panel"
        xpos 30
        ypos 25
        vbox:
            spacing 10
            # 미니게임 제목
            text "거울" size 32 color "#F1F5FF"
            # 미니게임 조작 안내
            text "모든 원을 클릭하세요." size 25 color "#F1F5FF"
            # 현재 남은 원 개수 / 처음 생성된 원 개수
            text "남은 원: [len(wash_targets)] / [wash_target_count]" size 25 color "#F1F5FF"
    # 남아 있는 원 목록을 순회하며 각각의 클릭 버튼 생성
    # 튜토리얼 중 실제 원을 숨기고 입력을 차단함. 종료 후 성장 재시작.
    if not tutorial_active:
        for target_id, tx, ty in wash_targets:
            # 각 버튼에 고유 ID 부여
            # 다른 원이 제거되어 화면이 갱신될 때 버튼 식별에 사용
            textbutton "●" id ("wash_target_%d" % target_id):
                # 원의 중심 좌표
                xpos tx
                ypos ty
                xanchor .5
                yanchor .5
                # 버튼 클릭 판정 영역 크기
                xysize (70, 70)
                # 원 이외의 버튼 배경 제거
                background None
                hover_background None
                # 원의 크기 및 색상
                text_size 60
                text_color "#ec5e5e"
                # 마우스를 올렸을 때 원의 색상
                text_hover_color "#ffd4d4"
                # 원의 흰색 외곽선 (두께 2픽셀)
                text_outlines [(2, "#FFFFFF", 0, 0)]
                # 버튼 내부에서 원을 중앙에 배치
                text_xalign .5
                text_yalign .5
                # 원 성장 애니메이션 적용
                at wash_target_grow
                # 클릭 시 해당 원 제거
                action Function(remove_wash_target, target_id)
    # 도움말 다시 보기
    textbutton "?":
        style "tutorial_button"
        xpos 1810
        ypos 100
        xysize (70, 55)
        action Function(open_tutorial, "wash_mirror")
    textbutton "화장실로 돌아가기":
        style "wash_button"
        xpos 1630
        ypos 25
        # 거울 화면만 숨기고 화장실 메인 화면으로 복귀
        # 중도 종료 시 보상 지급 및 행동 횟수 소모 없음
        action Hide("wash_mirror")
