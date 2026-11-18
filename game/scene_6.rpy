label scene_6:

    scene bg bright_classroom
    with dissolve

    A "{cps=24}치토세. 우리 내일 영화 보러 갈래?{/cps}"

    A "{cps=24}공포 영화를 예약했는데 혼자 보기엔 너무 무서워보여서..{/cps}"

    "치토세" "{cps=25}코코네짱은 정말 겁쟁이라니깐~{/cps}"

    "치토세" "{cps=25}같이 가쟈~{/cps}"

    show A_suprised:
        zoom 0.65

    A "{cps=24}엇. 마세 상?{/cps}"

    M "{cps=27.5}응 마시로 상. 왜그래?{/cps}"

    hide A_suprised
    show A_shy:
        zoom 0.65

    A "{cps=24}혹시 점심 약속 있으신가요...?{/cps}"

    M "{cps=27.5}아니 딱히. (!!!{w=0.3} 혹시?!){/cps}"

    A "{cps=24}마세 상이 괜찮으시다면…{w=0.3} 도시락 같이 먹을래요?{/cps}"

    A "{cps=24}혼자 먹는 것보단..{w=0.3} 같이 먹는게 더욱 즐겁잖아요?{/cps}"

    "{cps=21}이런 기회가 다 있다니…{/cps}"

    if route == "kokone":
        "{cps=21}오늘 같이 등교해서 그런가. 같이 밥을 먹을 정도는 됐나 보다…{w=0.3} 굿...{w=0.3} 찬스!{/cps}"

    elif route == "nozomi":
        "{cps=21}분명 아침에 홀로 등교하게 해버렸는데, {w=0.3}그 영향 때문일까?{/cps}"

    show B_normal:
        zoom 0.5
        xalign 1.05
        yalign -0.3

    B "{cps=30}잠깐!!{w=0.3} 마시로 상?{w=0.3} 센토는 나랑 새로 나온 빵을 먹으러 가야 된다굿!{/cps}"

    B "{cps=30}어때 센토. 빵 먹어야겠지??{/cps}"

    M "{cps=27.5}어랏..!{w=0.3} 음…{/cps}"

    A "{cps=24}저는 괜찮으니 마세 상 하고 싶은 대로…{/cps}"
    
    menu:
        "1.코코네와 함께 점심을 먹는다.":
            $kokone_point += 2
            jump scene_7_2
            
            
        "2.노조미와 함께 점심을 먹는다.":
            $nozomi_point += 2
            jump scene_7_1
            
