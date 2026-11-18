default day = 1
default story = 1
default money = 0
default condition = 100
default face = 5
default hair = 5
default muscle = 5
default stress = 0

style house_button is button:   # 버튼 양식 정의
    background "#5360A0" # 버튼바탕색
    hover_background "#7885D0" # 마우스 버튼에 올리면 색 변환
    insensitive_background "#30394F"
    xsize 300 # 버튼사이즈
    ysize 70


screen house():
    # 집 배경
    add "bg M_house_room":
        blur 3
    add Solid("#00000085")
    

    # 오른쪽 활동 패널
    frame:
        xpos 1100
        ypos 80
        xysize (700, 850)
        background "#35415DDD"
        padding (28, 28)

        vbox:
            spacing 20

            text "오늘의 활동":
                size 36
                color "#F1F5FF"

            textbutton "아르바이트":
                style "house_button"
                sensitive condition >= 50 # 상호작용 조건 (컨디션이 50이상일때만 상호작용함)
                text_color "#FFFFFF"
                action [ # 이런식으로 작동하는거 리스트로 묶을 수 있음
                    SetVariable("money", money + 1000), 
                    SetVariable("condition", condition - 50)
                ]
            
            textbutton "취침":
                style "house_button"
                text_color "#FFFFFF"
                action [
                    SetVariable("day", day + 1),
                    SetVariable("condition", min(100, condition + 100))
                ]
    
    # 왼쪽 상태창
    frame: # 배경과 내부 여백이 있는 패널
        xpos 40 # 왼쪽기준 40
        ypos 80 # 오른쪽 기준 40
        xysize (450, 850)
        background "#35415DDD" # 불투명도 87퍼 네이비 색
        padding (28, 28) # 패널 내부 가로세로 여백

        vbox: # fixed대신 이걸로 해서 자동 위치 지정(자동지정 내부 컨테이너)
            spacing 20 # 내부 요소 사이 간격

            text "현재 상태": # 활동 가능한지 불가능한지 표시할거임
                size 50
                color "#f1f5ffff"
            text "DAY [day]": 
                size 35
                color "#F1F5FF"
            text "진행상황 [story]":
                size 35
                color "#F1F5FF"
            text "돈 [money]":
                size 24
                color "#F1F5FF"
            text "얼굴, 피부 [face]":
                size 24
                color "#F1F5FF"
            text "근육 [muscle]":
                size 24
                color "#F1F5FF"
            text "스트레스 [stress]":
                size 24
                color "#F1F5FF"
            text "피로도 [condition] / 100": # 피로도
                size 24
                color "#F1F5FF"
            bar: # 피로도를 나타내는 바
                value condition # 나타낼 변수값 지정
                range 100
                xsize 300
                ysize 18
                left_bar Solid("#9AC6ED")
                right_bar Solid("#465473")
