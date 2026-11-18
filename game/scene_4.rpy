label scene_4_1:
    $nozomi_point += 1

    scene bg bright_classroom
    with dissolve

    "선생님" "{cps=25}니네 AI 다 쓰지?{w=0.3} 그것처럼 이제 AI 없이 살아가는 건 불가해{/cps}"
    "선생님" "{cps=25}이거 AI 코드니깐!{w=0.3} 잘 받아 적도록!{/cps}"

    M "{cps=27.5}하아암…{/cps}"

    M "{cps=27.5}낙서 걸리겠다. 지워야지..{/cps}"

    M "{cps=27.5}앗!{/cps}"

    "{cps=21}데굴데굴 굴러가는 네모난 고무{/cps}"

    "{cps=21}센토의 뺨을 후려치듯 저 멀리로 가버린다.{/cps}"

    "{cps=21}하…{w=0.3} 쌤한테 걸리면 제대로 죽는데!!{/cps}"

    "{cps=21}빨리 주워야…{/cps}"

    show B_normal:
        zoom 0.5
        xalign 0.5
        yalign -0.2

    B "{cps=30}어레?{/cps}"

    B "{cps=30}이거 센토의 지우개네?{/cps}"

    M "{cps=10}으…{/cps}{w=0.3}{cps=27.5} 큰일이네..{/cps}"

    B "{cps=30}야!{w=0.3} 센토!{/cps}"

    B "{cps=30}여기 너 지우개!{/cps}"

    M "{cps=27.5}어?{w=0.3} 노조미!{/cps}"

    B "{cps=30}빨리 받아!{w=0.3} 저 쌤한테 걸리면 너 끝장인거 몰라?{/cps}"

    M "{cps=27.5}응 알았어{/cps}"

    scene bg hallway
    with dissolve

    show B_normal:
        zoom 0.5
        xalign 0.5
        yalign-0.2

    M "{cps=27.5}노조미. 방금은 고마웠어.{/cps}"

    M "{cps=27.5}근데…{w=0.3} 그게 내 지우개인건 어떻게 알았대?{/cps}"

    B "{cps=30}우리 이래봬도 16년 친구거든?{/cps}"

    B "{cps=30}내가 너 학용품정도는 다 알고 있다구?{/cps}"

    B "{cps=30}학용품 뿐만 아니지!{/cps}"

    M "{cps=27.5}난 학용품까지는 모르는데…{w=0.3} 대단한데 노조미?{/cps}"

    hide B_normal
    show B_smiling:
        zoom 0.6
        xalign 0.5
        yalign -0.2

    B "{cps=30}쫌 내 것도 알아놔줘!{/cps}"

    B "{cps=30}('된다면…{w=0.3} 내 마음도 알아줘…'){/cps}"

    M "{cps=27.5}완전 내 마누라인데?{/cps}"
    hide B_smiling
    show B_super_shy:
        zoom 0.7
        xalign 0.5
        yalign -0.2

    B "{cps=30}!!!!{/cps}"

    B "{cps=30}뭐라는거야!{w=0.3} 이 바보..!{/cps}"

    "{cps=21}도망간다…{w=0.3} 그것도 저 멀리…{/cps}"

    M "{cps=27.5}그렇게나 싫었나..{/cps}"

    jump scene_5


label scene_4_2:
    $kokone_point += 1

    scene bg bright_classroom
    with dissolve
    
    "선생님" "{cps=25}니네 AI 다 쓰지?{w=0.3} 그것처럼 이제 AI 없이 살아가는 건 불가해{/cps}"
    "선생님" "{cps=25}이거 AI 코드니깐!{w=0.3} 잘 받아 적도록!{/cps}"

    M "{cps=27.5}하아암…{/cps}"

    M "{cps=27.5}낙서 걸리겠다. 지워야지..{/cps}"

    M "{cps=27.5}앗!{/cps}"

    "{cps=21}데굴데굴 굴러가는 네모난 고무{/cps}"

    "{cps=21}센토의 뺨을 후려치듯 저 멀리로 가버린다.{/cps}"

    "{cps=21}하…{w=0.3} 쌤한테 걸리면 제대로 죽는데!!{/cps}"

    "{cps=21}빨리 주워야…{/cps}"
    show A_normal:
        zoom 0.7
        xalign 0.5
        

    A "{cps=24}웬 지우개…?{/cps}"

    A "{cps=24}아!{/cps}"

    M "{cps=10}으…{/cps}{w=0.3}{cps=27.5} 큰일이네..{/cps}"

    A "{cps=24}마세 상!{w=0.3} 여기…{/cps}"

    M "{cps=27.5}이거 내 지우개가 아닌데..?{/cps}"

    A "{cps=24}알아요!{w=0.3} 제 지우개에요!{/cps}"

    A "{cps=24}빨리 지워요!{w=0.3} 선생님 온다{/cps}"

    M "{cps=10}어….{/cps}{w=0.3}{cps=27.5}응.{/cps}"

    scene bg hallway
    with fade

    M "{cps=27.5}덕분에 살았어. 마시로 상 고마워!{/cps}"

    A "{cps=24}후훗~ 뭘요~{/cps}"

    A "{cps=24}오늘 아침에 같이 걸어 준 보상이랄까요?{/cps}"

    M "{cps=27.5}정말 고마워. 낙서를 들켰으면…{w=0.3} 생각만 해도 아찔해{/cps}"
    
    hide A_normal
    show A_smiling:
        zoom 0.65
        xalign 0.55

    A "{cps=24}이히히ㅎㅎ{/cps}"

    M "{cps=27.5}!!!{/cps}"

    M "{cps=10}아…{/cps}{w=0.3}{cps=27.5} 아니야!{/cps}"

    "{cps=21}상당히 위험한 웃음소리야…{/cps}"

    jump scene_5