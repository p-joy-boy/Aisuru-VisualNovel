# ======================================================================================================================================================
# ======================================================================================================================================================
# 아이템 정의
# ======================================================================================================================================================
# ======================================================================================================================================================

default inventory_equipped = {"clothes": None, "wash": None, "work": None, "bed": None}
default inventory_protein_day = 0
default inventory_ion_day = 0

define inventory_slots = [("clothes", "의상"), ("wash", "세안용품"), ("work", "업무도구"), ("bed", "침구류")]
define inventory_item_slots = {
    "shoes": "clothes", "sportswear": "clothes", "swimsuit": "clothes", "formalwear": "clothes",
    "soap": "wash", "shampoo": "wash", "calculator": "work", "auto_pack": "work", "pillow": "bed"
}

# ======================================================================================================================================================
# ======================================================================================================================================================
# 인벤토리 로직
# ======================================================================================================================================================
# ======================================================================================================================================================

init python:
    def inventory_is_equipped(key):
        slot = inventory_item_slots.get(key)
        return slot is not None and inventory_equipped.get(slot) == key

    def inventory_equip(key):
        global inventory_equipped
        slot = inventory_item_slots.get(key)
        if slot is None or shop_owned(key) <= 0:
            return
        current_item = inventory_equipped.get(slot)
        # 이미 해당 슬롯에 장착된 장비가 있는 경우
        if current_item and current_item != key:
            name = shop_products[current_item][0]
            particle = "이" if (ord(name[-1]) - ord("가")) % 28 else "가" # ㄷㄷㄷㄷ
            error_notify(name + particle + " 이미 장착되어 있습니다. 먼저 해제해 주세요.", "shop & inventory")
            return
        # 장비 장착
        inventory_equipped[slot] = key
        play_shop_sound("equip")
        renpy.notify(shop_products[key][0] + " 장착 완료!")

    def inventory_unequip(slot):
        if slot in inventory_equipped:
            inventory_equipped[slot] = None
            play_shop_sound("equip")
            renpy.notify("장착 해제 완료!")

    def inventory_use(key):
        global condition, stress, inventory_protein_day, inventory_ion_day
        if shop_owned(key) <= 0 or shop_products[key][2] != "consumable":
            return
        if key == "protein" and inventory_protein_day == day:
            error_notify("이미 오늘의 근력 증가 효과가 적용되어 있습니다.", "shop & inventory")
            return
        if key == "energy":
            condition = min(100, condition + 30)
        elif key == "burger":
            condition = min(100, condition + 15)
            stress = max(0, stress - 15)
        elif key == "protein":
            inventory_protein_day = day
        elif key == "ion":
            stress = max(0, stress - 5)
            inventory_ion_day = day
        else:
            return
        shop_inventory[key] -= 1
        if shop_inventory[key] <= 0:
            del shop_inventory[key]
        play_shop_sound({"energy": "can_open", "protein": "drink", "ion": "drink", "burger": "eat"}[key])
        renpy.notify(shop_products[key][0] + " 사용 완료!")

# ======================================================================================================================================================
# ======================================================================================================================================================
# 인벤토리 아이템 UI
# ======================================================================================================================================================
# ======================================================================================================================================================

screen inventory_item(key):
    $ name, price, category, description = shop_products[key]
    frame:
        background Solid("#28344C")
        xsize 1050
        padding (18, 12)
        hbox:
            spacing 15
            use shop_art(key, 125, 110)
            vbox:
                xsize 645
                spacing 5
                text "[name] / [shop_owned(key)]개" size 28 color "#F1F5FF"
                text description size 22 color "#B9C8DF"
            if category == "consumable":
                textbutton "사용":
                    style "shop_button"
                    xysize (210, 65)
                    action Function(inventory_use, key)
            elif key in inventory_item_slots:
                textbutton ("해제" if inventory_is_equipped(key) else "장착"):
                    style "shop_button"
                    xysize (210, 65)
                    action If(inventory_is_equipped(key), Function(inventory_unequip, inventory_item_slots[key]), Function(inventory_equip, key))
            else:
                text "보유 중" size 24 color "#B4D8C5" yalign 0.5

# ======================================================================================================================================================
# ======================================================================================================================================================
# 인벤토리 UI
# ======================================================================================================================================================
# ======================================================================================================================================================

screen inventory():
    key "rollback" action NullAction()
    modal True
    zorder 50
    on "show" action Function(check_tutorial, "inventory")
    default inventory_category = "consumable"
    add Solid("#202A40")
    text "인벤토리 — DAY [day]" xpos 60 ypos 35 size 40 color "#F1F5FF"
    text "소지금: [money:,]원" xpos 900 ypos 45 size 30 color "#B4D8C5"
    textbutton "집으로 돌아가기":
        style "shop_button"
        xpos 1570
        ypos 30
        xysize (290, 65)
        action Hide("inventory")
    textbutton "?":
        style "shop_button"
        xpos 1480
        ypos 30
        xysize (70, 65)
        action Function(open_tutorial, "inventory")
    frame:
        xpos 60
        ypos 135
        xysize (600, 890)
        background Solid("#35415DDD")
        padding (25, 25)
        vbox:
            spacing 12
            text "장착 중인 장비" size 34 color "#F1F5FF"
            for slot, slot_name in inventory_slots:
                $ equipped_key = inventory_equipped.get(slot)
                frame:
                    background Solid("#28344C")
                    xfill True
                    padding (15, 12)
                    hbox:
                        spacing 12
                        if equipped_key:
                            use shop_art(equipped_key, 100, 100)
                        else:
                            null width 100 height 100
                        vbox:
                            spacing 4
                            text slot_name size 22 color "#B9C8DF"
                            text (shop_products[equipped_key][0] if equipped_key else "미장착") size 26 color "#F1F5FF"
                            if equipped_key:
                                textbutton "해제":
                                    style "shop_button"
                                    xysize (160, 42)
                                    text_size 20
                                    action Function(inventory_unequip, slot)
            text "오늘의 효과" size 28 color "#B5C9ED"
            text ("근력 보상 2배" if inventory_protein_day == day else "프로틴 효과 없음") size 23 color "#B4D8C5"
            text ("운동 컨디션 소모 -15" if inventory_ion_day == day else "이온음료 효과 없음") size 23 color "#B4D8C5"
    frame:
        xpos 690
        ypos 135
        xysize (1170, 890)
        background Solid("#35415DDD")
        padding (25, 25)
        vbox:
            spacing 20
            hbox:
                spacing 15
                for category, title in [("consumable", "소모품"), ("equipment", "영구 장비"), ("story", "스토리 아이템")]:
                    textbutton title:
                        style "shop_button"
                        xysize (350, 65)
                        sensitive inventory_category != category
                        action [Function(play_shop_sound, "click"), SetScreenVariable("inventory_category", category)]
            $ owned_keys = [key for key in shop_products if shop_products[key][2] == inventory_category and shop_owned(key) > 0]
            if not owned_keys:
                text "보유한 상품이 없습니다." size 28 color "#B9C8DF"
            else:
                viewport:
                    xysize (1120, 730)
                    mousewheel True
                    draggable True
                    scrollbars "vertical"
                    vbox:
                        spacing 12
                        for key in owned_keys:
                            use inventory_item(key)
