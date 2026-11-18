label scene_10:

    scene bg bright_classroom
    with dissolve

    pause 1.0
    with vpunch
    "선생님" "{cps=25}너 이리 나와!{/cps}"
    "선생님" "{cps=25}지금 선생님이 수업하는데 어디서 휴대폰을 하고있어!!{/cps}"

    show A_shy:
        zoom 0.6
        xalign 0.5
        yalign -0.5
    
    A "{cps=24}저기…{w=0.3} 마세 상.?{/cps}"
    
    M "{cps=27.5}응?{w=0.3} 마시로 상.{/cps}"
    
    A "{cps=24}혹시…{w=0.3} 내일 시간 있을까요..?{/cps}"
    A "{cps=24}시간 되신다면…{w=0.3} 저랑 같이…{/cps}"
    
    "선생님" "{cps=25}누구야{/cps}"
    hide A_shy
    show A_suprised:
        zoom 0.7
        xalign 0.5
    
    A "{cps=24}힉!{/cps}"
    
    "{cps=21}황급히 고개를 돌리는 마시로 상.{/cps}"
    
    "{cps=21}방금 무슨 말을 하려던 걸까?{/cps}"
    
    scene bg hallway
    with dissolve
    
    M "{cps=27.5}마시로 상. 방금 수업 시간에 무슨 말을 하려던 거야?{/cps}"

    show A_shy:
        zoom 0.6
        xalign 0.5
        yalign -0.5
    
    A "{cps=24}아 그…{w=0.3} 저기…{/cps}"
    A "{cps=24}우리 계단 밑으로 갈까요?{/cps}"
    
    M "ㅇ… 응.."
    hide A_shy

    scene bg stair
    with dissolve
    
    show A_shy:
        zoom 0.6
        xalign 0.5
        yalign -0.5
    

    A "{cps=24}휴~ 이제 말할게요{/cps}"
    A "{cps=24}내일 시간 되신다면..{w=0.3} 저랑 영화보러 가실래요…?{/cps}"
    
    M "{cps=10}여…{/cps}{w=0.3}{cps=27.5} 영화…{w=0.3} 영화?!{/cps}"
    M "{cps=27.5}정말로?!{/cps}"
    
    A "{cps=24}네…{w=0.3} ㅎㅎ 친구랑 공포영화를 보려했는데 친구가 다른 일이 생겨버려서…{/cps}"
    
    M "{cps=27.5}그렇구나. 나도 취소될 수 있으니 집 가서 연락해줄게.{/cps}"
    
    A "{cps=24}네!{w=0.3} ㅎㅎ{/cps}"

    hide A_shy

    ## 등교길 에서만 코코네를 선택하고 나머지는 전부 노조미를 선택했을 경우 or not
    
    if kokone_point < nozomi_point:
        "{cps=21}마시로 상에게 선 데이트 제안을 받다니…{w=0.3} 별로 대화도 많이 못했는데…{w=0.3} 혹시 마시로 상도 나를 몰래..??{/cps}"
    else:
        "{cps=21}마시로 상에게 선 데이트 제안을 받다니…{w=0.3} 이게 노력의 성과인건가…??{/cps}"
    
    scene bg go_home
    with dissolve

    show B_smiling:
        zoom 0.6
        yalign -0.7

    
    B "{cps=30}어이~~ 센토~{/cps}"
    
    M "{cps=27.5}노조미 안녕. 집에 가는거야?{/cps}"
    
    B "{cps=30}웅!{w=0.3} 집 가서 공부하려고!{/cps}"
    
    M "{cps=27.5}너가 공부를 한다고..?{/cps}"
    
    B "{cps=30}흐음~?{w=0.3} 되게 공부 안하는 것 같다고 생각하네?{/cps}"
    B "{cps=30}이래 봬도 나 중간고사에서 15등했어!!{/cps}"
    
    M "{cps=27.5}뒤에서 15등이잖아..{/cps}"
    
    hide B_smiling
    show B_shy:
        zoom 0.7
        yalign -0.15

    B "{cps=30}히힛 들켰나??{/cps}"
    B "{cps=30}아무튼!!{w=0.3} 그게 중요한게 아니야!{/cps}"
    B "{cps=30}내가 엄청난 걸 가져왔어!!{/cps}"
    
    M "{cps=10}음…{/cps}{w=0.3}{cps=27.5} 뭘까나~?{/cps}"

    hide B_shy
    show B_smiling:
        zoom 0.6
        yalign -0.7


    B "{cps=30}두구두구두구~~{/cps}"
    B "{cps=30}짜짠~!{/cps}"
    
    M "{cps=27.5}이게…{w=0.3} 뭐야?{/cps}"
    
    B "{cps=30}워터파크 티켓!!{w=0.3} 그것도 두개!{/cps}"
    B "{cps=30}형이 길 가면서 주워왔다!{/cps}"
    
    "{cps=21}중간고사가 끝났기도 하고, {w=0.3}더위가 기승을 부리던 날씨에 워터파크는 최고이기도 하니…{/cps}"
    
    M "{cps=27.5}워터파크 좋지. 그래서 누구랑 가려고?{/cps}"

    hide B_smiling
    show B_shy:
        zoom 0.7
        yalign -0.15

    
    B "{cps=30}앗!{w=0.3} 그건…{/cps}"
    B "{cps=30}혹시 같이 갈래..?{/cps}"
    
    M "{cps=27.5}잠깐잠깐..{w=0.3} 나랑?{/cps}"
    
    B "{cps=30}응…{w=0.3} 아!!{w=0.3} 빨리 대답해줘!{/cps}"
    
    M "{cps=27.5}너무 빨라!{w=0.3} 집가서 고민좀 해볼게..{/cps}"

    jump scene_11