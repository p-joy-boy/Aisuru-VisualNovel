# ======================================================================================================================================================
# ======================================================================================================================================================
# 1. 설정값
# ======================================================================================================================================================
# ======================================================================================================================================================

define work_pay_per_customer = 1000
define work_error_penalty = 300
define register_max_length = 8

define product_data = [
    ("삼각김밥", 1200),
    ("우유", 1800),
    ("컵라면", 1500),
    ("초콜릿", 1000),
    ("샌드위치", 2500),
    ("음료수", 1600)
]

define product_images = {
    "삼각김밥": "images/work/rice_ball.png",
    "우유": "images/work/milk.png",
    "컵라면": "images/work/cup_ramen.png",
    "초콜릿": "images/work/chocolate.png",
    "샌드위치": "images/work/sandwich.png",
    "음료수": "images/work/drink.png"
}

define customer_images = [
    "images/work/grandmother.png",
    "images/work/grandfather.png",
    "images/work/young_woman.png",
    "images/work/young_man.png",
    "images/work/girl.png",
    "images/work/boy.png"
]

define customer_sizes = {
    "images/work/grandmother.png": (480, 480),
    "images/work/grandfather.png": (520, 540),
    "images/work/young_woman.png": (500, 540),
    "images/work/young_man.png": (550, 580),
    "images/work/girl.png": (340, 340),
    "images/work/boy.png": (360, 360)
}

define work_calculator_image = "images/work/calculator.png"
define work_card_reader_image = "images/work/card_reader.png"
define work_cash_image = "images/work/cash.png"
define work_card_image = "images/work/card.png"
define work_bag_image = "images/work/plastic_bag.png"
define bag_empty_image = "images/work/plastic_bag_empty.png"

# 사운드
init python:
    renpy.music.register_channel("work_bgm", mixer="music", loop=True)
    renpy.music.register_channel("work_sfx", mixer="sfx", loop=False)
    renpy.music.register_channel("work_voice", mixer="sfx", loop=False)
    renpy.music.register_channel("work_key", mixer="sfx", loop=False)
    renpy.music.register_channel("work_bell", mixer="sfx", loop=False)

define work_sounds = {
    "scan":  ("<to 0.25>audio/work/barcode_scan.mp3", 0.35),
    "key":   ("<from 0.08 to 0.23>audio/work/calculator.mp3", 1.0),
    "card":  ("audio/work/card_reader.mp3", 1.0),
    "cash":  ("<to 1.2>audio/work/cash_register.mp3", 0.8),
    "bell":  ("audio/work/door_bell.mp3", 0.6),
    "error": ("<from 0.55 to 1.1>audio/work/error.mp3", 1.0),
    "bag":   ("<from 0.6 to 1.5>audio/work/plastic_bag.mp3", 1.0),
    "place": ("<from 0.1 to 0.65>audio/work/product_place.mp3", 0.9)
}

define customer_voices = {
    "grandfather.png": ("<from 0.15 to 1.65>audio/work/grandfather.mp3", 0.45),
    "grandmother.png": ("<from 0.05 to 1.65>audio/work/grandmother.mp3", 0.5),
    "young_man.png": ("<from 2.65 to 3.8>audio/work/man.mp3", 0.7),
    "young_woman.png": ("audio/work/woman.mp3", 1.0),
    "boy.png": ("<to 1.2>audio/work/young_boy.mp3", 0.5),
    "girl.png": ("audio/work/young_girl.mp3", 1.0)
}

# ======================================================================================================================================================
# ======================================================================================================================================================
# 2. 상태 변수 — 근무 전체 / 손님별 / 결제별
# ======================================================================================================================================================
# ======================================================================================================================================================

default customer_goal = 3
default served_customers = 0
default payment_errors = 0
default last_work_day = 0
default work_session_id = 0
default work_phase = "entering"

default customer_visible = False
default product_count = 0
default work_products = []
default scanned_products = []
default packed_products = []
default hovered_product = None

default total_price = 0
default register_input = ""
default register_message = ""
default payment_method = None
default received_cash = 0
default change_money = 0
default payment_message = ""
default terminal_message = "결제 대기"

default current_customer = None

# ======================================================================================================================================================
# ======================================================================================================================================================
# 3. 게임 로직
# ======================================================================================================================================================
# ======================================================================================================================================================

init python:
    def product_position(i):
        return (560 + (i % 3) * 260, 690 + (i // 3) * 180)

    def calculate_work_salary():
        return max(0, served_customers * work_pay_per_customer - payment_errors * work_error_penalty)

    def register_key(number):
        global register_input, register_message
        if work_phase != "cash":
            return
        if number == "C":
            register_input = ""
        elif number == "←":
            register_input = register_input[:-1]
        elif len(register_input) < register_max_length:
            register_input += number
        else:
            return
        register_message = ""
        play_work_sound("key")

    def start_work(): # 알바 시작할때 한번만 실행.
        global customer_goal
        global served_customers
        global payment_errors
        global work_session_id
        global work_phase
        global customer_visible
        global current_customer

        customer_goal = 3 if v2_short else min(5, 3 + (story - 1) // 4)
        work_session_id += 1
        served_customers = 0
        payment_errors = 0

        if not tutorial_completed.get("work", False):
            # 튜토리얼 완료 전까지 손님 생성 보류
            work_phase = "tutorial_wait"
            customer_visible = False
            current_customer = None
        else:
            # 이미 튜토리얼을 완료했다면 정상 시작
            create_customer()

    def create_customer():
        global customer_visible
        global work_products
        global product_count
        global scanned_products
        global total_price
        global register_input
        global register_message
        global hovered_product
        global packed_products

        global work_phase
        global payment_method
        global received_cash
        global change_money
        global payment_message
        global terminal_message
        global current_customer

        customer_visible = True
        current_customer = renpy.random.choice(customer_images)
        play_work_sound("bell")
        product_count = 0
        scanned_products = []
        packed_products = []
        hovered_product = None

        total_price = 0
        register_input = ""
        register_message = ""

        work_phase = "entering"
        payment_method = None
        received_cash = 0
        change_money = 0
        payment_message = ""
        terminal_message = "결제 대기"

        # 상품 개수 무작위 결정
        count = renpy.random.randint(1, 3 if v2_short else 6)

        # 상품 종류 무작위 결정
        work_products = [
            renpy.random.choice(product_data)
            for i in range(count)
        ]

    def place_product():
        global product_count
        global work_phase

        if product_count < len(work_products):
            product_count += 1
            play_work_sound("place")
        if product_count == len(work_products):
            work_phase = "scan"
        else:
            work_phase = "placing"

    def scan_product(i):
        global total_price
        global hovered_product

        if work_phase not in ("placing", "scan"):
            return
        if i not in scanned_products:
            total_price += work_products[i][1]
            scanned_products.append(i)
            play_work_sound("scan")

        hovered_product = None

        # 모든 상품 스캔 완료
        if len(scanned_products) == len(work_products):
            create_payment()

        renpy.restart_interaction()

    def product_clicked(drag):
        if work_phase in ("placing", "scan"):
            i = int(drag.drag_name.split("_")[-1])
            scan_product(i)

    def create_payment():
        global work_phase
        global payment_method
        global received_cash
        global change_money
        global payment_message

        work_phase = "payment"
        payment_method = renpy.random.choice(
            ["cash", "card"]
        )

        if payment_method == "cash":
            cash_options = [
                1000, 2000, 3000, 5000,
                10000, 20000, 50000
            ]
            available_cash = [
                cash for cash in cash_options
                if cash >= total_price
            ]
            received_cash = renpy.random.choice(
                available_cash
            )
            change_money = received_cash - total_price
            payment_message = "현금으로 계산할게요."
        else:
            payment_message = "카드로 계산할게요."
        play_customer_voice()

    def receive_payment():
        global work_phase
        global register_message
        global register_input
        global terminal_message
        global payment_message

        if work_phase != "payment":
            return
        if payment_method == "cash":
            work_phase = "cash"
            register_input = ""
            register_message = "거스름돈 입력"
        else:
            work_phase = "card"
            terminal_message = "카드 인식"
            payment_message = "카드로 계산할게요."

    def confirm_register():
        global register_message
        global work_phase
        global payment_errors

        if work_phase != "cash":
            return
        if register_input == "":
            register_message = "금액을 입력하세요"
            return

        entered_money = int(register_input)

        if entered_money == change_money:
            register_message = "거스름돈 확인"
            work_phase = "cash_return"
            play_work_sound("cash")
        else:
            register_message = "금액 오류 (-%d원)" % work_error_penalty
            payment_errors += 1
            play_work_sound("error")

    def process_card():
        global work_phase
        global terminal_message

        if work_phase == "card":
            terminal_message = "결제 승인"
            work_phase = "card_return"
            play_work_sound("card")
    
    def cancel_card():
        global work_phase
        global payment_errors
        global terminal_message
        global payment_message

        if work_phase != "card":
            return
        payment_errors += 1
        terminal_message = "결제 실패!"
        payment_message = "다시 결제해 주세요."
        work_phase = "payment"
        play_work_sound("error")
        play_customer_voice()

    def finish_payment():
        global work_phase
        global payment_message
        global register_message
        global terminal_message
        global packed_products
        global hovered_product

        if work_phase not in ("cash_return", "card_return"):
            return

        register_message = "결제 완료"
        terminal_message = "결제 완료"

        packed_products = []
        hovered_product = None

        # 상품이 4개 이상이면 포장
        if len(work_products) >= 4:
            work_phase = "packing"
            payment_message = "봉투에 담아 주세요."

        # 상품이 3개 이하면 바로 퇴장 준비
        else:
            work_phase = "complete"
            payment_message = "감사합니다!"
        play_customer_voice()

    def product_dragged(drags, drop):
        global work_phase
        global payment_message
        global hovered_product

        item = drags[0]
        i = int(item.drag_name.split("_")[-1])

        # 포장 단계에서 봉투에 넣었을 경우
        if (
            work_phase == "packing"
            and drop is not None
            and drop.drag_name == "bag"
        ):
            if i not in packed_products:
                packed_products.append(i)
                play_work_sound("bag")

            hovered_product = None

            # 모든 상품 포장 완료
            if len(packed_products) == len(work_products):
                work_phase = "bag_return"
                payment_message = "봉투를 건네주세요."
                play_customer_voice()

            renpy.restart_interaction()

        # 잘못된 위치에 놓았을 경우
        else:
            x, y = product_position(i)
            item.snap(x, y, 0.3)

    def work_auto_pack():
        global packed_products, work_phase, payment_message, hovered_product
        if tutorial_active or work_phase != "packing" or not inventory_is_equipped("auto_pack"):
            return
        packed_products = list(range(len(work_products)))
        hovered_product = None
        work_phase = "bag_return"
        payment_message = "봉투를 건네주세요."
        play_work_sound("bag")
        play_customer_voice()

    def give_bag():
        global work_phase
        global payment_message

        if work_phase == "bag_return":
            work_phase = "complete"
            payment_message = "감사합니다!"
            play_work_sound("bag")
            play_customer_voice()

    def leave_customer():
        global work_phase
        global payment_message

        if work_phase == "complete":
            work_phase = "leaving"
            payment_message = ""

    def finish_customer():
        global customer_visible
        global served_customers
        global work_phase

        if work_phase != "leaving":
            return

        customer_visible = False
        served_customers += 1

        # 목표 손님 수 달성
        if served_customers >= customer_goal:
            work_phase = "work_finished"
        # 다음 손님 대기
        else:
            work_phase = "waiting"

    def finish_work():
        global money
        global condition
        global stress
        global face
        global work_phase
        global last_work_day

        if work_phase != "work_finished":
            return

        work_phase = "finished"
        # 아르바이트 완료 날짜 저장
        last_work_day = day
        # 급여 및 스탯 변화
        salary = calculate_work_salary()
        money += salary
        condition = max(0, condition - 50)
        stress = min(100, stress + 10)
        face = max(0, face - (30 + served_customers * 2))
        
        renpy.music.stop(channel="work_sfx", fadeout=0.2)
        renpy.music.stop(channel="work_voice", fadeout=0.2)
        renpy.music.stop(channel="work_key", fadeout=0.2)
        renpy.music.stop(channel="work_bell", fadeout=0.2)

        renpy.hide_screen("part_time")
        renpy.notify("아르바이트 완료! +" + str(salary) + "원")

    def start_work_audio():
        renpy.music.play("audio/work/work_bgm.mp3", channel="work_bgm", loop=True, fadein=0.3, relative_volume=0.8)

    def stop_work_audio():
        renpy.music.stop(channel="work_bgm", fadeout=0.5)
        for channel in ("work_sfx", "work_voice", "work_key", "work_bell"):
            renpy.music.stop(channel=channel, fadeout=0.2)

    def play_work_sound(name):
        channel = "work_sfx"
        if name == "key":
            channel = "work_key"
        elif name == "bell":
            channel = "work_bell"
        sound_file, volume = work_sounds[name]
        renpy.music.play(
            sound_file,
            channel=channel,
            loop=False,
            relative_volume=volume
        )

    def play_customer_voice():
        if current_customer is None:
            return
        filename = current_customer.split("/")[-1]
        if filename in customer_voices:
            sound_file, volume = customer_voices[filename]
            renpy.music.play(
                sound_file,
                channel="work_voice",
                loop=False,
                relative_volume=volume
            )

# ======================================================================================================================================================
# ======================================================================================================================================================
# 4. 애니메이션
# ======================================================================================================================================================
# ======================================================================================================================================================

transform customer_fade_in:
    alpha 0.0
    linear 0.4 alpha 1.0
transform customer_fade_out:
    alpha 1.0
    linear 0.4 alpha 0.0

# ======================================================================================================================================================
# ======================================================================================================================================================
# 5. 메인 UI
# ======================================================================================================================================================
# ======================================================================================================================================================

screen part_time():
    key "rollback" action NullAction()
    modal True
    zorder 50

    on "show" action [Function(start_work_audio), Function(check_tutorial, "work")]
    on "hide" action Function(stop_work_audio)
    on "replaced" action Function(stop_work_audio)

    add "images/work/store_bg.png":
        xpos 0
        ypos 0
        xysize (1920, 1080)

    use cash_register()
    use card_terminal()
    use work_customer()
    use work_items()
    use work_payment()

    if work_phase == "packing" and inventory_is_equipped("auto_pack") and not tutorial_active:
        textbutton "자동 봉지 담기":
            xpos 1640
            ypos 650
            xysize (250, 55)
            style "house_button"
            text_size 22
            action Function(work_auto_pack)

    use work_progress()
    use work_result()

    # 튜토리얼 재열람 버튼
    textbutton "?":

        xpos 1810
        ypos 155

        xysize (70, 55)

        style "tutorial_button"
        text_style "tutorial_button_text"

        sensitive not tutorial_active and work_phase != "work_finished"

        action Function(open_tutorial, "work")


    # 튜토리얼 중에는 게임 진행 정지
    if not tutorial_active:
        # 손님 등장
        if work_phase == "entering":
            timer 0.4 action Function(place_product)

        # 상품 배치
        elif work_phase == "placing":
            timer 0.3 repeat True action Function(place_product)

        # 결제 및 포장 완료
        elif work_phase == "complete":
            timer 0.3 action Function(leave_customer)

        # 손님 퇴장
        elif work_phase == "leaving":
            timer 0.4 action Function(finish_customer)

        # 다음 손님 등장
        elif work_phase == "waiting":
            timer 0.3 action Function(create_customer)

        # 아르바이트 종료
        elif work_phase == "work_finished":
            timer 2.0 action Function(finish_work)


# ======================================================================================================================================================
# ======================================================================================================================================================
# 6. 손님 응대 진행도 UI
# ======================================================================================================================================================
# ======================================================================================================================================================

screen work_progress():
    frame:
        xpos 1500
        ypos 30
        xysize (380, 110)
        background Solid("#35415DDD")
        padding (15, 10)
        vbox:
            spacing 10
            text "손님 응대: [served_customers] / [customer_goal]":
                size 28
            bar:
                value StaticValue(served_customers, customer_goal)
                xysize (350, 20)
                left_bar Solid("#7885D0")
                right_bar Solid("#232D43")

# ======================================================================================================================================================
# ======================================================================================================================================================
# 7. 계산기 UI
# ======================================================================================================================================================
# ======================================================================================================================================================

screen cash_register():

    fixed:
        xpos 20
        ypos 650
        xysize (520, 420)
        add "images/work/calculator.png":
            xysize (520, 420)
        # LCD 화면
        fixed:
            xpos 130
            ypos 53
            xysize (265, 80)
            text "상품 합계: [total_price:,]원":
                xpos 0
                ypos 0
                size 16
                color "#263F32"
            if work_phase in ("cash", "cash_return"):
                text "받은 금액: [received_cash:,]원":
                    xpos 0
                    ypos 19
                    size 16
                    color "#263F32"
                if inventory_is_equipped("calculator") and not tutorial_active:
                    text "거스름돈: [change_money:,]원":
                        xpos 0
                        ypos 38
                        size 16
                        color "#286347"
            text (register_input or "0"):
                xalign 1.0
                ypos 54
                size 22
                color "#263F32"
        # 숫자 버튼 좌표
        $ keys = [
            ("7", 123, 152),
            ("8", 223, 152),
            ("9", 325, 152),

            ("4", 123, 190),
            ("5", 223, 190),
            ("6", 325, 190),

            ("1", 121, 228),
            ("2", 223, 228),
            ("3", 325, 228),

            ("C", 117, 266),
            ("0", 223, 266),
            ("←", 325, 266)
        ]
        for number, bx, by in keys:
            button:
                xpos bx
                ypos by
                xysize (82, 32)
                background None
                hover_background Solid("#FFFFFF35")
                insensitive_background None
                sensitive (
                    work_phase == "cash" and (
                        number in ("C", "←")
                        or len(register_input) < register_max_length
                    )
                )
                action Function(register_key, number)

        # 확인 버튼
        button:
            xpos 112
            ypos 310
            xysize (305, 42)
            background None
            hover_background Solid("#FFFFFF35")
            insensitive_background None

            sensitive work_phase == "cash"
            action Function(confirm_register)

# ======================================================================================================================================================
# ======================================================================================================================================================
# 8. 카드기 UI
# ======================================================================================================================================================
# ======================================================================================================================================================

screen card_terminal():

    fixed:
        xpos 1400
        ypos 690
        xysize (240, 340)
        # 카드리더기 이미지
        add "images/work/card_reader.png":
            xysize (240, 340)
        # LCD 화면
        text terminal_message:
            xpos 120
            ypos 93
            xanchor 0.5
            yanchor 0.5
            size 17
            color "#EAF5FF"
            textalign 0.5
        # 초록색 결제 승인 버튼
        button:
            xpos 143
            ypos 255
            xysize (37, 32)
            background Solid("#FFFFFF00")
            hover_background Solid("#FFFFFF35")
            insensitive_background Solid("#00000000")
            
            sensitive work_phase == "card"
            action Function(process_card)
        # 빨간색 취소 버튼
        button:
            xpos 63
            ypos 255
            xysize (37, 32)
            background Solid("#FFFFFF00")
            hover_background Solid("#FFFFFF35")
            insensitive_background Solid("#00000000")
            sensitive work_phase == "card"
            action Function(cancel_card)

# ======================================================================================================================================================
# ======================================================================================================================================================
# 9. 손님 UI
# ======================================================================================================================================================
# ======================================================================================================================================================

screen work_customer():

    if customer_visible and current_customer is not None:
        $ sprite_size = customer_sizes[current_customer]
        if work_phase == "leaving":
            add current_customer at customer_fade_out:
                xalign 0.5
                ypos 628
                yanchor 1.0
                fit "contain"
                xysize sprite_size

        else:
            add current_customer at customer_fade_in:
                xalign 0.5
                ypos 628
                yanchor 1.0
                fit "contain"
                xysize sprite_size

# ======================================================================================================================================================
# ======================================================================================================================================================
# 10. 상품 UI
# ======================================================================================================================================================
# ======================================================================================================================================================

screen work_items():
    draggroup:
        # 비닐봉투
        drag:
            drag_name "bag"
            draggable False
            droppable work_phase == "packing"
            xpos 1654
            ypos 778
            fixed:
                xysize (230, 266)
                # 포장 완료 상태
                if work_phase == "bag_return":
                    button:
                        xysize (230, 266)
                        background None
                        hover_background Solid("#FFFFFF25")
                        action Function(give_bag)
                        add "images/work/plastic_bag.png":
                            xysize (230, 266)
                            fit "contain"
                # 포장 전 및 포장 진행 중
                else:
                    add "images/work/plastic_bag_empty.png":
                        xysize (230, 266)
                        fit "contain"
                    text "[len(packed_products)] / [len(work_products)]개":
                        xalign 0.5
                        yalign 0.95
                        size 24
                        color "#35415D"
                        outlines [(2, "#FFFFFF", 0, 0)]
        # 상품 생성
        for i in range(product_count):
            if (
                (work_phase in ("placing", "scan")
                and i not in scanned_products)
                or
                (work_phase == "packing"
                and i not in packed_products)
            ):
                drag:
                    drag_name "{}_{}_{}_{}".format(work_session_id, served_customers, "pack" if work_phase == "packing" else "scan", i)
                    draggable True
                    droppable False
                    drag_raise True
                    mouse_drop True
                    xpos product_position(i)[0]
                    ypos product_position(i)[1]
                    clicked product_clicked
                    dragged product_dragged
                    hovered SetVariable("hovered_product", i)
                    unhovered SetVariable("hovered_product", None)
                    fixed:
                        xysize (240, 160)

                        add product_images[work_products[i][0]]:
                            xysize (220, 150)
                            fit "contain"
                            align (0.5, 0.5)

# ======================================================================================================================================================
# ======================================================================================================================================================
# 11. 결제 UI
# ======================================================================================================================================================
# ======================================================================================================================================================

screen work_payment():

    # 손님 대사
    if payment_message:
        frame:
            xpos 650
            ypos 40
            xysize (620, 80)
            background Solid("#35415DDD")

            text payment_message:
                size 28
                align (0.5, 0.5)

    # 손님이 결제 수단을 제시
    if work_phase == "payment":
        if payment_method == "cash":
            button:
                xpos 850
                ypos 500
                xysize (220, 110)
                background None
                hover_background Solid("#FFFFFF25")
                action Function(receive_payment)
                fixed:
                    add "images/work/cash.png":
                        xysize (220, 110)
                        fit "contain"
                    text "[received_cash]원":
                        size 26
                        color "#FFFFFF"
                        outlines [(2, "#354D40", 0, 0)]
                        align (0.5, 0.5)
        else:
            button:
                xpos 850
                ypos 500
                xysize (220, 110)
                background None
                hover_background Solid("#FFFFFF25")
                action Function(receive_payment)
                add "images/work/card.png":
                    xysize (220, 110)
                    fit "contain"
    # 거스름돈 반환
    elif work_phase == "cash_return":
        button:
            xpos 850
            ypos 800
            xysize (220, 110)
            background None
            hover_background Solid("#FFFFFF25")
            action Function(finish_payment)
            fixed:
                add "images/work/cash.png":
                    xysize (220, 110)
                    fit "contain"
                text "[change_money]원 반환":
                    size 24
                    color "#FFFFFF"
                    outlines [(2, "#354D40", 0, 0)]
                    align (0.5, 0.5)
    # 카드 반환
    elif work_phase == "card_return":
        button:
            xpos 850
            ypos 800
            xysize (220, 110)
            background None
            hover_background Solid("#FFFFFF25")
            action Function(finish_payment)
            add "images/work/card.png":
                xysize (220, 110)
                fit "contain"

# ======================================================================================================================================================
# ======================================================================================================================================================
# 12. 결과 UI
# ======================================================================================================================================================
# ======================================================================================================================================================

screen work_result():
    if work_phase == "work_finished":
        $ gross = served_customers * work_pay_per_customer
        $ deduction = min(gross, payment_errors * work_error_penalty)
        $ final_salary = calculate_work_salary()

        frame:
            align (0.5, 0.5)
            xysize (680, 520)
            background Solid("#35415DEE")
            padding (30, 25)
            vbox:
                align (0.5, 0.5)
                spacing 15
                text "아르바이트 완료!":
                    size 42
                    xalign 0.5
                text "응대 인원: [served_customers]명":
                    size 28
                    xalign 0.5
                text "계산 실수: [payment_errors]회":
                    size 28
                    xalign 0.5
                text "기본 급여: [gross:,]원":
                    size 28
                    xalign 0.5
                text "차감 금액: -[deduction:,]원":
                    size 28
                    color "#F0B5CF"
                    xalign 0.5
                text "최종 급여: [final_salary:,]원":
                    size 36
                    color "#B4D8C5"
                    xalign 0.5

                textbutton "집으로 돌아가기":
                    xalign 0.5
                    xysize (360, 65)
                    style "tutorial_button"
                    text_style "tutorial_button_text"
                    action Function(finish_work)
