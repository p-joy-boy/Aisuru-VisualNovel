

label scene_2:

    "{cps=21}삐리리리리릭!{/cps}"
    scene bg M_house_room
    with hpunch

    M "{cps=27.5}아이씨!{/cps}"
    "{cps=21}툭{/cps}"
    M "{cps=27.5}잘 되고 있었는데…{w=0.3} 게이씨{/cps}"
    M "{cps=27.5}근데 마지막에 그건 뭐였더라…{/cps}"

    show AI_normal:
        zoom 0.5
    with Dissolve(0.7)
    
        
    AI "{cps=33.5}마세 센토님. {w=0.3}아침밥이 준비되었습니다.{/cps}"
    M "{cps=27.5}됐어. {w=0.3}식빵 하나면 충분해{/cps}"

    jump scene_3
