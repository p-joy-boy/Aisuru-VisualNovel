label scene_8_1:
    $kokone_point += 3

    scene bg playground
    with dissolve

    "선생님" "{cps=25}이번 수행평가는 계주인거 알지?{/cps}"
    "선생님" "{cps=25}각자 개인 연습을 철저히 해 높은 점수를 받도록!{/cps}"

    "{cps=21}이 땡볕에 계주 연습이라니…{w=0.3} 선생님이 더위를 먹은 게 틀림없다.{/cps}"

    M "{cps=27.5}헉…{w=0.3} 헉…{/cps}"

    show A_suprised:
        zoom 0.7
        xalign 0.5

    A "{cps=24}흐…{w=0.3} ㅇ..{w=0.3} 어…{w=0.3} 안돼..!!{/cps}"
    with hpunch

    M "{cps=27.5}마시로 상!!{/cps}"
    hide A_suprised

    show A_sick:
        zoom 0.7
        xalign 0.5

    M "{cps=27.5}마시로 상!!{/cps}"

    A "{cps=24}아야야…{w=0.3} 아파!{/cps}"

    M "{cps=27.5}마시로 상!{w=0.3} 괜찮아?{/cps}"

    A "{cps=10}으…{/cps}{w=0.3}{cps=24} 괜찮아요..{w=0.3} 그냥 발을 헛디뎠을 뿐이에요{/cps}"

    "{cps=21}코코네의 무릎에선 피가 나고 있었고 운동화의 앞부분은 검붉은 얼룩이 보이기 시작했다.{/cps}"

    M "{cps=27.5}피가 나잖아!{w=0.3} 운동화도 더러워지기 시작했고!!{/cps}"

    M "{cps=27.5}자 업혀. 보건실에 가야겠어.{/cps}"

    A "{cps=24}으응…{/cps}"

    scene bg heal_room
    with dissolve

    M "{cps=27.5}저기…{w=0.3} 아무도 안 계세요..?{/cps}"

    "{cps=21}하필 선생님이 없다니…{w=0.3} 일단 들어가서 약을 구해야겠다.{/cps}"

    M "{cps=27.5}여기 앉아봐.{/cps}"

    show A_sick:
        zoom 0.7
        xalign 0.5


    A "{cps=24}응…{/cps}"

    "{cps=21}먼저 무릎에 묻어있는 흙먼지를 없애고 빨간 요오드 통을 천천히, {w=0.3}부드럽게 발랐다.{/cps}"

    A "{cps=24}읏…{w=0.3} 따가워…{/cps}"

    M "{cps=27.5}미안!{w=0.3} 많이 따갑지?{/cps}"

    A "{cps=10}으…{/cps}{w=0.3}{cps=24} 괜찮아요…{/cps}"

    A "{cps=24}조금 따가운 것 뿐이네요{/cps}"

    M "{cps=27.5}미안해. 조금만 참아줘{/cps}"

    A "{cps=24}네…{/cps}"

    M "{cps=27.5}잠깐. 운동화에 얼룩이 졌는데…{/cps}"

    M "{cps=27.5}잠시 신발 좀 벗어볼래?{/cps}"

    "{cps=21}신발을 벗자 엄지 쪽 스타킹이 점점 붉게 달아오르고 있었다.{/cps}"

    M "{cps=27.5}발가락에도 피가 났구나…{/cps}"

    M "{cps=27.5}미안한데. 상처를 보려면 스타킹도 잠시 벗어야 할 것 같아.{/cps}"

    M "{cps=27.5}괜찮을까.?{/cps}"

    hide A_sick
    show A_suprised:
        zoom 0.7
        xalign 0.5

    A "{cps=10}스…{/cps}{w=0.3}{cps=24}스타킹도?{/cps}"

    A "{cps=24}치료를 위한거라면…{w=0.3} 응.{/cps}"

    "{cps=21}코코네는 얼굴을 살짝 붉히며 조심스레 스타킹을 내렸다.{/cps}"

    "{cps=21}조심스레 발가락에도 약을 바르며 치료를 계속했다.{/cps}"

    hide A_suprised
    show A_shy:
        zoom 0.6
        xalign 0.5

    A "{cps=24}마세 상…{/cps}"

    M "{cps=27.5}응?{/cps}"

    A "{cps=24}고마워…요…{/cps}"

    M "{cps=27.5}이정도야 뭐. 별거 아니야{/cps}"

    "{cps=21}불 꺼진 보건실에 적막히 나눠진 두 대화는 두 사람만으로도 방 속 온기를 채우는 데 충분했다.{/cps}"
    if kokone_point ==7:
        jump scene_8_2_0
    
    jump scene_9

label scene_8_2:
    $nozomi_point += 3
    
    scene bg gangdang
    with dissolve


    "선생님" "{cps=25}이번에는 자유 시간이다!{w=0.3} 운동장은 공사 중이니…{w=0.3} 피구나 하도록!{/cps}"

    "\!\@\#" "{cps=25}와아아아아!{/cps}"

    "{cps=21}피구. 피구 정도는 할만하다.{/cps}"

    "{cps=21}이래봐도 중학생 시절 피하기로는 비견될 이가 없을 정도이니, {w=0.3}끈질긴 생존력엔 자신있었다.{/cps}"

    "{cps=21}오히려 걱정되는 건 저 노조미.{/cps}"

    "{cps=21}항상 먼저 탈락하고는 게임이 끝나면 울기만 한다.{/cps}"

    "{cps=21}물론 달래주는 것 또한 나의 역할…{/cps}"

    "{cps=21}상당히 귀찮다. 상당히.{/cps}"

    "{cps=21}10분 후…{/cps}"

    show B_smiling:
        zoom 0.6
        xalign 0.5
        yalign -0.7

    B "{cps=30}끼야약!{w=0.3} 나만 남았어!!{/cps}"

    M "{cps=27.5}그러게. 우리 둘만 남았네.{/cps}"

    B "{cps=30}에잇!{w=0.3} 죽어라!{w=0.3} 센토!{/cps}"

    "{cps=21}마치 사냥 전 고양이의 준비 자세와 같은 노조미.{/cps}"

    "{cps=21}그 공은 준비과정마저 부끄러울 정도로 짧게 날라왔다.{/cps}"

    M "{cps=27.5}어레?{w=0.3} 공이 나에게…{/cps}"

    hide B_smiling
    show B_suprised:
        zoom 0.7
        xalign 0.5

    B "{cps=10}아…{/cps}{w=0.3}{cps=30} 안돼!{/cps}"

    M "{cps=27.5}이제 게임을 끝내볼까{/cps}"

    "{cps=21}무척이나 세게 던질 듯한 자세를 준비했다.{/cps}"

    B "{cps=30}꺄아아악!{/cps}"

    "{cps=21}툭{/cps}"

    M "{cps=27.5}미안해. 다음엔 맞아줄게. 졌다고 울지말고{/cps}"

    hide B_suprised
    show B_super_shy:
        zoom 0.7
        xalign 0.5
        yalign-0.2

    B "{cps=30}!!!!!!!!{/cps}"

    ## 얼굴이 토마토가 됨

    B "{cps=10}으…{/cps}{w=0.3}{cps=30} 으어…{w=0.3} 어…{w=0.3} 에…{/cps}"

    M "{cps=27.5}고장났구만{/cps}"

    B "{cps=30}너…. 그…. 아…{/cps}"

    B "{cps=30}펑!!!!{/cps}"
    with vpunch
    with vpunch
    with vpunch

    ## 화면 계속 흔들림

    if nozomi_point == 7:
        jump scene_8_1_0

    jump scene_9

label scene_8_1_0:

    scene bg rain_room
    with dissolve

    "{cps=21}비가 억수같이 쏟아진다.{/cps}"

    "{cps=21}우산도 없는데…{w=0.3} 제길…{/cps}"

    show A_smiling:
        zoom 0.65
        xalign 0.5


    A "{cps=24}엇?{w=0.3} 마세 상?{w=0.3} 아직 안 가셨네요..{/cps}"

    M "{cps=10}어..{/cps}{w=0.3}{cps=27.5} 응…{w=0.3} 비가 엄청 오는데 우산을 안 들고와서…{/cps}"

    A "{cps=5}..{/cps}{w=0.3}{cps=24}.{/cps}"

    A "{cps=24}혹시 부담되지 않는다면…{w=0.3} 저랑 같이 쓰실래요?{/cps}"

    M "{cps=27.5}!!!{/cps}"

    M "{cps=27.5}괜찮을까?{/cps}"

    A "{cps=24}괜찮지 않을까요?{/cps}"

    scene bg rain_go_home
    with dissolve

    "{cps=21}코코네는 마세와의 거리를 유지하기 위해 한쪽 어깨를 우산 밖으로 내민 채 걷고 있었다.{/cps}"

    "{cps=21}축축하게 젖어 찝찝하고 차가운 느낌이 가시지 않는 그때. 따뜻하고도 거친 손이 어깨를 가린다.{/cps}"

    M "{cps=27.5}마시로 상. 어깨가 젖고있잖아.{/cps}"

    show A_shy:
        zoom 0.6
        xalign 0.5
        yalign -0.5


    A "{cps=24}아!{w=0.3} 네..{w=0.3} 고마워요.{/cps}"

    M "{cps=27.5}이렇게 밖으로 튀어나와 있으면 계속 젖어버리게 될 거라구{/cps}"

    M "{cps=27.5}좀 더…{w=0.3} 안으로…{/cps}"

    "{cps=21}마세가 자신의 몸을 코코네와 더욱 가까이 하기 시작했다.{/cps}"

    "{cps=21}그 거리는 닿을 듯, {w=0.3}닿지 않을 듯 아슬아슬한 경계에 머물렀다.{/cps}"

    hide A_shy
    show A_super_shy:
        zoom 0.6
        xalign 0.5
        yalign -0.5

    A "{cps=24}!!!{/cps}"

    A "{cps=24}가까워…{/cps}"

    "{cps=21}둘은 말 없이 빗속을 걸어갔다. 가는 동안 들리는 소리는 빗소리와 어딘가 쿵쾅대는 소리뿐{/cps}"

    M "{cps=27.5}오늘 우산 씌워줘서 고마웠어 마시로 상.{/cps}"

    M "{cps=27.5}집까지 조심히 들어가~!{/cps}"

    A "{cps=3}ㄴ..{/cps}{w=0.3}{cps=24} 네…~{/cps}"

    scene black
    with dissolve

    A "{cps=24}뭐지…{w=0.3} 아직 관심이..?{/cps}"
    jump scene_9

label scene_8_2_0:
    
    scene bg playground
    with dissolve



    M "{cps=27.5}야 노조미. 계주 잘 뛰었냐?{/cps}"

    show B_normal:
        xalign 0.5
        yalign -1.5
        zoom 0.5

    B "{cps=30}어?{w=0.3} 응…{w=0.3} 평소에 뛰어다닌 덕분일까?{w=0.3} 큰 무리는 아니였어.{/cps}"

    B "{cps=30}그나저나 너 마시로 상 업고 보건실 가던데…{w=0.3} 괜찮은 거였어?{/cps}"

    M "{cps=27.5}큰 문제는 없었어. 괜찮아.{/cps}"

    B "{cps=30}그렇구나…..{/cps}"

    M "{cps=27.5}너 그래도 힘들텐데, 이거 하나 먹어{/cps}"

    B "{cps=30}응?{w=0.3} 이게 뭐야. 음료수?{/cps}"

    B "{cps=30}마시로 상한테 딱 달라붙어있더만. 이런 건 걔한테 줘야 되는 거 아냐?!{/cps}"

    M "{cps=27.5}이건 노조미, 너를 생각해서 산거야.{/cps}"

    M "{cps=27.5}요즘따라 너랑 제대로 얘기도 못 했네.{/cps}"

    M "{cps=27.5}미안{/cps}"
    hide B_normal
    show B_super_shy:
        zoom 0.7
        xalign 0.5
        yalign -0.2

    B "{cps=5}..{/cps}{w=0.3}{cps=30}.{/cps}"

    B "{cps=30}진짜…{w=0.3} 바보..!{/cps}"
    
    jump scene_9