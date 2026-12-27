# ======================================================================================================================================================
# ======================================================================================================================================================
# 상품 데이터: 이름, 가격, 분류, 설명
# ======================================================================================================================================================
# ======================================================================================================================================================

# story 상품의 등장 조건과 실제 효과는 추후 연결.
define shop_products = {
    "energy": ("에너지 드링크", 1300, "consumable", "컨디션 +30"),
    "protein": ("프로틴 음료", 1300, "consumable", "당일 운동 근력 보상 2배"),
    "burger": ("햄버거", 2000, "consumable", "컨디션 +15, 스트레스 -15"),
    "ion": ("이온음료", 1000, "consumable", "스트레스 -5, 당일 운동 컨디션 소모 -15"),
    "shoes": ("운동화", 5000, "equipment", "스태미나 소모 25% 감소"),
    "sportswear": ("운동복", 6000, "equipment", "운동 후 청결 감소량 0.75배"),
    "soap": ("비누", 2000, "equipment", "세수 +10, 거울 +5"),
    "shampoo": ("샴푸", 3000, "equipment", "샤워 청결 +15"),
    "calculator": ("계산기", 5000, "equipment", "거스름돈 정답 표시"),
    "pillow": ("베개", 4000, "equipment", "수면 스트레스 추가 -3, 청결 감소량 2"),
    "auto_pack": ("자동 포장 도구", 5000, "equipment", "자동 포장 버튼 활성화"),
    "swimsuit": ("수영복", 8000, "story", "스토리 아이템"),
    "formalwear": ("잘 차려진 옷", 9000, "story", "스토리 아이템"),
    "bandage": ("밴드", 1000, "story", "스토리 아이템"),
    "necklace": ("목걸이", 5000, "story", "코코네 생일 선물"),
    "ring": ("반지", 5000, "story", "노조미 생일 선물")
}

# ======================================================================================================================================================
# ======================================================================================================================================================
# 저장 가능한 상태 변수
# ======================================================================================================================================================
# ======================================================================================================================================================

default shop_stock_day = 0
default shop_consumables = []
default shop_equipment = []
default shop_inventory = {"bandage": 1}

# ======================================================================================================================================================
# ======================================================================================================================================================
# 상품 갱신 및 구매
# ======================================================================================================================================================
# ======================================================================================================================================================

init python:
    def shop_pick(category, count, previous, minimum_new):
        pool = [key for key in shop_products if shop_products[key][2] == category]
        fresh = [key for key in pool if key not in previous]
        selected = renpy.random.sample(fresh, min(minimum_new, len(fresh), count))
        remaining = [key for key in pool if key not in selected]
        selected += renpy.random.sample(remaining, count - len(selected))
        renpy.random.shuffle(selected)
        return selected

    def shop_refresh():
        global shop_stock_day, shop_consumables, shop_equipment
        if shop_stock_day == day:
            return
        shop_consumables = shop_pick("consumable", 2, shop_consumables, 1)
        shop_equipment = shop_pick("equipment", 3, shop_equipment, 2)
        shop_stock_day = day

    def shop_story_stock():
        if v2_short:
            return {"movie": ["formalwear"], "birthday": ["necklace", "ring"], "pool": ["swimsuit"]}.get(v2_next()[2], []) if v2_next() else []
        return [key for key, start, end in (("formalwear",3,9), ("necklace",22,26), ("ring",22,26), ("swimsuit",26,28)) if last_story_day >= start and last_story_day < end]

    def shop_owned(key):
        return shop_inventory.get(key, 0)

    def shop_unique(key):
        return shop_products[key][2] != "consumable"

    def shop_buy(key):
        global money, shop_inventory

        if key not in shop_consumables + shop_equipment + shop_story_stock():
            error_notify("오늘 진열된 상품이 아닙니다.", "shop & inventory")
            return

        name, price, category, description = shop_products[key]

        if shop_unique(key) and shop_owned(key):
            error_notify("이미 보유 중인 상품입니다.", "shop & inventory")
            return

        if money < price:
            error_notify("소지금이 부족합니다!", "shop & inventory")
            return

        money -= price
        shop_inventory[key] = shop_owned(key) + 1

        play_shop_sound("purchase")
        renpy.hide_screen("shop_confirm")
        renpy.notify(name + " 구매 완료!")

    def start_shop():
        shop_refresh()
        renpy.show_screen("shop")

# ======================================================================================================================================================
# ======================================================================================================================================================
# 그래픽 UI
# 파일명은 실제 프로젝트 폴더 기준. PNG/WebP/JPG 자동 탐색.
# ======================================================================================================================================================
# ======================================================================================================================================================

define shop_image_names = {"energy":"energy_drink", 
                        "protein":"protin", 
                        "burger":"hamburger", 
                        "ion":"ion_drink", 
                        "shoes":"sport_shose", 
                        "sportswear":"sport_suit", 
                        "soap":"soap", "shampoo":"shampoo", 
                        "calculator":"calculator", 
                        "pillow":"pillow", 
                        "auto_pack":"auto_machine", 
                        "swimsuit":"swimsuit", 
                        "formalwear":"formalwear", 
                        "bandage":"bandage", "necklace":"necklace", "ring":"ring"}

init python:
    def shop_image_path(stem):
        for ext in ("png", "webp", "jpg", "jpeg", "PNG", "WEBP", "JPG"):
            path = "images/shop/" + stem + "." + ext
            if renpy.loadable(path):
                return path
        return None

style shop_button is button:
    background Solid("#5360A0")
    hover_background Solid("#7885D0")
    insensitive_background Solid("#30394F")
    padding (15, 10)

style shop_button_text is button_text:
    size 26
    color "#F1F5FF"
    insensitive_color "#8791A8"
    xalign 0.5
    yalign 0.5

# ======================================================================================================================================================
# ======================================================================================================================================================
# 편의점 아이템 UI
# ======================================================================================================================================================
# ======================================================================================================================================================

screen shop_art(key, w, h):
    $ path = shop_image_path(shop_image_names[key])
    fixed:
        xysize (w, h)
        if path:
            add Transform(path, xysize=(w, h), fit="contain") align (0.5, 0.5)
        else:
            text shop_products[key][0] size 23 color "#F1F5FF" align (0.5, 0.5) text_align 0.5

screen shop_shelf_item(key, x, y, w, selected):
    $ name, price, category, description = shop_products[key]
    $ path = shop_image_path(shop_image_names[key])
    button:
        xpos x
        ypos y
        xysize (w, 174)
        padding (0, 0)
        background (Solid("#FFFFFF18") if selected == key else None)
        hover_background Solid("#FFFFFF25")
        action [Function(play_shop_sound, "click"), SetScreenVariable("selected", key)]
        fixed:
            xysize (w, 174)
            if path:
                add Transform(path, xysize=(w - 156, 170), fit="contain") xpos 0 ypos 2
            else:
                text "?" size 48 color "#D5E0F5" xpos 55 yalign 0.5
            fixed:
                xpos w - 138
                ypos 55
                xysize (120, 64)
                add Solid("#18243DF2")
                text name:
                    xalign 0.5
                    ypos 6
                    size 18
                    bold True
                    color "#FFFFFF"
                text ("보유 중" if shop_unique(key) and shop_owned(key) else "{:,}원".format(price)):
                    xalign 0.5
                    ypos 34
                    size 18
                    color "#B4D8C5"

# ======================================================================================================================================================
# ======================================================================================================================================================
# 편의점 UI
# ======================================================================================================================================================
# ======================================================================================================================================================

screen shop():
    key "rollback" action NullAction()
    modal True
    zorder 50
    on "show" action [Function(start_shop_bgm), Function(check_tutorial, "shop")]
    on "hide" action Function(stop_shop_bgm)
    default selected = None
    $ bg = shop_image_path("shop")
    add Solid("#202A40")
    if bg:
        add Transform(bg, xysize=(1920, 1080))
    frame:
        xpos 25 ypos 25 xysize (430, 120)
        background Solid("#202A40EE")
        vbox:
            text "편의점 — DAY [day]" size 36 color "#F1F5FF"
            text "소지금: [money:,]원" size 29 color "#B4D8C5"
    textbutton "집으로 돌아가기":
        style "shop_button"
        xpos 1570 ypos 30 xysize (320, 65)
        action Hide("shop")
    textbutton "?":
        style "shop_button"
        xpos 1810 ypos 110 xysize (70, 55)
        action Function(open_tutorial, "shop")
    for i, key in enumerate(shop_consumables):
        use shop_shelf_item(key, 650 + i * 400, 288, 370, selected)
    for i, key in enumerate(shop_equipment):
        use shop_shelf_item(key, 530 + i * 340, 558, 326, selected)
    for i, key in enumerate(shop_story_stock()):
        use shop_shelf_item(key, 530 + i * 340, 823, 326, selected)
    for title, y in [("소모품", 228), ("영구 장비", 495), ("스토리 아이템", 762)]:
        fixed:
            xpos 520 ypos y xysize (980, 38)
            text title:
                align (0.5, 0.5)
                size 28
                bold True
                color "#FFFFFF"
                outlines [(2, "#202A40", 0, 0)]
    frame:
        xpos 25 ypos 205 xysize (390, 730)
        padding (20, 20)
        background Solid("#202A40EE")
        vbox:
            spacing 18
            text "상품 정보" size 32 color "#F1F5FF"
            if selected is None:
                text "진열대의 상품을 선택하세요." size 25 color "#B9C8DF"
            else:
                $ name, price, category, description = shop_products[selected]
                use shop_art(selected, 350, 245)
                text name size 30 color "#F1F5FF"
                text description size 24 color "#B9C8DF"
                text "가격: [price:,]원" size 27 color "#B4D8C5"
                text "보유: [shop_owned(selected)]개" size 24 color "#F1F5FF"
                $ already_owned = shop_unique(selected) and shop_owned(selected) > 0
                textbutton ("보유 중" if already_owned else "구매하기"):
                    style "shop_button"
                    xysize (350, 65)
                    sensitive not already_owned and money >= price
                    action Show("shop_confirm", key=selected)
                if not already_owned and money < price:
                    text "소지금이 부족합니다." size 23 color "#F0B5CF"

# ======================================================================================================================================================
# ======================================================================================================================================================
# 편의점 창 UI
# ======================================================================================================================================================
# ======================================================================================================================================================

screen shop_confirm(key):
    modal True
    zorder 70
    $ name, price, category, description = shop_products[key]
    add Solid("#00000099")
    frame:
        align (0.5, 0.5)
        xsize 700
        background Solid("#35415D")
        padding (35, 30)
        vbox:
            xfill True
            spacing 22
            text "구매하시겠습니까?" size 38 xalign 0.5
            text "[name] — [price:,]원" size 30 xalign 0.5
            text "소지금: [money:,]원" size 26 xalign 0.5
            if money < price:
                text "소지금이 부족합니다." color "#F0B5CF" size 25 xalign 0.5
            hbox:
                xalign 0.5
                spacing 25
                textbutton "구매":
                    style "shop_button"
                    xysize (250, 65)
                    sensitive money >= price and not (shop_unique(key) and shop_owned(key))
                    action Function(shop_buy, key)
                textbutton "취소":
                    style "shop_button"
                    xysize (250, 65)
                    action Hide("shop_confirm")
