label v2_b2:
    $ story_bgm("warm")
    # [B02 공통] 어린 시절 함께 놀던 놀이터
    # 늦은 오후의 놀이터 배경
    # 배경 전환: old_playground
    $ story_clear_fx()
    scene bg old_playground
    with dissolve
    # 매미 소리
    # 그네가 움직이는 소리
    "{cps=21}집으로 돌아가는 길.{/cps}"
    "{cps=21}어릴적 자주 놀았던 놀이터가 눈에 들어온다.{/cps}"
    M "{cps=27.5}이 놀이터도 참 오랫동안 그대로네...{/cps}"
    show nozomi uniform smile at nozomi_center
    B "{cps=30}으으으~!!{/cps}"
    M "{cps=27.5}응?{/cps}"
    # 그네를 타고 있는 노조미
    show nozomi uniform normal at nozomi_center
    B "{cps=30}조금만 더 높이...!!{/cps}"
    M "{cps=27.5}너 여기서 뭐하냐...?{/cps}"
    # 노조미가 놀라는 표정
    show nozomi uniform surprised at nozomi_center
    B "{cps=40}으악!!{/cps}"
    show nozomi uniform flustered at nozomi_center
    B "{cps=30}뭐야! [aisuru_name_with('잖아', '이잖아')!q]!{/cps}"
    M "{cps=27.5}고등학생이나 돼서 그네 타고 있는거야?{/cps}"
    show nozomi uniform annoyed at nozomi_center
    B "{cps=30}그네 타는데 나이 제한이라도 있어?!{/cps}"
    M "{cps=27.5}아니 뭐... 그건 아니지만.{/cps}"
    # 노조미가 옆에 있는 그네를 가리킴
    show nozomi uniform happy at nozomi_center
    B "{cps=30}[player_given_name!q]도 이리 와!{/cps}"
    show nozomi uniform happy at nozomi_center
    B "{cps=30}오랜만에 같이 놀자!{/cps}"
    menu:
        "오랜만에 같이 놀아볼까?":
            $ renpy.block_rollback()
            $ v2_gain("B", 3)
            $ renpy.block_rollback()
            call v2_b2_success
        "오늘은 그냥 집에 가야겠다.":
            $ renpy.block_rollback()
            M "{cps=27.5}미안. 오늘은 먼저 갈게.{/cps}"
            show nozomi uniform smile at nozomi_center
            B "{cps=30}에에~?{/cps}"
            show nozomi uniform annoyed at nozomi_center
            B "{cps=30}흥! 나 혼자 놀거야!{/cps}"
            # 노조미에게 손을 흔들고 떠남
    $ story_clear_fx()
    return

label v2_b2_success:
    $ story_bgm("memory")
    # [B02 성공] 노조미와 어린 시절의 추억을 이야기함
    # 두 사람이 나란히 그네를 타는 장면
    M "{cps=27.5}이야... 그네 타는것도 오랜만이네.{/cps}"
    show nozomi uniform happy at nozomi_center
    B "{cps=30}히히~ 옛날 생각 나지?{/cps}"
    M "{cps=27.5}그러게. 어릴때는 맨날 여기서 놀았는데.{/cps}"
    show nozomi uniform happy at nozomi_center
    B "{cps=30}아! [player_given_name!q] 그거 기억나?{/cps}"
    M "{cps=27.5}뭐?{/cps}"
    show nozomi uniform happy at nozomi_center
    B "{cps=30}우리 어릴때 여름마다 계곡 놀러갔었잖아!{/cps}"
    M "{cps=27.5}아아~ 기억나지!{/cps}"
    M "{cps=27.5}너 물수제비 엄청 못했었는데.{/cps}"
    # 노조미가 인상을 씀
    show nozomi uniform annoyed at nozomi_center
    B "{cps=30}야!!{/cps}"
    show nozomi uniform confident at nozomi_center
    B "{cps=30}나 지금은 잘하거든?!{/cps}"
    M "{cps=27.5}에이~ 돌 던질때마다 퐁당퐁당 소리밖에 안났으면서.{/cps}"
    show nozomi uniform annoyed at nozomi_center
    B "{cps=30}너 진짜...!!{/cps}"
    M "{cps=27.5}하하하하!{/cps}"
    # 노조미가 웃는 표정
    show nozomi uniform smile at nozomi_center
    B "{cps=30}그래도 재밌었잖아~{/cps}"
    M "{cps=27.5}응. 그건 인정.{/cps}"
    # 그네가 천천히 멈춤
    # 잔잔한 BGM
    show nozomi uniform normal at nozomi_center
    B "{cps=20}[player_given_name!q].{/cps}"
    M "{cps=27.5}응?{/cps}"
    show nozomi uniform normal at nozomi_center
    B "{cps=30}우리 어릴때 했던 약속 기억나?{/cps}"
    M "{cps=27.5}약속?{/cps}"
    show nozomi uniform normal at nozomi_center
    B "{cps=30}응. 여기서 했던거 있잖아.{/cps}"
    "{cps=21}약속이라...{/cps}"
    M "{cps=27.5}으음...{/cps}"
    M "{cps=27.5}미안. 무슨 약속이었지?{/cps}"
    # 노조미의 미소가 잠시 사라짐
    show nozomi uniform sad at nozomi_center
    B "{cps=15}...{/cps}"
    show nozomi uniform sad at nozomi_center
    B "{cps=20}기억 안나는구나...{/cps}"
    M "{cps=27.5}응? 중요한 약속이었어?{/cps}"
    # 노조미가 애써 밝게 웃음
    show nozomi uniform happy at nozomi_center
    B "{cps=30}아니아니! 별거 아니야!{/cps}"
    show nozomi uniform smile at nozomi_center
    B "{cps=30}그냥 갑자기 생각나서 물어본거야~{/cps}"
    M "{cps=27.5}그래...?{/cps}"
    show nozomi uniform smile at nozomi_center
    B "{cps=30}아아~ 벌써 시간이 이렇게 됐네!{/cps}"
    show nozomi uniform happy at nozomi_center
    B "{cps=30}이제 집에 가자!{/cps}"
    M "{cps=27.5}그래!{/cps}"
    # 두 사람이 놀이터를 떠남
    # 비어있는 그네를 잠시 보여줌
    hide nozomi
    "{cps=21}무슨 약속이었을까...?{/cps}"
    "{cps=21}아무리 생각해봐도 기억나는게 없다.{/cps}"
    return

label v2_a1:
    $ story_bgm("warm")
    # [A01 공통] 갑작스럽게 비가 내리는 하굣길
    # 비 내리는 학교 현관
    # 배경 전환: rain_room
    $ story_clear_fx()
    scene bg rain_room
    with dissolve
    $ story_fx("rain", "story_rain", True)
    # 빗소리 반복 재생
    "{cps=21}쏴아아아아...{/cps}"
    M "{cps=27.5}아... 망했다.{/cps}"
    "{cps=21}아침까지만 해도 그렇게 맑았던 하늘에서 비가 쏟아지고 있다.{/cps}"
    M "{cps=27.5}우산도 안가져왔는데...{/cps}"
    # 잠시 시간이 흐름
    M "{cps=27.5}그칠 생각이 없나보네.{/cps}"
    hide A_smiling
    hide v2_a
    show kokone uniform normal at kokone_left
    A "{cps=24}어머. [player_given_name!q] 씨?{/cps}"
    # 우산을 들고 있는 코코네 등장
    M "{cps=27.5}어? 코코네!{/cps}"
    show kokone uniform normal at kokone_left
    A "{cps=24}아직 안가셨네요?{/cps}"
    M "{cps=27.5}응. 비가 갑자기 내려서 말이야.{/cps}"
    show kokone uniform normal at kokone_left
    A "{cps=24}우산을 안가져오셨나봐요.{/cps}"
    M "{cps=27.5}그러게...{/cps}"
    menu:
        "코코네에게 같이 가자고 부탁한다.":
            $ renpy.block_rollback()
            $ v2_gain("A", 3)
            $ renpy.block_rollback()
            call v2_a1_success
        "그냥 비를 맞고 가야겠다.":
            $ renpy.block_rollback()
            M "{cps=27.5}뭐... 집에 가서 씻으면 되겠지!{/cps}"
            show kokone uniform normal at kokone_left
            A "{cps=24}에엣? 그냥 가시게요?{/cps}"
            M "{cps=27.5}응! 내일 봐 코코네!{/cps}"
            show kokone uniform normal at kokone_left
            A "{cps=24}아... 조심해서 가세요!{/cps}"
            # 빗속으로 뛰어가는 센토
            "{cps=21}으아아... 생각보다 차갑다!!{/cps}"
    $ story_stop("story_rain", 0.8)
    $ story_clear_fx()
    return

label v2_a1_success:
    $ story_bgm("romance")
    # [A01 성공] 코코네와 우산을 쓰고 귀가
    M "{cps=27.5}혹시... 같이 가도 될까?{/cps}"
    # 코코네가 놀라는 표정
    hide A_smiling
    hide v2_a
    show kokone uniform surprised at kokone_left
    A "{cps=24}저랑요?{/cps}"
    M "{cps=27.5}응. 괜찮다면 말이야.{/cps}"
    show kokone uniform surprised at kokone_left
    A "{cps=24}물론 괜찮죠!{/cps}"
    show kokone uniform surprised at kokone_left
    A "{cps=24}그런데 우산이 하나뿐인데... 괜찮으시겠어요?{/cps}"
    M "{cps=27.5}이 정도면 충분하지!{/cps}"
    # 코코네가 살짝 얼굴을 붉힘
    show kokone uniform shy at kokone_left
    A "{cps=24}그럼... 같이 가요.{/cps}"
    # 비 내리는 하굣길 배경
    # 배경 전환: rain_go_home
    $ story_clear_fx(keep_rain=True)
    scene bg rain_go_home
    with dissolve
    # 우산을 함께 쓰고 걸어가는 장면
    # 우산에 빗방울이 떨어지는 소리
    "{cps=21}우산 위로 떨어지는 빗방울 소리가 귓가에 울린다.{/cps}"
    hide A_smiling
    hide v2_a
    show kokone uniform normal at kokone_left
    A "{cps=24}요즘 날씨가 참 이상하네요~{/cps}"
    M "{cps=27.5}그러게. 아침에는 그렇게 덥더니...{/cps}"
    "{cps=21}그런데...{/cps}"
    "{cps=21}어깨가 점점 축축해지는 기분이다.{/cps}"
    "{cps=21}아니, 기분이 아니라 실제로 젖고 있다!{/cps}"
    menu:
        "우산을 조금만 이쪽으로 기울여줄래?":
            $ renpy.block_rollback()
            call v2_a1_normal
        "코코네에게 조금 더 가까이 다가간다.":
            $ renpy.block_rollback()
            $ v2_gain("A", 2)
            $ renpy.block_rollback()
            call v2_a1_close
    return

label v2_a1_normal:
    M "{cps=27.5}코코네. 우산 조금만 이쪽으로 기울여줄래?{/cps}"
    M "{cps=27.5}어깨가 좀 젖어서 말이야.{/cps}"
    # 코코네가 놀라는 표정
    hide A_smiling
    hide v2_a
    show kokone uniform surprised at kokone_left
    A "{cps=24}앗! 죄송해요!{/cps}"
    # 우산 위치를 조정함
    show kokone uniform surprised at kokone_left
    A "{cps=24}이제 괜찮으세요?{/cps}"
    M "{cps=27.5}응! 고마워.{/cps}"
    show kokone uniform surprised at kokone_left
    A "{cps=24}미처 신경쓰지 못했네요...{/cps}"
    M "{cps=27.5}괜찮아~{/cps}"
    "{cps=21}빗소리를 넘어 들려오던 목소리는 목적지에 도달하자 정적을 유지했다.{/cps}"
    show kokone uniform surprised at kokone_left
    A "{cps=24}그럼 내일 봬요!{/cps}"
    M "{cps=27.5}응. 우산 고마웠어!{/cps}"
    return

label v2_a1_close:
    # 센토가 우산 안쪽으로 조금 가까이 이동
    # 코코네 스프라이트 확대
    hide A_smiling
    hide v2_a
    show kokone uniform normal at kokone_left
    A "{cps=24}앗...!{/cps}"
    # 코코네가 당황하는 표정
    show kokone uniform shy at kokone_left
    A "{cps=24}[aisuru_name_stutter()!q]... [player_given_name!q] 씨?{/cps}"
    M "{cps=27.5}아. 미안. 어깨가 좀 젖어서.{/cps}"
    # 코코네가 센토의 젖은 어깨를 확인함
    show kokone uniform surprised at kokone_left
    A "{cps=24}어머! 죄송해요...{/cps}"
    show kokone uniform surprised at kokone_left
    A "{cps=24}제가 우산을 제대로 안들고 있었네요.{/cps}"
    M "{cps=27.5}괜찮아. 이러면 안젖으니까.{/cps}"
    # 코코네가 얼굴을 붉힘
    show kokone uniform shy at kokone_left
    A "{cps=10}네...{/cps}"
    $ story_stop(fade=1.5)
    # 빗소리만 남기고 BGM 음량 감소
    "{cps=21}아까까지 그렇게 잘 이어지던 대화가 갑자기 끊겼다.{/cps}"
    M "{cps=27.5}코코네?{/cps}"
    show kokone uniform shy at kokone_left
    A "{cps=24}ㄴ... 네?!{/cps}"
    M "{cps=27.5}불편하면 말해줘.{/cps}"
    show kokone uniform shy at kokone_left
    A "{cps=24}아니에요! 괜찮아요!{/cps}"
    # 코코네가 시선을 피함
    show kokone uniform shy at kokone_left
    A "{cps=10}그냥... 조금 놀랐을 뿐이에요.{/cps}"
    # 두 사람이 빗속을 걸어감
    "{cps=21}빗소리 사이로 서로의 발걸음 소리가 들린다.{/cps}"
    "{cps=21}평소보다 집으로 가는 길이 짧게 느껴진다.{/cps}"
    # 헤어지는 장소 도착
    show kokone uniform shy at kokone_left
    A "{cps=24}그... 그럼 내일 봬요!{/cps}"
    M "{cps=27.5}응! 오늘 정말 고마웠어!{/cps}"
    # 코코네가 부끄러워하며 손을 흔듦
    show kokone uniform shy at kokone_left
    A "{cps=24}후훗... 네!{/cps}"
    return

label v2_c17:
    $ story_bgm("daily")
    # [C17 공통] 두 히로인의 생일을 알게 되는 장면
    # 교실 배경
    # 배경 전환: bright_classroom
    $ story_clear_fx()
    scene bg bright_classroom
    with dissolve
    # 교실 앞 스크린에 AI로 생성한 수업자료 표시
    "선생님" "{cps=25}자~ 다음 자료를 보면...{/cps}"
    # AI 특유의 어색한 이미지가 포함된 PPT
    # 학생들이 웅성거림
    "학생" "{cps=25}쌤! 이거 AI로 만든거 아니에요?{/cps}"
    "선생님" "{cps=25}어? 티나나?{/cps}"
    # 학생들의 웃음소리
    "학생" "{cps=25}여기 글자가 이상하잖아요!{/cps}"
    "선생님" "{cps=25}아이고... 이건 확인을 못했네.{/cps}"
    "선생님" "{cps=25}요즘은 자료 만드는것도 AI한테 맡긴단 말이야~{/cps}"
    "학생" "{cps=25}쌤은 그럼 뭐해요?!{/cps}"
    "선생님" "{cps=25}어허! 수업은 선생님이 하잖아!{/cps}"
    # 학생들의 웃음소리
    "{cps=21}그러고보니 요즘 선생님의 수업자료가 전부 비슷하게 생겼다.{/cps}"
    "{cps=21}저것도 전부 AI가 만든건가...?{/cps}"
    # 수업 종료 종소리
    $ story_fx("school_bell")
    # 쉬는시간
    "{cps=21}아. 그러고보니...{/cps}"
    "{cps=21}코코네에 대해 아는게 생각보다 별로 없다.{/cps}"
    M "{cps=27.5}코코네!{/cps}"
    # 코코네 등장
    hide A_smiling
    hide v2_a
    show kokone uniform normal at kokone_left
    A "{cps=24}네? [player_given_name!q] 씨!{/cps}"
    M "{cps=27.5}그러고보니 코코네는 생일이 언제야?{/cps}"
    # 코코네가 의아해하는 표정
    show kokone uniform question at kokone_left
    A "{cps=24}갑자기 생일이요?{/cps}"
    M "{cps=27.5}응. 그냥 궁금해서!{/cps}"
    show kokone uniform happy at kokone_left
    A "{cps=24}후훗~ 마침 얼마 안남았어요.{/cps}"
    show kokone uniform happy at kokone_left
    A "{cps=24}오늘부터 딱 4일 뒤랍니다!{/cps}"
    M "{cps=27.5}뭐? 그렇게 얼마 안남았다고?{/cps}"
    show kokone uniform happy at kokone_left
    A "{cps=24}네!{/cps}"
    "{cps=21}잠깐만...{/cps}"
    "{cps=21}4일 뒤...?{/cps}"
    "{cps=21}어라? 노조미 생일도 그날 아니었나?{/cps}"
    M "{cps=27.5}세상에...{/cps}"
    show kokone uniform happy at kokone_left
    A "{cps=24}왜 그러세요?{/cps}"
    M "{cps=27.5}아니야! 아무것도 아니야.{/cps}"
    # 코코네가 의아해하는 표정
    show kokone uniform question at kokone_left
    A "{cps=24}흐음...?{/cps}"
    # 시간이 흐른 후 주인공 방
    # 저녁 배경
    "{cps=21}코코네와 노조미의 생일이 같은 날이라니...{/cps}"
    "{cps=21}이런 우연도 있구나.{/cps}"
    "{cps=21}그럼 생일선물을 준비해야 할텐데...{/cps}"
    menu:
        "코코네의 생일을 챙긴다.":
            $ renpy.block_rollback()
            $ v2_birthday_target = "A"
            "{cps=21}역시 코코네의 생일을 챙겨줘야겠어.{/cps}"
            "{cps=21}편의점에 선물로 줄만한 물건이 있는지 찾아봐야겠다.{/cps}"
        "노조미의 생일을 챙긴다.":
            $ renpy.block_rollback()
            $ v2_birthday_target = "B"
            "{cps=21}아무래도 몇년을 알고 지낸 친구인데...{/cps}"
            "{cps=21}노조미에게 줄 선물을 편의점에서 찾아봐야겠다.{/cps}"
        "두 사람 모두의 생일을 챙긴다.":
            $ renpy.block_rollback()
            $ v2_birthday_target = "both"
            "{cps=21}굳이 한 사람만 챙길 필요는 없잖아?{/cps}"
            "{cps=21}편의점에서 두 사람에게 줄 선물을 준비해야겠다.{/cps}"
    $ v2_birthday_day = day + 4
    $ renpy.block_rollback()
    call v2_birthday_advice
    # 스토리 단독 테스트에서는 날짜 진행을 생략하고 생일 이벤트를 호출.
    if not v2_use_house:
        call v2_birthday
    $ story_clear_fx()
    return

label v2_birthday_advice:
    $ story_bgm("night")
    # 주인공 방 배경
    # 배경 전환: M_house_night
    $ story_clear_fx()
    scene bg M_house_night
    with dissolve
    # AI 비서 기본 표정
    AI "{cps=33.5}[player_given_name!q]님. 생일선물을 고민하고 계십니까?{/cps}"
    M "{cps=27.5}어? 어떻게 알았어?{/cps}"
    AI "{cps=33.5}오늘 두 사람의 생일에 대해 알아보셨으니까요.{/cps}"
    M "{cps=27.5}아아... 그렇지.{/cps}"
    if v2_birthday_target == "A":
        AI "{cps=33.5}마시로 코코네님께는 목걸이를 추천드립니다.{/cps}"
        M "{cps=27.5}목걸이?{/cps}"
        AI "{cps=33.5}네. 평소 마시로님의 취향을 고려했을 때 만족도가 높을 것으로 예상됩니다.{/cps}"
        M "{cps=27.5}오오... 목걸이라.{/cps}"
    elif v2_birthday_target == "B":
        AI "{cps=33.5}츠키시로 노조미님께는 반지를 추천드립니다.{/cps}"
        M "{cps=27.5}반지? 노조미한테?{/cps}"
        AI "{cps=33.5}네. 오랫동안 간직할 수 있는 물건이 적절할 것으로 판단됩니다.{/cps}"
        M "{cps=27.5}흐음... 그런가?{/cps}"
    else:
        AI "{cps=33.5}마시로님께는 목걸이, 츠키시로님께는 반지를 추천드립니다.{/cps}"
        M "{cps=27.5}목걸이랑 반지라...{/cps}"
        M "{cps=27.5}돈이 좀 많이 들겠는데?{/cps}"
        AI "{cps=33.5}그렇다면 아르바이트를 권장드립니다.{/cps}"
        M "{cps=27.5}끙...{/cps}"
    AI "{cps=33.5}편의점에서 해당 상품을 구매하실 수 있습니다. 이후 워터파크 일정에 필요한 수영복 비용도 고려해 주세요.{/cps}"
    M "{cps=27.5}그래! 고마워.{/cps}"
    # AI가 미소 짓는 표정
    AI "{cps=33.5}도움이 되어 기쁩니다.{/cps}"
    "{cps=21}역시 이런건 아이에게 물어보는게 편하네.{/cps}"
    return

label v2_birthday:
    $ story_bgm("daily")
    # [생일 공통] C17 발생 4일 후
    # 등굣길 배경
    # 배경 전환: go_to_school
    $ story_clear_fx()
    scene bg go_to_school
    with dissolve
    "{cps=21}드디어 생일 당일이다!{/cps}"
    if v2_birthday_target == "A":
        call v2_c17_a
    elif v2_birthday_target == "B":
        call v2_c17_b
    elif v2_birthday_target == "both":
        call v2_c17_both
    $ story_clear_fx()
    return

label v2_c17_a:
    $ story_bgm("romance")
    # [C17-A] 코코네의 생일
    # 교실 배경
    # 배경 전환: bright_classroom
    $ story_clear_fx()
    scene bg bright_classroom
    with dissolve
    # 코코네 주변에 학생들이 모여 있음
    "학생" "{cps=25}마시로 상! 생일 축하해!{/cps}"
    hide A_smiling
    hide v2_a
    show kokone summer normal at kokone_left
    A "{cps=24}와아~ 정말 고마워요!{/cps}"
    "학생" "{cps=25}이것도 받아줘!{/cps}"
    show kokone summer surprised at kokone_left
    A "{cps=24}어머! 이렇게까지 안해주셔도 되는데...{/cps}"
    "{cps=21}코코네의 책상 위에 생일선물이 하나둘씩 쌓여간다.{/cps}"
    "{cps=21}역시 우리 학교의 가희답구나...{/cps}"
    M "{cps=27.5}으음...{/cps}"
    "{cps=21}지금 가기에는 사람이 너무 많다.{/cps}"
    # 시간이 흐르는 연출
    # 학생들이 모두 자리를 떠남
    "{cps=21}좋아! 지금이다!{/cps}"
    M "{cps=27.5}코코네!{/cps}"
    show kokone summer surprised at kokone_left
    A "{cps=24}어머. [player_given_name!q] 씨!{/cps}"
    M "{cps=27.5}생일 축하해!{/cps}"
    show kokone summer happy at kokone_left
    A "{cps=24}후훗~ 기억하고 계셨군요!{/cps}"
    if shop_owned("necklace") <= 0:
        M "{cps=27.5}선물을 준비하고 싶었는데... 미안해.{/cps}"
        show kokone summer happy at kokone_left
        A "{cps=24}괜찮아요! 축하해주신 것만으로도 충분한걸요.{/cps}"
        return
    # 목걸이가 들어있는 선물 상자를 꺼냄
    M "{cps=27.5}그리고... 짠!{/cps}"
    # 목걸이 이미지 표시
    show kokone summer happy at kokone_left
    A "{cps=24}와아...!!{/cps}"
    show kokone summer happy at kokone_left
    A "{cps=24}목걸이네요? 정말 예뻐요!{/cps}"
    M "{cps=27.5}마음에 들어?{/cps}"
    show kokone summer happy at kokone_left
    A "{cps=24}물론이죠!{/cps}"
    $ shop_inventory["necklace"] -= 1
    $ renpy.block_rollback()
    if shop_owned("necklace") <= 0:
        $ del shop_inventory["necklace"]
        $ renpy.block_rollback()
    menu:
        "직접 목걸이를 걸어준다.":
            $ renpy.block_rollback()
            $ v2_gain("A", 5)
            $ renpy.block_rollback()
            call v2_c17_a_wear
        "목걸이를 선물로 건네준다.":
            $ renpy.block_rollback()
            $ v2_gain("A", 3)
            $ renpy.block_rollback()
            M "{cps=27.5}자! 코코네꺼야.{/cps}"
            show kokone summer happy at kokone_left
            A "{cps=24}정말 고마워요!{/cps}"
            show kokone summer happy at kokone_left
            A "{cps=24}소중히 간직할게요. [player_given_name!q] 씨!{/cps}"
            # 코코네가 목걸이 상자를 들고 웃음
    return

label v2_c17_a_wear:
    M "{cps=27.5}내가 걸어줄까?{/cps}"
    # 코코네가 놀라는 표정
    hide A_smiling
    hide v2_a
    show kokone summer surprised at kokone_left
    A "{cps=24}네...?{/cps}"
    M "{cps=27.5}혼자 걸기 힘들잖아.{/cps}"
    show kokone summer surprised at kokone_left
    A "{cps=3}ㅈㅈ...{/cps}{w=0.3}{cps=24}직접요?{/cps}"
    M "{cps=27.5}응. 괜찮다면!{/cps}"
    # 코코네가 부끄러워하며 고개를 끄덕임
    show kokone summer shy at kokone_left
    A "{cps=10}그럼... 부탁드릴게요.{/cps}"
    # 코코네가 머리카락을 정리함
    # 목걸이를 걸어주는 연출
    # 코코네가 긴장한 표정
    show kokone summer shy at kokone_left
    A "{cps=24}...{/cps}"
    M "{cps=27.5}잠시만... 이게 어떻게 잠그는거지?{/cps}"
    show kokone summer shy at kokone_left
    A "{cps=24}으으...{/cps}"
    M "{cps=27.5}아! 됐다!{/cps}"
    # 목걸이를 착용한 코코네 등장
    M "{cps=27.5}오오~ 역시 잘 어울리네!{/cps}"
    # 코코네가 얼굴을 붉힘
    show kokone summer shy at kokone_left
    A "{cps=24}그... 그런가요?{/cps}"
    M "{cps=27.5}응! 정말 예쁘다.{/cps}"
    show kokone summer surprised at kokone_left
    A "{cps=24}!!!{/cps}"
    # 코코네가 목걸이를 바라보며 미소 지음
    show kokone summer happy at kokone_left
    A "{cps=20}정말...{/cps}"
    show kokone summer happy at kokone_left
    A "{cps=24}고마워요. [player_given_name!q] 씨.{/cps}"
    show kokone summer happy at kokone_left
    A "{cps=24}오랫동안 간직할게요.{/cps}"
    M "{cps=27.5}응! 생일 축하해!{/cps}"
    return

label v2_c17_b:
    $ story_bgm("romance")
    # [C17-B] 노조미의 생일
    # 쉬는시간 교실 배경
    # 배경 전환: bright_classroom
    $ story_clear_fx()
    scene bg bright_classroom
    with dissolve
    M "{cps=27.5}노조미!{/cps}"
    # 노조미 등장
    show nozomi uniform question at nozomi_center
    B "{cps=30}응? 왜?{/cps}"
    M "{cps=27.5}오늘 무슨 날이게~?{/cps}"
    show nozomi uniform question at nozomi_center
    B "{cps=30}뭐야? 갑자기 퀴즈야?{/cps}"
    M "{cps=27.5}생일 축하한다!{/cps}"
    # 노조미가 놀라는 표정
    show nozomi uniform surprised at nozomi_center
    B "{cps=30}오오오~!!{/cps}"
    show nozomi uniform happy at nozomi_center
    B "{cps=30}기억하고 있었네?!{/cps}"
    M "{cps=27.5}내가 네 생일을 잊어버릴리가 없잖아.{/cps}"
    show nozomi uniform happy at nozomi_center
    B "{cps=30}히히~{/cps}"
    if shop_owned("ring") <= 0:
        M "{cps=27.5}선물까지 준비하고 싶었는데 말이야...{/cps}"
        show nozomi uniform smile at nozomi_center
        B "{cps=30}에이~ 됐어! 기억해준 것만으로도 고마워!{/cps}"
        return
    M "{cps=27.5}자! 그리고 이거.{/cps}"
    # 작은 선물 상자를 꺼냄
    show nozomi uniform question at nozomi_center
    B "{cps=30}어라? 이게 뭔데?{/cps}"
    M "{cps=27.5}열어봐!{/cps}"
    # 상자를 여는 효과음
    # 반지 이미지 표시
    show nozomi uniform happy at nozomi_center
    B "{cps=30}우와아아...!!{/cps}"
    show nozomi uniform happy at nozomi_center
    B "{cps=30}반지잖아?!{/cps}"
    M "{cps=27.5}마음에 들어?{/cps}"
    show nozomi uniform happy at nozomi_center
    B "{cps=30}응! 엄청!!{/cps}"
    $ shop_inventory["ring"] -= 1
    $ renpy.block_rollback()
    if shop_owned("ring") <= 0:
        $ del shop_inventory["ring"]
        $ renpy.block_rollback()
    menu:
        "직접 반지를 끼워준다.":
            $ renpy.block_rollback()
            $ v2_gain("B", 5)
            $ renpy.block_rollback()
            call v2_c17_b_wear
        "반지를 선물로 건네준다.":
            $ renpy.block_rollback()
            $ v2_gain("B", 3)
            $ renpy.block_rollback()
            M "{cps=27.5}잘 간직해라~{/cps}"
            show nozomi uniform happy at nozomi_center
            B "{cps=30}히히~ 당연하지!{/cps}"
            show nozomi uniform smile at nozomi_center
            B "{cps=30}고마워 [player_given_name!q]!!{/cps}"
            # 노조미가 반지를 들고 기뻐하는 표정
    return

label v2_c17_b_wear:
    M "{cps=27.5}자. 손 줘봐.{/cps}"
    show nozomi uniform question at nozomi_center
    B "{cps=30}응?{/cps}"
    # 센토가 장난스럽게 한쪽 무릎을 굽힘
    # 노조미가 크게 놀라는 표정
    show nozomi uniform surprised at nozomi_center
    B "{cps=3}ㅁㅁ...{/cps}{w=0.3}{cps=30}뭐하는거야?!{/cps}"
    M "{cps=27.5}뭐긴 뭐야. 반지 끼워주려고 그러지.{/cps}"
    show nozomi uniform flustered at nozomi_center
    B "{cps=30}아니...!!{/cps}"
    show nozomi uniform flustered at nozomi_center
    B "{cps=30}그냥 서서 해도 되잖아!!{/cps}"
    M "{cps=27.5}에이~ 생일인데 분위기 좀 내보자고.{/cps}"
    # 노조미가 얼굴을 붉히며 손을 내밂
    show nozomi uniform shy at nozomi_center
    B "{cps=10}으으... 진짜...{/cps}"
    # 반지를 끼워주는 연출
    # 반지를 착용한 손 이미지
    M "{cps=27.5}자! 됐다!{/cps}"
    # 노조미가 반지를 바라봄
    show nozomi uniform shy at nozomi_center
    B "{cps=20}...예쁘다.{/cps}"
    M "{cps=27.5}그치?{/cps}"
    # 노조미가 부끄러워하며 활짝 웃음
    show nozomi uniform shy at nozomi_center
    B "{cps=30}히히...{/cps}"
    show nozomi uniform smile at nozomi_center
    B "{cps=20}정말 고마워. [player_given_name!q].{/cps}"
    "{cps=21}...{/cps}"
    "{cps=21}이상하다.{/cps}"
    "{cps=21}어릴때부터 수없이 봐왔던 웃는 얼굴인데...{/cps}"
    "{cps=21}오늘따라 노조미가 예뻐보인다.{/cps}"
    show nozomi uniform normal at nozomi_center
    B "{cps=30}[player_given_name!q]?{/cps}"
    M "{cps=27.5}ㅇ... 어?{/cps}"
    show nozomi uniform normal at nozomi_center
    B "{cps=30}왜 그렇게 멍하니 있어?{/cps}"
    M "{cps=27.5}아니! 아무것도 아니야!{/cps}"
    show nozomi uniform smile at nozomi_center
    B "{cps=30}흐음~?{/cps}"
    # 노조미가 장난스럽게 웃음
    show nozomi uniform tease at nozomi_center
    B "{cps=30}이거 절대 안잃어버릴게!{/cps}"
    M "{cps=27.5}그래. 생일 축하한다!{/cps}"
    return

label v2_c17_both:
    $ story_bgm("romance")
    # [C17-BOTH] 두 사람 모두의 생일
    # 교실 배경
    # 배경 전환: bright_classroom
    $ story_clear_fx()
    scene bg bright_classroom
    with dissolve
    # 코코네와 노조미가 이야기를 나누고 있음
    show nozomi uniform question at nozomi_right
    B "{cps=30}마시로 상도 오늘 생일이야?!{/cps}"
    hide A_smiling
    hide v2_a
    show kokone uniform normal at kokone_left
    A "{cps=24}네! 정말 신기하네요~{/cps}"
    show nozomi uniform happy at nozomi_right
    B "{cps=30}우와~ 이런 우연도 있구나!{/cps}"
    M "{cps=27.5}두 사람 다 여기 있었네!{/cps}"
    show kokone uniform normal at kokone_left
    A "{cps=24}[player_given_name!q] 씨!{/cps}"
    show nozomi uniform happy at nozomi_right
    B "{cps=30}오! [player_given_name!q]!{/cps}"
    M "{cps=27.5}두 사람 모두 생일 축하해!{/cps}"
    if shop_owned("necklace") <= 0 or shop_owned("ring") <= 0:
        call v2_birthday_missing_gifts
        return
    # 두 개의 선물 상자를 꺼냄
    M "{cps=27.5}그리고... 짜잔!{/cps}"
    # 두 사람이 놀라는 표정
    show kokone uniform surprised at kokone_left
    A "{cps=24}어머!{/cps}"
    show nozomi uniform surprised at nozomi_right
    B "{cps=30}뭐야뭐야?!{/cps}"
    M "{cps=27.5}코코네는 이거. 노조미는 이거!{/cps}"
    # 목걸이와 반지 이미지 표시
    show kokone uniform surprised at kokone_left
    A "{cps=24}와아... 예쁜 목걸이네요!{/cps}"
    show nozomi uniform happy at nozomi_right
    B "{cps=30}오오! 나는 반지다!!{/cps}"
    # 두 사람이 서로의 선물을 바라봄
    show nozomi uniform question at nozomi_right
    B "{cps=30}근데 [player_given_name!q]...{/cps}"
    show nozomi uniform question at nozomi_right
    B "{cps=30}보통 이런 선물은 한 사람한테만 주는거 아니야?{/cps}"
    show kokone uniform surprised at kokone_left
    A "{cps=24}그러게요... 두 사람 몫을 모두 준비하신거예요?{/cps}"
    M "{cps=27.5}응. 뭐 어때?{/cps}"
    M "{cps=27.5}나한테 소중한 사람들이 같이 웃으면 좋잖아.{/cps}"
    # 잠시 정적
    # 두 사람 모두 놀라는 표정
    show kokone uniform surprised at kokone_left
    A "{cps=24}!!!{/cps}"
    show nozomi uniform shy at nozomi_right
    B "{cps=30}!!!{/cps}"
    M "{cps=27.5}응? 왜 그래?{/cps}"
    # 두 사람 모두 얼굴을 붉힘
    show nozomi uniform flustered at nozomi_right
    B "{cps=30}얘... 얘 뭐야...?{/cps}"
    show kokone uniform surprised at kokone_left
    A "{cps=24}저... 저도 잘 모르겠어요...{/cps}"
    M "{cps=27.5}아니... 둘이 왜 그러는데?{/cps}"
    show nozomi uniform shy at nozomi_right
    B "{cps=30}아무것도 아니야!!{/cps}"
    show kokone uniform surprised at kokone_left
    A "{cps=24}정말이지...{/cps}"
    # 두 사람이 서로를 바라보다가 웃음
    show kokone uniform happy at kokone_left
    A "{cps=24}후훗~ 고마워요. [player_given_name!q] 씨.{/cps}"
    show nozomi uniform happy at nozomi_right
    B "{cps=30}히히~ 나도 고마워!{/cps}"
    M "{cps=27.5}그래! 둘 다 생일 축하해!{/cps}"
    $ shop_inventory["necklace"] -= 1
    $ renpy.block_rollback()
    $ shop_inventory["ring"] -= 1
    $ renpy.block_rollback()
    if shop_owned("necklace") <= 0:
        $ del shop_inventory["necklace"]
        $ renpy.block_rollback()
    if shop_owned("ring") <= 0:
        $ del shop_inventory["ring"]
        $ renpy.block_rollback()
    $ v2_gain("A", 3)
    $ renpy.block_rollback()
    $ v2_gain("B", 3)
    $ renpy.block_rollback()
    return

label v2_birthday_missing_gifts:
    # 두 사람의 선물을 모두 준비하지 못한 경우
    M "{cps=27.5}사실 둘 다 선물을 준비하고 싶었는데...{/cps}"
    M "{cps=27.5}제대로 준비하지 못했어. 미안해.{/cps}"
    hide A_smiling
    hide v2_a
    show kokone uniform normal at kokone_left
    A "{cps=24}괜찮아요. 너무 부담가지지 마세요!{/cps}"
    show nozomi uniform happy at nozomi_right
    B "{cps=30}맞아! 생일 축하해줬잖아!{/cps}"
    M "{cps=27.5}고마워...{/cps}"
    return

label v2_pool:
    $ story_bgm("activity")
    # [수영장 공통] 워터파크 입구 배경
    # 배경 전환: waterpark_out
    $ story_clear_fx()
    scene bg waterpark_out
    with dissolve
    # 매미 소리
    # 밝고 신나는 여름 BGM
    $ v2_focus = v2_higher()
    "{cps=21}으아아... 덥다.{/cps}"
    "{cps=21}가만히 서있기만 해도 땀이 나는 날씨다.{/cps}"
    if v2_focus == "A":
        "{cps=21}오늘은 코코네와 함께 워터파크에 가기로 했다!{/cps}"
        call v2_pool_a
        $ v2_gain("A", 4)
        $ renpy.block_rollback()
    else:
        "{cps=21}오늘은 노조미와 함께 워터파크에 가기로 했다!{/cps}"
        call v2_pool_b
        $ v2_gain("B", 4)
        $ renpy.block_rollback()
    if inventory_is_equipped("swimsuit"):
        $ v2_gain(v2_focus, 2)
        $ renpy.block_rollback()
    $ story_clear_fx()
    return

label v2_pool_b:
    $ story_bgm("activity")
    # 워터파크 입구
    # 멀리서 노조미가 손을 흔들며 뛰어옴
    "{cps=21}저 멀리서 노조미가 손을 흔들며 뛰어온다. 운동할 때 쓰는 수영복에 가벼운 겉옷을 챙겨 입었다.{/cps}"
    # 노조미 수영복 이미지
    show nozomi swim smile at nozomi_center
    B "{cps=30}[aisuru_name_stretched(2)!q]~!!{/cps}"
    M "{cps=27.5}오! 노조미!{/cps}"
    show nozomi swim smile at nozomi_center
    B "{cps=30}미안! 오래 기다렸어?{/cps}"
    M "{cps=27.5}아니. 나도 방금 왔어.{/cps}"
    # 노조미가 밝게 웃음
    show nozomi swim happy at nozomi_center
    B "{cps=30}짜잔~! 학교 수영복인데, 이게 물놀이할 때도 제일 편하더라!{/cps}"
    M "{cps=27.5}응. 잘 어울리는데?{/cps}"
    # 노조미가 살짝 부끄러워하는 표정
    show nozomi swim shy at nozomi_center
    B "{cps=30}에...?{/cps}"
    show nozomi swim smile at nozomi_center
    B "{cps=30}에헤헤... 그럼 됐어!{/cps}"
    if inventory_is_equipped("swimsuit"):
        show nozomi swim smile at nozomi_center
        B "{cps=30}오오~ [player_given_name!q]도 새 수영복 샀어?{/cps}"
        M "{cps=27.5}응. 오늘을 위해 준비했지!{/cps}"
        show nozomi swim smile at nozomi_center
        B "{cps=30}이야~ 신경 좀 썼네? 잘 어울려!{/cps}"
    # 워터파크 내부 배경으로 전환
    # 배경 전환: waterpark_in
    $ story_clear_fx()
    scene bg waterpark_in
    with dissolve
    show nozomi swim happy at nozomi_center
    B "{cps=30}빨리빨리! 뭐부터 할까?!{/cps}"
    menu:
        "파도풀에서 놀자!":
            $ renpy.block_rollback()
            call v2_pool_b_wave
        "워터슬라이드를 타자!":
            $ renpy.block_rollback()
            call v2_pool_b_slide
    # 시간이 흐르는 연출
    # 워터파크 입구, 늦은 오후
    # 노조미 외출복
    $ story_clear_fx()
    scene bg waterpark_out
    with dissolve
    show nozomi summer smile at nozomi_center
    B "{cps=30}으아아~ 재밌었다!!{/cps}"
    M "{cps=27.5}그러게. 시간 진짜 빨리 가네.{/cps}"
    show nozomi summer happy at nozomi_center
    B "{cps=30}다음에 또 같이 오자!{/cps}"
    M "{cps=27.5}그래!{/cps}"
    # 노조미가 밝게 웃으며 손을 흔듦
    show nozomi summer happy at nozomi_center
    B "{cps=30}그럼 내일 봐! [player_given_name!q]!{/cps}"
    M "{cps=27.5}응! 조심해서 가!{/cps}"
    # 노조미가 떠남
    # 잔잔한 BGM
    "{cps=21}...{/cps}"
    "{cps=21}오늘 하루종일 노조미와 함께 웃었다.{/cps}"
    "{cps=21}어릴때부터 당연하게 여겨왔던 일인데...{/cps}"
    "{cps=21}언제부터 이렇게 달라진걸까?{/cps}"
    "{cps=21}아아...{/cps}"
    "{cps=21}이제는 알 것 같다.{/cps}"
    "{cps=21}나는 노조미를 좋아하고 있구나.{/cps}"
    # 천천히 암전
    # 배경 전환: black
    $ story_clear_fx()
    scene black
    with fade
    return

label v2_pool_b_wave:
    # 파도풀 배경
    # 배경 전환: wave_pool
    $ story_clear_fx()
    scene bg wave_pool
    with dissolve
    # 파도 소리
    show nozomi swim happy at nozomi_center
    B "{cps=30}우와아아!!{/cps}"
    M "{cps=27.5}이야~ 파도 엄청 크네!{/cps}"
    show nozomi swim happy at nozomi_center
    B "{cps=30}[player_given_name!q]! 저기 또 온다!!{/cps}"
    # 파도가 밀려오는 연출
    # 화면 흔들림
    M "{cps=40}으악!!{/cps}"
    show nozomi swim happy at nozomi_center
    B "{cps=30}푸하하하!!{/cps}"
    M "{cps=27.5}아니... 물을 얼마나 먹은거야!{/cps}"
    # 다시 파도가 밀려옴
    show nozomi swim worried at nozomi_center
    B "{cps=30}어... 잠깐만!{/cps}"
    # 노조미가 당황하는 표정
    M "{cps=27.5}응? 왜 그래?{/cps}"
    show nozomi swim flustered at nozomi_center
    B "{cps=20}아까 물을 너무 많이 먹었나 봐. 잠깐 쉬자!{/cps}"
    M "{cps=27.5}저쪽에 수건 있잖아. 물이랑 같이 가져다줄게.{/cps}"
    "{cps=21}노조미에게 물과 수건을 건넸다.{/cps}"
    show nozomi swim smile at nozomi_center
    B "{cps=30}고마워. 이제 괜찮아!{/cps}"
    M "{cps=27.5}다행이다. 잠깐 쉬었다 가자.{/cps}"
    # 노조미가 안도하며 미소 지음
    show nozomi swim smile at nozomi_center
    B "{cps=20}아... 너무 신나서 앞서 갔나 봐.{/cps}"
    show nozomi swim happy at nozomi_center
    B "{cps=30}히히...{/cps}"
    show nozomi swim happy at nozomi_center
    B "{cps=30}이번엔 저쪽에서 놀자!{/cps}"
    M "{cps=27.5}그래!{/cps}"
    $ v2_gain("B", 3)
    $ renpy.block_rollback()
    return

label v2_pool_b_slide:
    # 대형 워터슬라이드 배경
    # 배경 전환: water_slide
    $ story_clear_fx()
    scene bg water_slide
    with dissolve
    # 멀리서 들리는 사람들의 비명소리
    M "{cps=27.5}이거 타자!{/cps}"
    # 노조미가 슬라이드를 올려다봄
    show nozomi swim normal at nozomi_center
    B "{cps=20}어...{/cps}"
    M "{cps=27.5}왜? 무서워?{/cps}"
    show nozomi swim shy at nozomi_center
    B "{cps=30}ㅎ... 흥! 이 정도는 하나도 안무섭거든?!{/cps}"
    M "{cps=27.5}말은 그렇게 하면서 표정이 굳었는데?{/cps}"
    show nozomi swim annoyed at nozomi_center
    B "{cps=30}아니야!!{/cps}"
    # 슬라이드 출발 지점
    # 직원의 안내에 따라 2인용 튜브에 탑승
    "직원" "{cps=25}두 분 모두 손잡이를 잡아주세요.{/cps}"
    show nozomi swim worried at nozomi_center
    B "{cps=20}[player_given_name!q]...{/cps}"
    M "{cps=27.5}응?{/cps}"
    show nozomi swim worried at nozomi_center
    B "{cps=20}이거 생각보다 높은거 같은데...{/cps}"
    M "{cps=27.5}괜찮아!{/cps}"
    "직원" "{cps=25}출발하겠습니다!{/cps}"
    show nozomi swim surprised at nozomi_center
    B "{cps=30}아! 잠시만ㅇ...{/cps}{nw}"
    # 급격한 화면 이동
    # 물소리
    # 화면 흔들림
    show nozomi swim surprised at nozomi_center
    B "{cps=40}꺄아아아아악!!!!{/cps}"
    M "{cps=40}으아아아아!!{/cps}"
    # 튜브가 크게 흔들리는 연출
    show nozomi swim surprised at nozomi_center
    B "{cps=40}[aisuru_name_stretched(3)!q]!!{/cps}"
    M "{cps=40}괜찮아! 거의 다 왔어!!{/cps}"
    $ story_fx("splash")
    # 물에 도착하는 효과음
    show nozomi swim surprised at nozomi_center
    B "{cps=5}...{/cps}"
    M "{cps=27.5}노조미?{/cps}"
    # 노조미가 멍한 표정
    show nozomi swim shy at nozomi_center
    B "{cps=20}절대...{/cps}"
    show nozomi swim shy at nozomi_center
    B "{cps=20}다시는 안탈래...{/cps}"
    M "{cps=27.5}하하하... 미안.{/cps}"
    show nozomi swim annoyed at nozomi_center
    B "{cps=30}너도 엄청 소리 질렀잖아!!{/cps}"
    M "{cps=27.5}아니 그건...{/cps}"
    # 두 사람이 서로를 바라보다 웃음
    show nozomi swim smile at nozomi_center
    B "{cps=30}푸하하하!!{/cps}"
    M "{cps=27.5}하하하하!{/cps}"
    show nozomi swim happy at nozomi_center
    B "{cps=30}그래도 같이 타니까 재밌긴 했어!{/cps}"
    M "{cps=27.5}그럼 한번 더?{/cps}"
    show nozomi swim annoyed at nozomi_center
    B "{cps=40}절대 싫어!!{/cps}"
    $ v2_gain("B", 3)
    $ renpy.block_rollback()
    return

label v2_pool_a:
    $ story_bgm("activity")
    # 워터파크 입구
    # 수영복 위에 가디건을 걸친 코코네 등장
    show kokone swimsuit happy at kokone_left
    A "{cps=24}[player_given_name!q] 씨~!{/cps}"
    M "{cps=27.5}오! 코코네!{/cps}"
    show kokone swimsuit happy at kokone_left
    A "{cps=24}오래 기다리셨나요?{/cps}"
    M "{cps=27.5}아니! 방금 왔어.{/cps}"
    # 코코네가 살짝 부끄러워하는 표정
    show kokone swimsuit normal at kokone_left
    A "{cps=24}그... [player_given_name!q] 씨.{/cps}"
    M "{cps=27.5}응?{/cps}"
    show kokone swimsuit normal at kokone_left
    A "{cps=24}오늘 수영복은... 어떤가요?{/cps}"
    M "{cps=27.5}응! 예쁘네. 잘 어울려!{/cps}"
    # 코코네가 얼굴을 붉힘
    show kokone swimsuit normal at kokone_left
    A "{cps=24}아...{/cps}"
    show kokone swimsuit happy at kokone_left
    A "{cps=24}후훗~ 다행이네요.{/cps}"
    if inventory_is_equipped("swimsuit"):
        show kokone swimsuit happy at kokone_left
        A "{cps=24}[player_given_name!q] 씨도 새 수영복을 준비하셨군요!{/cps}"
        M "{cps=27.5}응! 이런 날을 위해서 준비했지.{/cps}"
        show kokone swimsuit normal at kokone_left
        A "{cps=24}후훗~ 잘 어울리세요!{/cps}"
    # 워터파크 내부 배경
    # 배경 전환: waterpark_in
    $ story_clear_fx()
    scene bg waterpark_in
    with dissolve
    show kokone swimsuit happy at kokone_left
    A "{cps=24}우와~ 사람이 정말 많네요!{/cps}"
    M "{cps=27.5}그러게. 뭐부터 할까?{/cps}"
    menu:
        "파도풀에서 놀자!":
            $ renpy.block_rollback()
            call v2_pool_a_wave
        "워터슬라이드를 타자!":
            $ renpy.block_rollback()
            call v2_pool_a_slide
    # 시간이 흐르는 연출
    # 워터파크 입구
    # 늦은 오후 배경
    $ story_clear_fx()
    scene bg waterpark_out
    with dissolve
    show kokone swimsuit happy at kokone_left
    A "{cps=24}오늘 정말 즐거웠어요!{/cps}"
    M "{cps=27.5}나도!{/cps}"
    show kokone swimsuit normal at kokone_left
    A "{cps=24}시간이 이렇게 빨리 지나갈 줄은 몰랐네요...{/cps}"
    M "{cps=27.5}다음에 또 같이 오자!{/cps}"
    # 코코네가 미소 짓는 표정
    show kokone swimsuit happy at kokone_left
    A "{cps=24}네! 꼭이요!{/cps}"
    show kokone swimsuit happy at kokone_left
    A "{cps=24}그럼 내일 봬요. [player_given_name!q] 씨!{/cps}"
    M "{cps=27.5}응! 조심해서 가!{/cps}"
    # 코코네가 손을 흔들며 떠남
    hide kokone
    "{cps=21}오늘 하루도 정말 즐거웠다.{/cps}"
    "{cps=21}크리스마스까지 이런 추억을 얼마나 더 만들 수 있을까?{/cps}"
    # 천천히 암전
    # 배경 전환: black
    $ story_clear_fx()
    scene black
    with fade
    return

label v2_pool_a_wave:
    # 파도풀 배경
    # 배경 전환: wave_pool
    $ story_clear_fx()
    scene bg wave_pool
    with dissolve
    # 파도 소리
    show kokone swimsuit happy at kokone_left
    A "{cps=24}와아~ 정말 시원하네요!{/cps}"
    M "{cps=27.5}코코네! 저기 파도 온다!{/cps}"
    show kokone swimsuit surprise at kokone_left
    A "{cps=24}어머!{/cps}"
    # 파도가 밀려옴
    show kokone swimsuit surprise at kokone_left
    A "{cps=30}꺄아아!!{/cps}"
    M "{cps=27.5}하하하! 괜찮아?{/cps}"
    show kokone swimsuit happy at kokone_left
    A "{cps=24}네! 생각보다 재밌네요!{/cps}"
    # 잠시 물놀이
    # 커다란 파도가 밀려옴
    show kokone swimsuit surprise at kokone_left
    A "{cps=24}어...?{/cps}"
    # 화면 흔들림
    $ story_stop(fade=0.2)
    # BGM 중단
    M "{cps=40}코코네?!{/cps}"
    $ story_fx("splash")
    hide kokone
    "{cps=21}코코네가 균형을 잃고 물에 빠졌다!{/cps}"
    M "{cps=40}코코네!!!{/cps}"
    if muscle >= 40:
        # 센토가 안전요원의 구조를 도움
        # 구조 후 안전한 장소로 이동
        $ v2_gain("A", 2)
        $ renpy.block_rollback()
        "{cps=21}안전요원이 코코네를 구조했다. 나는 직원의 안내에 따라 필요한 물품을 가져왔다.{/cps}"
        "{cps=21}잠시 후 의료진이 상태를 확인했다.{/cps}"
        M "{cps=27.5}코코네! 괜찮아?{/cps}"
        show kokone swimsuit normal at kokone_left
        A "{cps=24}네... 놀라게 해서 죄송해요.{/cps}"
        M "{cps=27.5}하아... 정말 다행이다.{/cps}"
    else:
        # 안전요원이 코코네를 구조함
        # 응급처치 및 상태 확인
        # 시간이 흐르는 연출
        "{cps=21}다행히 안전요원분이 곧바로 코코네를 구해주셨다.{/cps}"
        M "{cps=27.5}코코네... 괜찮아?{/cps}"
    $ story_bgm("warm")
    # 워터파크 의무실 배경
    # 배경 전환: heal_room
    $ story_clear_fx()
    scene bg heal_room
    with dissolve
    # 코코네가 미안해하는 표정
    show kokone swimsuit normal at kokone_left
    A "{cps=24}죄송해요... 즐겁게 놀러왔는데...{/cps}"
    M "{cps=27.5}아니야! 그런게 뭐가 중요해!{/cps}"
    M "{cps=27.5}네가 무사한게 중요하지.{/cps}"
    # 코코네가 놀라는 표정
    show kokone swimsuit surprise at kokone_left
    A "{cps=24}...{/cps}"
    if muscle >= 40:
        show kokone swimsuit normal at kokone_left
        A "{cps=24}[player_given_name!q] 씨도 저를 도와주셨다고 들었어요.{/cps}"
        A "{cps=24}정말 고마워요...{/cps}"
    else:
        show kokone swimsuit normal at kokone_left
        A "{cps=24}[player_given_name!q] 씨가 바로 도움을 요청해주셨군요...{/cps}"
        A "{cps=24}정말 고마워요.{/cps}"
    M "{cps=27.5}다행이야... 정말로.{/cps}"
    # 코코네가 안도하며 미소 지음
    show kokone swimsuit happy at kokone_left
    A "{cps=24}[player_given_name!q] 씨 덕분에 안심이 되네요.{/cps}"
    # 이후 물놀이를 종료하고 휴식
    # 의료진의 확인 후 귀가
    $ v2_gain("A", 3)
    $ renpy.block_rollback()
    return

label v2_pool_a_slide:
    # 워터슬라이드 배경
    # 배경 전환: water_slide
    $ story_clear_fx()
    scene bg water_slide
    with dissolve
    M "{cps=27.5}코코네! 저거 타볼래?{/cps}"
    # 코코네가 슬라이드를 올려다봄
    show kokone swimsuit surprise at kokone_left
    A "{cps=24}어머... 생각보다 높네요.{/cps}"
    M "{cps=27.5}무서우면 다른거 타도 돼!{/cps}"
    show kokone swimsuit normal at kokone_left
    A "{cps=24}아니에요!{/cps}"
    show kokone swimsuit happy at kokone_left
    A "{cps=24}이 정도는 괜찮답니다!{/cps}"
    # 코코네가 자신만만한 표정
    M "{cps=27.5}오오~ 그럼 가자!{/cps}"
    # 슬라이드 탑승 장소
    # 가디건과 소지품을 보관함
    # 수영복 차림의 코코네 등장
    # 직원의 안내에 따라 2인용 튜브에 탑승
    "직원" "{cps=25}출발하겠습니다!{/cps}"
    show kokone swimsuit normal at kokone_left
    A "{cps=24}네!{/cps}"
    # 급격한 화면 이동
    # 물소리 및 화면 흔들림(이때 가디건 벗겨짐)
    show kokone swimsuit surprise at kokone_left
    A "{cps=40}꺄아아아아악!!{/cps}"
    M "{cps=40}으아아아아!!{/cps}"
    # 슬라이드 종료
    $ story_fx("splash")
    # 물에 도착하는 효과음
    show kokone swimsuit normal at kokone_left
    A "{cps=20}하아... 하아...{/cps}"
    M "{cps=27.5}코코네! 괜찮아?{/cps}"
    show kokone swimsuit normal at kokone_left
    A "{cps=24}네...{/cps}"
    # 잠시 정적
    show kokone swimsuit surprise at kokone_left
    A "{cps=24}어... 어어어어!!{/cps}"
    # 엄청 부끄러워함. 가디건 없어짐
    M "{cps=27.5}응?{/cps}"
    show kokone swimsuit surprise at kokone_left
    A "{cps=24}와... 재밌어요!{/cps}"
    M "{cps=27.5}중간에 막 소리치던데?{/cps}"
    # 웃으며 부끄러워함.
    show kokone swimsuit normal at kokone_left
    A "{cps=24}정말요?? 부끄럽네요 히히{/cps}"
    # 코코네가 밝게 웃음
    show kokone swimsuit happy at kokone_left
    A "{cps=24}생각보다 정말 재밌네요!{/cps}"
    M "{cps=27.5}그치?!{/cps}"
    show kokone swimsuit normal at kokone_left
    A "{cps=24}처음에는 조금 무서웠는데...{/cps}"
    show kokone swimsuit happy at kokone_left
    A "{cps=24}같이 타니까 즐거웠어요!{/cps}"
    M "{cps=27.5}그럼 한번 더 탈까?{/cps}"
    show kokone swimsuit happy at kokone_left
    A "{cps=24}네!{/cps}"
    "{cps=21}...{/cps}"
    "{cps=21}방금 그렇게 소리를 질렀는데도?{/cps}"
    "{cps=21}코코네도 의외로 이런걸 좋아하는구나...{/cps}"
    $ v2_gain("A", 3)
    $ renpy.block_rollback()
    return
