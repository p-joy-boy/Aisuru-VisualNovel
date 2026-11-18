label scene_3:
    
    scene bg go_to_school
    with dissolve
    pause 1.0
    show A_smiling:
        zoom 0.5
    with Dissolve(1.5)
        
        

    A "{cps=24}마세 상?{w=0.3} 좋은 아침이네요{/cps}"

    "{cps=21}우리 학교의 가희(佳姬), 마시로 코코네상이다.{/cps}"
    "{cps=21}만인에게 인정받는 모범의 표본이다.{/cps}"
    "{cps=21}그리고…{/cps}"
    "{cps=21}어느새 내 마음 한 켠을 차지해 버린 사람.{/cps}"
    "{cps=5}...{/cps}{w=0.3}{cps=21}곤란하게도 그 사실을 아는 사람은 나뿐이다.{/cps}"

    M "{cps=27.5}좋은 아침. 마시로 상은 일찍 등교하네{/cps}"

    A "{cps=24}맑은 아침 공기를 마시는게 좋아요. 선선한 바람이 반갑기도 하고요{/cps}"
    A "{cps=24}그런데 어디 아프신가요?{w=0.3} 땀을 좀 흘리시네요{/cps}"

    M "{cps=3}ㄸ..{/cps}{w=0.3}{cps=27.5} 땀..?{/cps}"
    M "{cps=27.5}아하하하 날이 좀 덥나 보네{/cps}"

    A "{cps=24}잠시 기다려봐요. 어디 손수건이…{/cps}"


    show B_normal:
        xalign 1.0
        yalign -1.5
        zoom 0.5
    with Dissolve(0.8)
        

    B "{cps=30}어이~ 센토~~{/cps}"

    M "{cps=10}아…{/cps}{w=0.3}{cps=27.5} 하필 지금..{/cps}"

    "{cps=21}말괄량이처럼 다가오는 저 여자아이는 츠키시로 노조미.{/cps}"
    "{cps=21}어릴 때부터 알고 지낸 소꿉친구다.{/cps}"
    "{cps=21}가끔씩 등굣길에 마주치기도 하는데, {w=0.3}오늘은 왠지 운이 없군…{/cps}"
    "{cps=21}아니, 마시로 상이 다가와 같이 말하며 걷는 날이야말로 운 좋은 기회인 건가{/cps}"

    B "{cps=30}어라?{w=0.3} 마시로 상?{w=0.3} 안녕..{w=0.3} 왠일로 센토랑 같이 있대?{/cps}"

    A "{cps=24}츠키시로 상?{w=0.3} 안녕하세요~{/cps}"
    A "{cps=24}우연히 마주쳐서 같이 등교하는 중이에요.{/cps}"
    B "{cps=30}에엣. 코코네상. 미안하지만 센토는 내가 데려가야겠어!{w=0.3} 할 말이 있거든!{/cps}"
    A "{cps=24}오~ 그러시군요.{/cps}"
    
    menu:
        "1.노조미를 따라간다.":
            $ route = "nozomi"
            $nozomi_point += 1
            jump scene_3_1

        "2.코코네와 함께 등교한다.":
            $ route = "kokone"
            $kokone_point += 1
            jump scene_3_2


label scene_3_1:
    
    scene bg go_to_school_2

    with dissolve

    show B_smiling:
        zoom 0.6
        yalign -0.7
    
    show A_upset:
        zoom 0.6
        xalign 0.9
        

    M "{cps=27.5}알았어 알았어. 츠키시로 상, 이만 가보도록 할게.{/cps}"

    A "{cps=5}..{/cps}{w=0.3}{cps=24} 네. 나중에 학교에서 봬요~{/cps}"


    show A_upset:
        zoom 0.6
        xalign 0.9
        linear 2.0 xalign 2.0
    
    pause 0.7
    hide A_upset

    
    B "{cps=30}아싸!{/cps}"

    M "{cps=27.5}그래서 왜. 왜 부른거야{/cps}"

    B "{cps=3}ㅇ..{/cps}{w=0.3}{cps=30} 응?{w=0.3} 딱히 할 말 없거든?{w=0.3} 그냥 오랜만에 같이 가보자 쫌!{/cps}"

    M "{cps=27.5}허…{w=0.3} 이때까지 한번도 같이 안 가다가 지금?{w=0.3} 하필 지금?{/cps}"

    B "{cps=30}조용히 하고 그냥 가!{/cps}"

    M "{cps=27.5}에휴.{/cps}"

    "{cps=10}뭐…{/cps}{w=0.3}{cps=21} 기회를 놓쳤지만. 학교 가서 만나면 되지.{/cps}"
    "{cps=21}이 녀석..{w=0.3} 못 말린다니깐 진짜{/cps}"

    B "{cps=30}!!!{/cps}"
    B "{cps=30}머리 쓰다듬지마!{w=0.3} 오늘 머리 잘됐는데~!{/cps}"
    B "{cps=30}깜짝아…{/cps}"

    "{cps=21}수줍어하며 노조미의 얼굴이 빨개진다.{/cps}"
    call screen house


label scene_3_2:
    
    scene bg go_to_school_2
    with dissolve

    show B_upset:
        zoom 0.7
        xalign 1.0   

    show A_shy:
        zoom 0.6
        yalign -0.5

    with Dissolve(0.6)


    A "{cps=24}마세상?{w=0.3} 안 따라가세요?{/cps}"

    M "{cps=27.5}노조미 미안. 학교 가서 얘기하자.{/cps}"

    B "{cps=30}뭐어어~?{w=0.3} 그렇게 나오시겠다 이거지??{/cps}"
    B "{cps=30}학교에서 두고봐!{/cps}"


    show B_upset:
        linear 0.7 xalign 1.3

    pause 0.7
    hide B_upset

    A "{cps=24}츠키시로 상은…{w=0.3} 정말 활기차네요{/cps}"

    M "{cps=27.5}그러게 말이야. 어릴 때부터 그랬으니까 뭐{/cps}"
    M "{cps=27.5}이렇게 나지막하게 걷는게 얼마나 큰 행복인지{/cps}"
    M "{cps=27.5}마시로 상이랑 등교하니깐 마음이 편한해져.{/cps}"

    A "{cps=24}!!!{/cps}"

    "{cps=21}수줍어하며 코코네의 볼이 약간 빨개진다.{/cps}"

    A "{cps=24}저는 츠키시로 상보단 비교적 조용한 편이니 그럴수도 있겠네요{/cps}"

    A "{cps=24}흐음~{/cps}"
    call screen house
