label v2_c31:
    $ story_bgm("night")
    # [C31 공통] 코코네의 전화와 노조미의 문자
    # 센토의 방, 밤
    # 배경 전환: M_house_night
    $ story_clear_fx()
    scene bg M_house_night
    with dissolve
    # 잔잔한 일상 BGM
    "{cps=21}학예제가 끝나고 어느덧 겨울이 성큼 다가왔다.{/cps}"
    "{cps=21}창문 너머로 보이는 나무에는 이제 몇 장의 잎사귀만이 쓸쓸히 매달려 있다.{/cps}"
    M "{cps=27.5}으으... 춥다 추워...{/cps}"
    # 센토가 침대에 누움
    M "{cps=27.5}아이. 내일 날씨는 어때?{/cps}"
    AI "{cps=33.5}내일은 오늘보다 기온이 낮을 예정입니다. 외출 시 따뜻한 옷을 착용하시기 바랍니다.{/cps}"
    M "{cps=27.5}그래... 고마워.{/cps}"
    $ story_fx("phone", "story_phone")
    # 휴대전화 진동
    # 코코네의 전화 수신 화면
    M "{cps=27.5}응?{/cps}"
    M "{cps=27.5}엇!! 코코네잖아?!{/cps}"
    $ story_fx("message")
    # 문자 알림음
    # 노조미의 문자 수신 화면
    B "{cps=30}[player_given_name!q]~ 아직 안 자지?!{/cps}"
    M "{cps=27.5}아니... 하필 지금?!{/cps}"
    AI "{cps=33.5}두 사람으로부터 동시에 연락이 도착했습니다.{/cps}"
    M "{cps=27.5}나도 알아!!{/cps}"
    "{cps=21}으으... 어떡하지?{/cps}"
    menu:
        "코코네의 전화를 받는다.":
            $ renpy.block_rollback()
            $ v2_gain("A", 3)
            $ renpy.block_rollback()
            call v2_c31_a
        "노조미의 문자에 답장한다.":
            $ renpy.block_rollback()
            $ v2_gain("B", 3)
            $ renpy.block_rollback()
            call v2_c31_b
    $ story_stop("story_phone", 0.1)
    $ story_clear_fx()
    return

label v2_c31_a:
    $ story_stop("story_phone", 0.1)
    # [C31-A] 코코네와 전화
    # 전화 연결음
    M "{cps=27.5}여... 여보세요?{/cps}"
    A "{cps=24}[player_given_name!q] 씨~? 아직 안 주무셨나요?{/cps}"
    M "{cps=27.5}응! 아직 안 잤어.{/cps}"
    A "{cps=24}후훗~ 다행이네요.{/cps}"
    A "{cps=24}혹시 방해한 건 아닌가 싶어서요.{/cps}"
    M "{cps=27.5}아니야! 괜찮아!{/cps}"
    A "{cps=24}그냥... 오늘따라 [player_given_name!q] 씨와 이야기하고 싶었거든요.{/cps}"
    M "{cps=27.5}...!!!{/cps}"
    "{cps=21}뭐... 뭐라고?!{/cps}"
    "{cps=21}이럴 때는 뭐라고 대답해야 하지?!{/cps}"
    # AI가 화면에 추천 답변을 표시
    AI "{cps=33.5}추천 답변을 표시합니다.{/cps}"
    # 추천 답변 UI
    M "{cps=27.5}나도 네 목소리를 들으니까 하루의 피로가 사라지는 것 같아.{/cps}"
    A "{cps=24}...!{/cps}"
    A "{cps=24}[aisuru_name_stutter()!q]... [player_given_name!q] 씨도 참...{/cps}"
    A "{cps=24}후훗~ 그렇게 말씀해주시니 기쁘네요.{/cps}"
    "{cps=21}오오... 효과가 상당한데?!{/cps}"
    # 시간이 흐르는 연출
    A "{cps=24}어머! 벌써 시간이 이렇게 됐네요.{/cps}"
    M "{cps=27.5}그러게. 시간이 참 빠르다.{/cps}"
    A "{cps=24}그럼 좋은 꿈 꾸세요, [player_given_name!q] 씨.{/cps}"
    M "{cps=27.5}응! 코코네도 잘 자!{/cps}"
    # 전화 종료음
    "{cps=21}통화가 끝났음에도 한동안 휴대전화를 내려놓지 못했다.{/cps}"
    M "{cps=27.5}아이! 오늘도 고마워!{/cps}"
    AI "{cps=33.5}도움이 되었다니 다행입니다.{/cps}"
    # 노조미의 읽지 않은 문자 표시
    M "{cps=27.5}아 맞다! 노조미한테도 답장해야지.{/cps}"
    AI "{cps=33.5}답장을 작성해 드릴까요?{/cps}"
    M "{cps=27.5}응. 적당히 보내줘.{/cps}"
    $ story_fx("message")
    # 문자 전송음 / AI가 작성한 발신 메시지 표시
    M "{cps=27.5}[[자동 발신] 나도 너랑 이야기하면 하루의 피로가 사라지는 것 같아.{/cps}"
    if aisuru_score() < 20:
        "{cps=21}이번 한 번쯤은 괜찮겠지?{/cps}"
    else:
        "{cps=21}역시 편리하다니까~{/cps}"
    $ story_clear_fx()
    return

label v2_c31_b:
    $ story_stop("story_phone", 0.1)
    # [C31-B] 노조미와 문자
    # 문자 대화 화면
    M "{cps=27.5}코코네한테는 조금 있다가 전화해야겠다.{/cps}"
    M "{cps=27.5}뭐야? 이 시간에 웬일이야?{/cps}"
    B "{cps=30}왜~ 연락하면 안돼?!{/cps}"
    M "{cps=27.5}아니 그런건 아니고ㅋㅋㅋ{/cps}"
    B "{cps=30}그냥 심심해서~{/cps}"
    B "{cps=30}그리고 오늘따라 네 생각도 좀 나고!{/cps}"
    M "{cps=27.5}...{/cps}"
    "{cps=21}요즘 노조미는 가끔씩 이런 말을 아무렇지도 않게 한다.{/cps}"
    "{cps=21}정작 나는 어떻게 반응해야 할지 모르겠는데 말이다...{/cps}"
    AI "{cps=33.5}추천 답변을 표시합니다.{/cps}"
    M "{cps=27.5}나도 너랑 이야기하니까 하루의 피로가 사라지는 것 같아.{/cps}"
    # 상대방 입력 중 표시
    # 2초 정도 정적
    B "{cps=30}?????{/cps}"
    B "{cps=30}뭐야뭐야뭐야?!{/cps}"
    B "{cps=30}오늘 왜 이렇게 말을 예쁘게 해?!{/cps}"
    M "{cps=27.5}뭐~ 가끔은 그럴 수도 있지!{/cps}"
    B "{cps=30}히히~{/cps}"
    B "{cps=30}내일 학교에서 봐!!{/cps}"
    M "{cps=27.5}그래~ 잘 자!{/cps}"
    B "{cps=30}너도 잘 자!!{/cps}"
    # 문자 화면 종료
    if aisuru_score() < 20:
        M "{cps=27.5}이번에는 도움을 좀 받았네.{/cps}"
    else:
        M "{cps=27.5}이야아~ 아이 덕분에 편하네.{/cps}"
    AI "{cps=33.5}긍정적인 반응이 확인되었습니다.{/cps}"
    M "{cps=27.5}아 맞다. 코코네한테도 연락해야 하는데...{/cps}"
    AI "{cps=33.5}부재중 전화에 대한 답장을 작성해 드릴까요?{/cps}"
    M "{cps=27.5}응! 부탁해.{/cps}"
    $ story_fx("message")
    # 문자 전송음 / AI가 작성한 발신 메시지 표시
    M "{cps=27.5}[[자동 발신] 나도 네 목소리를 들으면 하루의 피로가 사라지는 것 같아.{/cps}"
    "{cps=21}두 사람 모두 기분 좋게 하루를 마무리했겠지?{/cps}"
    "{cps=21}편리한 세상이다.{/cps}"
    $ story_clear_fx()
    return

label v2_a19:
    $ story_bgm("reflection")
    # [A19 공통]
    # 방과 후 학교 복도
    # 배경 전환: smp_hallway23_evening1
    $ story_clear_fx()
    scene bg smp_hallway23_evening1
    with dissolve
    # 교무실에서 나오는 코코네
    "선생님" "{cps=25}그럼 이번에도 마시로 학생만 믿고 있을게!{/cps}"
    hide A_smiling
    hide v2_a
    show kokone uniform normal at kokone_left
    A "{cps=24}네! 열심히 하겠습니다.{/cps}"
    # 교무실 문 닫히는 소리
    $ story_fx("door")
    show kokone uniform normal at kokone_left
    A "{cps=20}하아...{/cps}"
    M "{cps=27.5}코코네?{/cps}"
    show kokone uniform normal at kokone_left
    A "{cps=24}앗! [player_given_name!q] 씨!{/cps}"
    M "{cps=27.5}무슨 일이야?{/cps}"
    show kokone uniform normal at kokone_left
    A "{cps=24}이번 학교 행사에서도 대표를 맡아달라고 하시네요.{/cps}"
    M "{cps=27.5}오오~ 역시 코코네!{/cps}"
    show kokone uniform happy at kokone_left
    A "{cps=24}후훗... 그러게요.{/cps}"
    # 코코네가 힘없이 웃음
    M "{cps=27.5}별로 기뻐보이지는 않는데...?{/cps}"
    show kokone uniform happy at kokone_left
    A "{cps=24}사실은...{/cps}"
    show kokone uniform happy at kokone_left
    A "{cps=24}이번에는 조금 쉬고 싶었거든요.{/cps}"
    show kokone uniform happy at kokone_left
    A "{cps=24}그런데 다들 저를 믿고 계신다고 하시니까...{/cps}"
    show kokone uniform happy at kokone_left
    A "{cps=24}차마 거절하지 못하겠더라고요.{/cps}"
    # AI 추천 답변 표시
    menu:
        "네가 원하는 게 중요하다고 생각해.":
            $ renpy.block_rollback()
            $ v2_gain("A", 3)
            $ renpy.block_rollback()
            if aisuru_score() < 20:
                M "{cps=27.5}쉬고 싶으면 쉬어도 되잖아. 네가 원하는 게 중요하지.{/cps}"
                show kokone uniform happy at kokone_left
                A "{cps=24}...후훗. 조금 더 생각해 볼게요.{/cps}"
                M "{cps=27.5}응! 너무 무리하지 마!{/cps}"
            else:
                M "{cps=27.5}타인의 기대보다 자신의 의사를 우선하는 것이 중요하다고 생각해.{/cps}"
                show kokone uniform happy at kokone_left
                A "{cps=24}네...?{/cps}"
                M "{cps=27.5}지속적으로 타인의 기대를 충족하려는 행동은 심리적인 부담으로 이어질 수 있으니까.{/cps}"
                M "{cps=27.5}코코네 자신의 행복을 우선했으면 좋겠어.{/cps}"
                show kokone uniform happy at kokone_left
                A "{cps=24}...{/cps}"
                show kokone uniform happy at kokone_left
                A "{cps=24}후훗~ 맞는 말씀이네요.{/cps}"
                show kokone uniform happy at kokone_left
                A "{cps=24}그렇게 말씀해주셔서 감사해요.{/cps}"
                M "{cps=27.5}그럼~ 당연하지!{/cps}"
                show kokone uniform happy at kokone_left
                A "{cps=24}그런데 [player_given_name!q] 씨...{/cps}"
                M "{cps=27.5}응?{/cps}"
                show kokone uniform happy at kokone_left
                A "{cps=24}오늘따라 말씀하시는게 조금 딱딱하시네요?{/cps}"
                M "{cps=27.5}으엑? 그래?{/cps}"
                show kokone uniform happy at kokone_left
                A "{cps=24}후훗~ 그냥 기분 탓인가 봐요.{/cps}"
                # 코코네가 미소 지음
                show kokone uniform happy at kokone_left
                A "{cps=24}아무튼 조금 더 생각해 볼게요!{/cps}"
                M "{cps=27.5}응! 너무 무리하지 마!{/cps}"
                "{cps=21}내 말투가 딱딱하다고...?{/cps}"
                "{cps=21}뭐... 별일 아니겠지.{/cps}"
        "짧게 인사하고 자리를 떠난다":
            $ renpy.block_rollback()
            M "{cps=27.5}그렇구나... 많이 힘들겠다.{/cps}"
            M "{cps=27.5}그래도 너무 무리하지는 마!{/cps}"
            show kokone uniform happy at kokone_left
            A "{cps=24}네... 감사합니다.{/cps}"
            # 센토가 자리를 떠남
    $ story_clear_fx()
    return

label v2_b19:
    $ story_bgm("memory")
    # [B19 공통]
    # 늦은 오후의 하굣길
    # 배경 전환: go_home
    $ story_clear_fx()
    scene bg go_home
    with dissolve
    # 두 사람의 발걸음 소리
    show nozomi uniform smile at nozomi_center
    B "{cps=30}있잖아~ [player_given_name!q].{/cps}"
    M "{cps=27.5}응?{/cps}"
    show nozomi uniform normal at nozomi_center
    B "{cps=30}우리가 알고 지낸지 얼마나 됐지?{/cps}"
    M "{cps=27.5}글쎄... 엄청 오래됐지?{/cps}"
    show nozomi uniform smile at nozomi_center
    B "{cps=30}뭐야~ 그게 뭐야!{/cps}"
    show nozomi uniform tease at nozomi_center
    B "{cps=30}몇 년인지 정확히 기억도 못해?!{/cps}"
    M "{cps=27.5}아하하하...{/cps}"
    # 노조미가 볼을 부풀림
    show nozomi uniform annoyed at nozomi_center
    B "{cps=30}흥!{/cps}"
    # 잠시 정적
    show nozomi uniform worried at nozomi_center
    B "{cps=30}근데 가끔 그런 생각이 들어.{/cps}"
    M "{cps=27.5}무슨 생각?{/cps}"
    show nozomi uniform sad at nozomi_center
    B "{cps=30}너한테 나는 그냥 항상 옆에 있는 사람인가 싶어서.{/cps}"
    M "{cps=27.5}응...?{/cps}"
    show nozomi uniform sad at nozomi_center
    B "{cps=30}오랫동안 알고 지냈으니까...{/cps}"
    show nozomi uniform sad at nozomi_center
    B "{cps=30}내가 옆에 있는게 너무 당연해진 건 아닐까?{/cps}"
    # 노조미가 시선을 내림
    # AI 추천 답변 표시
    menu:
        "우리 관계를 당연하게 생각하지 않을게.":
            $ renpy.block_rollback()
            $ v2_gain("B", 3)
            $ renpy.block_rollback()
            if aisuru_score() < 20:
                M "{cps=27.5}당연하게 생각한 적도 있었던 것 같아. 미안. 앞으로는 더 신경 쓸게.{/cps}"
                show nozomi uniform smile at nozomi_center
                B "{cps=30}...히히. 고마워.{/cps}"
            else:
                M "{cps=27.5}오랜 관계일수록 서로의 소중함을 잊지 않는 것이 중요해.{/cps}"
                show nozomi uniform question at nozomi_center
                B "{cps=30}...응?{/cps}"
                M "{cps=27.5}앞으로도 우리의 관계를 당연하게 여기지 않고 지속적으로 노력할게.{/cps}"
                show nozomi uniform question at nozomi_center
                B "{cps=30}...{/cps}"
                show nozomi uniform happy at nozomi_center
                B "{cps=30}푸흡!!{/cps}"
                M "{cps=27.5}뭐... 뭐야?!{/cps}"
                show nozomi uniform happy at nozomi_center
                B "{cps=30}푸하하하하!! 너 무슨 교과서 읽어?!{/cps}"
                M "{cps=27.5}아니거든?!{/cps}"
                show nozomi uniform tease at nozomi_center
                B "{cps=30}지속적으로 노력하겠습니다~{/cps}"
                show nozomi uniform smile at nozomi_center
                B "{cps=30}아하하하하!!{/cps}"
                M "{cps=27.5}아 진짜!!{/cps}"
                # 노조미가 웃음을 멈추고 센토를 바라봄
                show nozomi uniform smile at nozomi_center
                B "{cps=30}그래도... 고마워.{/cps}"
                show nozomi uniform smile at nozomi_center
                B "{cps=20}그렇게 생각해줘서.{/cps}"
                M "{cps=27.5}응...{/cps}"
                # 노조미가 다시 앞을 바라봄
                show nozomi uniform sad at nozomi_center
                B "{cps=20}근데 진짜 이상하네...{/cps}"
                M "{cps=27.5}뭐가?{/cps}"
                show nozomi uniform smile at nozomi_center
                B "{cps=30}아무것도 아니야~!{/cps}"
                "{cps=21}이상하다니...{/cps}"
                "{cps=21}그렇게 이상한 말을 했나?{/cps}"
        "짧게 인사하고 자리를 떠난다":
            $ renpy.block_rollback()
            M "{cps=27.5}에이~ 별생각을 다하네.{/cps}"
            M "{cps=27.5}그럼 내일 봐!{/cps}"
            show nozomi uniform sad at nozomi_center
            B "{cps=30}아... 응! 내일 봐.{/cps}"
            # 노조미가 힘없이 손을 흔듦
    $ story_clear_fx()
    return

label v2_c21:
    $ story_bgm("anxiety")
    # [C21 공통]
    # 점심시간 교실
    # 배경 전환: bright_classroom
    $ story_clear_fx()
    scene bg bright_classroom
    with dissolve
    # 코코네와 노조미가 대화 중
    show nozomi uniform smile at nozomi_right
    B "{cps=30}어! [aisuru_name_with('다', '이다')!q]!{/cps}"
    M "{cps=27.5}응? 둘이 무슨 이야기 하고 있었어?{/cps}"
    hide A_smiling
    hide v2_a
    show kokone uniform happy at kokone_left
    A "{cps=24}후훗~ 별 이야기는 아니에요.{/cps}"
    show nozomi uniform smile at nozomi_right
    B "{cps=30}너 요즘 말을 엄청 예쁘게 하잖아?{/cps}"
    M "{cps=27.5}으엑? 내가?{/cps}"
    show nozomi uniform normal at nozomi_right
    B "{cps=30}저번에도 막... 뭐였더라?{/cps}"
    show nozomi uniform tease at nozomi_right
    B "{cps=30}너랑 이야기하면 하루의 피로가 사라지는 것 같다고!{/cps}"
    show kokone uniform happy at kokone_left
    A "{cps=24}...네?{/cps}"
    show nozomi uniform normal at nozomi_right
    B "{cps=30}응?{/cps}"
    show kokone uniform happy at kokone_left
    A "{cps=24}[player_given_name!q] 씨께서 저에게도 그렇게 말씀하셨는데...{/cps}"
    M "{cps=27.5}...{/cps}"
    $ story_stop(fade=0.2)
    pause 0.8
    $ story_bgm("tension", 0.2)
    # BGM 중단
    # 1.5초 정적
    "{cps=21}아.{/cps}"
    "{cps=21}망했다.{/cps}"
    show nozomi uniform annoyed at nozomi_right
    B "{cps=30}뭐야? 둘한테 똑같은 말을 한거야?{/cps}"
    show kokone uniform happy at kokone_left
    A "{cps=24}[player_given_name!q] 씨...?{/cps}"
    M "{cps=27.5}아... 아니! 그게 아니라...{/cps}"
    "{cps=21}으아아아!! 어떡하지?!{/cps}"
    menu:
        "코코네에게 먼저 설명한다.":
            $ renpy.block_rollback()
            $ v2_gain("A", 3)
            $ renpy.block_rollback()
            call v2_c21_a
        "노조미에게 먼저 설명한다.":
            $ renpy.block_rollback()
            $ v2_gain("B", 3)
            $ renpy.block_rollback()
            call v2_c21_b
    $ story_clear_fx()
    return

label v2_c21_a:
    M "{cps=27.5}코코네! 정말 그렇게 생각해서 한 말이야!{/cps}"
    hide A_smiling
    hide v2_a
    show kokone uniform normal at kokone_left
    A "{cps=24}...{/cps}"
    M "{cps=27.5}그냥 표현이 우연히 겹친 것 뿐이라고 해야하나...{/cps}"
    show kokone uniform normal at kokone_left
    A "{cps=24}아아... 그러시군요.{/cps}"
    # 코코네가 어색하게 웃음
    show kokone uniform happy at kokone_left
    A "{cps=24}후훗~ 제가 괜한 오해를 했네요.{/cps}"
    show nozomi uniform normal at nozomi_right
    B "{cps=30}흐음... 그래?{/cps}"
    # 노조미가 의심스러운 표정
    show nozomi uniform sad at nozomi_right
    B "{cps=30}뭐... 알았어.{/cps}"
    hide nozomi
    # 노조미가 자리를 떠남
    show kokone uniform happy at kokone_left
    A "{cps=24}저는 괜찮으니까 너무 신경쓰지 마세요.{/cps}"
    M "{cps=27.5}으응... 미안해.{/cps}"
    # 코코네가 자리를 떠남
    "{cps=21}어찌저찌 상황은 해결된 것 같다.{/cps}"
    "{cps=21}그런데...{/cps}"
    "{cps=21}코코네의 마지막 웃음이 어딘가 어색했다.{/cps}"
    $ story_clear_fx()
    return

label v2_c21_b:
    M "{cps=27.5}아니 노조미! 너랑 이야기하면 기분 좋아지는건 진짜잖아!{/cps}"
    show nozomi uniform annoyed at nozomi_right
    B "{cps=30}그럼 마시로 상한테도 똑같이 말한건 뭔데?{/cps}"
    M "{cps=27.5}그건... 으음...{/cps}"
    M "{cps=27.5}그냥 우연히 말이 겹친거야!{/cps}"
    show nozomi uniform sad at nozomi_right
    B "{cps=30}...{/cps}"
    show nozomi uniform smile at nozomi_right
    B "{cps=30}뭐~ 그렇다면야.{/cps}"
    hide A_smiling
    hide v2_a
    show kokone uniform normal at kokone_left
    A "{cps=24}아... 저는 잠시 교무실에 다녀올게요.{/cps}"
    M "{cps=27.5}응? 아... 응!{/cps}"
    # 코코네가 자리를 떠남
    show nozomi uniform sad at nozomi_right
    B "{cps=30}[player_given_name!q].{/cps}"
    M "{cps=27.5}응?{/cps}"
    show nozomi uniform sad at nozomi_right
    B "{cps=30}다음부터는 그냥 평소처럼 말해도 돼.{/cps}"
    M "{cps=27.5}뭐?{/cps}"
    show nozomi uniform smile at nozomi_right
    B "{cps=30}그냥 그렇다고~{/cps}"
    # 노조미가 애써 웃음
    show nozomi uniform worried at nozomi_right
    B "{cps=30}나도 갈게! 이따 봐!{/cps}"
    hide nozomi
    "{cps=21}노조미의 뒷모습을 바라본다.{/cps}"
    "{cps=21}평소처럼 말하라니...{/cps}"
    "{cps=21}좋은 말을 해주면 좋아하는게 당연한 것 아닌가?{/cps}"
    $ story_clear_fx()
    return

label v2_c26:
    $ story_stop(fade=0.2)
    # [C26 공통]
    # 아침 등굣길
    # 배경 전환: go_to_school
    $ story_clear_fx()
    scene bg go_to_school
    with dissolve
    # 겨울바람 소리
    M "{cps=27.5}으으으... 진짜 춥네!!{/cps}"
    M "{cps=27.5}아이. 오늘 일정 좀 알려줘.{/cps}"
    # 2초 정적
    M "{cps=27.5}...응?{/cps}"
    M "{cps=27.5}아이?{/cps}"
    # AI 연결 오류음
    # 연결 오류 화면
    $ story_bgm("tension", 0.2)
    "시스템" "{cps=25}서버에 연결할 수 없습니다.{/cps}"
    if aisuru_score() < 20:
        M "{cps=27.5}아, 오늘은 안 되는 건가? 뭐... 나중에 다시 물어보면 되겠지.{/cps}"
    elif aisuru_score() < 35:
        M "{cps=27.5}하필 지금? ...이번에는 내가 직접 생각해 봐야겠네.{/cps}"
    elif aisuru_score() < 47:
        M "{cps=27.5}...잠깐만. 그럼 뭐라고 답해야 하지?{/cps}"
        "{cps=21}다시 연결 버튼을 눌렀다. 달라지는 것은 없었다.{/cps}"
    else:
        M "{cps=27.5}아이? ...아이. 대답 좀 해 봐.{/cps}"
        "{cps=21}화면에서 눈을 떼기가 어려웠다.{/cps}"
    hide A_smiling
    hide v2_a
    show kokone uniform normal at kokone_left
    A "{cps=24}[player_given_name!q] 씨~!{/cps}"
    show nozomi uniform smile at nozomi_right
    B "{cps=30}어이~ [player_given_name!q]!!{/cps}"
    # 두 히로인 등장
    M "{cps=27.5}아... 좋은 아침!{/cps}"
    show kokone uniform normal at kokone_left
    A "{cps=24}좋은 아침이에요!{/cps}"
    show nozomi uniform worried at nozomi_right
    B "{cps=30}뭐야? 아침부터 표정이 왜 그래?{/cps}"
    M "{cps=27.5}아니야! 아무것도 아니야!{/cps}"
    menu:
        "코코네와 함께 등교한다.":
            $ renpy.block_rollback()
            $ v2_gain("A", 3)
            $ renpy.block_rollback()
            call v2_c26_a
        "노조미와 함께 등교한다.":
            $ renpy.block_rollback()
            $ v2_gain("B", 3)
            $ renpy.block_rollback()
            call v2_c26_b
    $ story_clear_fx()
    return

label v2_c26_a:
    # 코코네와 단둘이 걷는 등굣길
    hide A_smiling
    hide v2_a
    show kokone uniform normal at kokone_left
    A "{cps=24}요즘 날씨가 정말 추워졌네요.{/cps}"
    M "{cps=27.5}그러게...{/cps}"
    show kokone uniform normal at kokone_left
    A "{cps=24}이제 곧 크리스마스잖아요?{/cps}"
    M "{cps=27.5}응... 그렇지.{/cps}"
    show kokone uniform normal at kokone_left
    A "{cps=24}[player_given_name!q] 씨는 크리스마스에 하고 싶으신 일이 있나요?{/cps}"
    if aisuru_score() < 20:
        M "{cps=27.5}아직 고민 중이야. 정해지면 알려줄게!{/cps}"
        show kokone uniform happy at kokone_left
        A "{cps=24}후훗~ 기대하고 있을게요.{/cps}"
        "{cps=21}아이 없이도 대화는 이어졌다. 다만 어제의 일이 조금 신경 쓰였다.{/cps}"
    else:
        M "{cps=27.5}어... 그게...{/cps}"
        # 센토가 휴대전화를 확인
        # 여전히 연결 오류 화면
        "{cps=21}이럴 때 뭐라고 답해야 하지?{/cps}"
        M "{cps=27.5}아마... 뭐... 아직 잘 모르겠네.{/cps}"
        show kokone uniform happy at kokone_left
        A "{cps=24}그러시군요!{/cps}"
        # 잠시 정적
        # 발걸음 소리
        show kokone uniform happy at kokone_left
        A "{cps=24}[player_given_name!q] 씨?{/cps}"
        M "{cps=27.5}응?!{/cps}"
        show kokone uniform happy at kokone_left
        A "{cps=24}오늘 무슨 일 있으세요?{/cps}"
        M "{cps=27.5}아니! 전혀!{/cps}"
        show kokone uniform happy at kokone_left
        A "{cps=24}아까부터 계속 휴대전화만 보고 계시길래요...{/cps}"
        M "{cps=27.5}아... 미안!{/cps}"
        # 센토가 휴대전화를 주머니에 넣음
        show kokone uniform angry at kokone_left
        A "{cps=24}후훗~ 괜찮아요.{/cps}"
        show kokone uniform angry at kokone_left
        A "{cps=24}그런데 조금 걱정되네요.{/cps}"
        M "{cps=27.5}걱정...?{/cps}"
        show kokone uniform angry at kokone_left
        A "{cps=24}평소의 [player_given_name!q] 씨와는 조금 다른 것 같아서요.{/cps}"
        M "{cps=27.5}...{/cps}"
        "{cps=21}무슨 말이라도 해야 하는데...{/cps}"
        "{cps=21}머릿속에 떠오르는 말이 없다.{/cps}"
    # 학교 정문
    # 배경 전환: smp_front_day1
    $ story_clear_fx()
    scene bg smp_front_day1
    with dissolve
    hide A_smiling
    hide v2_a
    show kokone uniform normal at kokone_left
    A "{cps=24}그럼 이따 봬요, [player_given_name!q] 씨.{/cps}"
    M "{cps=27.5}응...{/cps}"
    # 코코네 퇴장
    "{cps=21}고작 평범한 대화였을 뿐인데.{/cps}"
    "{cps=21}왜 이렇게 어려운 걸까?{/cps}"
    $ story_clear_fx()
    return

label v2_c26_b:
    # 노조미와 단둘이 걷는 등굣길
    show nozomi uniform smile at nozomi_center
    B "{cps=30}아아아~ 춥다!!{/cps}"
    show nozomi uniform annoyed at nozomi_center
    B "{cps=30}이런 날에도 학교를 가야한다니!!{/cps}"
    M "{cps=27.5}그러게...{/cps}"
    show nozomi uniform smile at nozomi_center
    B "{cps=30}[player_given_name!q]! 우리 크리스마스때 뭐할까?{/cps}"
    M "{cps=27.5}크리스마스...?{/cps}"
    show nozomi uniform smile at nozomi_center
    B "{cps=30}응! 이제 얼마 안남았잖아!{/cps}"
    if aisuru_score() < 20:
        M "{cps=27.5}글쎄~ 아직 정한 건 없는데?{/cps}"
        show nozomi uniform smile at nozomi_center
        B "{cps=30}그럼 나중에 같이 생각하자!{/cps}"
        M "{cps=27.5}그래!{/cps}"
        "{cps=21}평소처럼 대화를 이어갔다. 어제의 오해는 아직 마음에 남아 있었다.{/cps}"
    else:
        # 센토가 휴대전화를 확인
        M "{cps=27.5}으음...{/cps}"
        show nozomi uniform normal at nozomi_center
        B "{cps=30}뭐야?{/cps}"
        M "{cps=27.5}어... 잠깐만.{/cps}"
        # AI 재연결 실패
        show nozomi uniform smile at nozomi_center
        B "{cps=30}야~ [player_given_name!q]~{/cps}"
        M "{cps=27.5}아! 미안.{/cps}"
        show nozomi uniform sad at nozomi_center
        B "{cps=30}나랑 이야기하는거 재미없어?{/cps}"
        M "{cps=27.5}아니! 그런게 아니라...{/cps}"
        show nozomi uniform serious at nozomi_center
        B "{cps=30}그럼 왜 자꾸 휴대전화만 봐?{/cps}"
        M "{cps=27.5}그게...{/cps}"
        # 노조미가 센토를 바라봄
        show nozomi uniform annoyed at nozomi_center
        B "{cps=30}너 진짜 오늘 이상하다?{/cps}"
        M "{cps=27.5}...{/cps}"
        show nozomi uniform sad at nozomi_center
        B "{cps=30}뭐... 피곤한가 보네.{/cps}"
        # 노조미가 애써 웃음
        show nozomi uniform smile at nozomi_center
        B "{cps=30}자자! 지각하겠다! 빨리 가자!{/cps}"
        # 노조미가 앞서 걸어감
        "{cps=21}노조미와는 아무 생각 없이도 이야기를 나눌 수 있었다.{/cps}"
        "{cps=21}적어도 예전에는 그랬는데...{/cps}"
        "{cps=21}대체 언제부터 이렇게 된 거지?{/cps}"
    $ story_clear_fx()
    return

label v2_a20:
    $ story_bgm("reflection")
    # [A20 공통]
    # 학교 정원 벤치
    # 배경 전환: bench
    $ story_clear_fx()
    scene bg bench
    with dissolve
    # 겨울 오후
    # AI 연결 복구 상태
    hide A_smiling
    hide v2_a
    show kokone uniform normal at kokone_left
    A "{cps=24}[player_given_name!q] 씨. 잠시 이야기 좀 할 수 있을까요?{/cps}"
    M "{cps=27.5}응? 물론이지!{/cps}"
    # 코코네가 진지한 표정
    show kokone uniform serious at kokone_left
    A "{cps=24}요즘 [player_given_name!q] 씨와 이야기하다 보면 가끔 이상한 기분이 들어요.{/cps}"
    M "{cps=27.5}이상한 기분?{/cps}"
    show kokone uniform serious at kokone_left
    A "{cps=24}분명 저에게 좋은 말씀을 해주시는데...{/cps}"
    show kokone uniform serious at kokone_left
    A "{cps=24}어딘가 [player_given_name!q] 씨와 이야기하는 것 같지 않을 때가 있거든요.{/cps}"
    M "{cps=27.5}...{/cps}"
    # AI 추천 답변 표시
    M "{cps=27.5}그건 아마 서로의 의사소통 방식에 차이가 있어서...{/cps}"
    show kokone uniform serious at kokone_left
    A "{cps=24}아뇨.{/cps}"
    # AI 추천 답변 화면 사라짐
    show kokone uniform serious at kokone_left
    A "{cps=24}그런 이야기가 아니에요.{/cps}"
    show kokone uniform serious at kokone_left
    A "{cps=24}[player_given_name!q] 씨는 정말 그렇게 생각하고 계신가요?{/cps}"
    M "{cps=27.5}...!{/cps}"
    show kokone uniform serious at kokone_left
    A "{cps=24}저는 그게 궁금한 거예요.{/cps}"
    menu:
        "내 생각을 다시 정리할게.":
            $ renpy.block_rollback()
            $ v2_gain("A", 3)
            $ renpy.block_rollback()
            M "{cps=27.5}미안... 잠시만.{/cps}"
            # 휴대전화를 내려놓음
            M "{cps=27.5}나도 내가 무슨 말을 하고 있는지 잘 모르겠어.{/cps}"
            show kokone uniform serious at kokone_left
            A "{cps=24}...{/cps}"
            M "{cps=27.5}조금만 시간을 줄 수 있을까?{/cps}"
            show kokone uniform serious at kokone_left
            A "{cps=24}네. 물론이에요.{/cps}"
            # 코코네가 옅게 미소 지음
            show kokone uniform happy at kokone_left
            A "{cps=24}천천히 생각하셔도 괜찮아요.{/cps}"
            show kokone uniform happy at kokone_left
            A "{cps=24}저는 기다릴 수 있으니까요.{/cps}"
            M "{cps=27.5}고마워... 코코네.{/cps}"
        "지금은 이야기하기 어렵다.":
            $ renpy.block_rollback()
            M "{cps=27.5}미안. 나 지금 좀 바빠서...{/cps}"
            show kokone uniform happy at kokone_left
            A "{cps=24}아... 그러시군요.{/cps}"
            show kokone uniform happy at kokone_left
            A "{cps=24}그럼 다음에 이야기해요.{/cps}"
            # 코코네가 쓸쓸하게 웃음
            M "{cps=27.5}응...{/cps}"
    $ story_clear_fx()
    return

label v2_b20:
    $ story_bgm("memory")
    # [B20 공통]
    # 해가 저물어가는 하굣길
    # 배경 전환: go_home
    $ story_clear_fx()
    scene bg go_home
    with dissolve
    show nozomi uniform serious at nozomi_center
    B "{cps=30}[player_given_name!q].{/cps}"
    M "{cps=27.5}응?{/cps}"
    show nozomi uniform serious at nozomi_center
    B "{cps=30}너 요즘 좀 이상해.{/cps}"
    M "{cps=27.5}갑자기 무슨 소리야?{/cps}"
    show nozomi uniform serious at nozomi_center
    B "{cps=30}갑자기가 아니야.{/cps}"
    # 노조미가 걸음을 멈춤
    show nozomi uniform serious at nozomi_center
    B "{cps=30}예전에는 내가 무슨 말을 하면 바로 대답했잖아.{/cps}"
    show nozomi uniform normal at nozomi_center
    B "{cps=30}쓸데없는 소리도 하고, 장난도 치고...{/cps}"
    show nozomi uniform serious at nozomi_center
    B "{cps=30}근데 요즘은 꼭 뭔가 생각해놓은 말을 읽는 것 같아.{/cps}"
    M "{cps=27.5}...{/cps}"
    show nozomi uniform serious at nozomi_center
    B "{cps=30}그리고 자꾸 휴대전화만 보고.{/cps}"
    show nozomi uniform sad at nozomi_center
    B "{cps=30}내가 바로 앞에 있는데도...{/cps}"
    # 노조미가 고개를 숙임
    show nozomi uniform sad at nozomi_center
    B "{cps=20}가끔은 네가 내 이야기를 제대로 듣고 있는지도 모르겠어.{/cps}"
    M "{cps=27.5}노조미...{/cps}"
    menu:
        "네 말을 제대로 듣고 싶어.":
            $ renpy.block_rollback()
            $ v2_gain("B", 3)
            $ renpy.block_rollback()
            # 센토가 휴대전화를 주머니에 넣음
            M "{cps=27.5}미안해.{/cps}"
            M "{cps=27.5}계속 이야기해줘. 이번에는 제대로 들을게.{/cps}"
            show nozomi uniform sad at nozomi_center
            B "{cps=30}...{/cps}"
            show nozomi uniform serious at nozomi_center
            B "{cps=30}난 네가 꼭 좋은 말만 해줬으면 하는게 아니야.{/cps}"
            show nozomi uniform normal at nozomi_center
            B "{cps=30}가끔 바보같은 소리를 해도 좋고...{/cps}"
            show nozomi uniform serious at nozomi_center
            B "{cps=30}내가 하는 말에 반대해도 괜찮아.{/cps}"
            show nozomi uniform sad at nozomi_center
            B "{cps=20}그냥 내가 알던 [aisuru_name_with('였으면', '이었으면')!q] 좋겠어.{/cps}"
            M "{cps=27.5}...{/cps}"
            M "{cps=27.5}응. 알았어.{/cps}"
            # 노조미가 작게 미소 지음
            show nozomi uniform smile at nozomi_center
            B "{cps=30}바보...{/cps}"
            show nozomi uniform smile at nozomi_center
            B "{cps=30}자! 이제 가자. 춥다!{/cps}"
            "{cps=21}다시 걸음을 옮기는 노조미.{/cps}"
            "{cps=21}평소보다 조금 느린 걸음이었다.{/cps}"
        "지금은 이 이야기를 피한다.":
            $ renpy.block_rollback()
            M "{cps=27.5}에이... 너무 깊게 생각하는거 아니야?{/cps}"
            show nozomi uniform sad at nozomi_center
            B "{cps=30}...{/cps}"
            show nozomi uniform sad at nozomi_center
            B "{cps=30}그래. 그런가 보다.{/cps}"
            # 노조미가 시선을 돌림
            show nozomi uniform sad at nozomi_center
            B "{cps=20}나 먼저 갈게.{/cps}"
            M "{cps=27.5}어...? 응...{/cps}"
            # 노조미가 먼저 떠남
            hide nozomi
            "{cps=21}멀어지는 노조미의 뒷모습.{/cps}"
            "{cps=21}이상하게도 붙잡아야 할 것 같은 기분이 들었다.{/cps}"
    $ story_clear_fx()
    return

label v2_concern:
    # [주인공의 고민]
    # 센토의 방, 밤
    # 배경 전환: M_house_night
    $ story_clear_fx()
    scene bg M_house_night
    with dissolve
    # 시계 초침 소리
    $ story_stop(fade=0.2)
    # BGM 없음
    "{cps=21}집으로 돌아와 침대에 몸을 던졌다.{/cps}"
    M "{cps=27.5}하아아...{/cps}"
    # 천장을 바라보는 연출
    "{cps=21}아무것도 하고 싶지 않다.{/cps}"
    "{cps=21}잘해보려고 했을 뿐인데...{/cps}"
    "{cps=21}왜 모든 것이 조금씩 어긋나는 것 같을까?{/cps}"
    M "{cps=27.5}아이.{/cps}"
    # AI 등장
    AI "{cps=33.5}네. [aisuru_player_full_name()!q]님.{/cps}"
    M "{cps=27.5}내가 뭔가 잘못하고 있는걸까?{/cps}"
    AI "{cps=33.5}어떤 부분을 말씀하시는 것입니까?{/cps}"
    M "{cps=27.5}그냥... 전부 다.{/cps}"
    M "{cps=27.5}좋은 말을 해주면 좋아할 줄 알았어.{/cps}"
    M "{cps=27.5}실수하지 않으면 관계도 더 좋아질 줄 알았고.{/cps}"
    M "{cps=27.5}근데 왜 점점 이상해지는거지?{/cps}"
    AI "{cps=33.5}최근 대화 기록을 분석하겠습니다.{/cps}"
    # AI 분석 연출
    # 2초 정적
    AI "{cps=33.5}상대방이 귀하의 대화 방식 변화에 위화감을 느끼고 있는 것으로 추정됩니다.{/cps}"
    M "{cps=27.5}그럼 어떻게 해야하는데?{/cps}"
    AI "{cps=33.5}상대방의 성향에 맞추어 대화 방식을 조정하는 방법이 있습니다.{/cps}"
    M "{cps=27.5}또 조정...?{/cps}"
    M "{cps=27.5}그렇게 하면 정말 괜찮아지는거야?{/cps}"
    AI "{cps=33.5}긍정적인 반응을 얻을 가능성은 높아질 수 있습니다.{/cps}"
    M "{cps=27.5}...{/cps}"
    M "{cps=27.5}그럼 상대가 정말 기뻐하는지도 알 수 있어?{/cps}"
    AI "{cps=33.5}표정, 언어 및 행동을 기반으로 추정할 수 있습니다.{/cps}"
    M "{cps=27.5}추정...?{/cps}"
    AI "{cps=33.5}네. 타인의 내면을 완벽하게 파악하는 것은 불가능합니다.{/cps}"
    # 시계 초침 소리 강조
    M "{cps=27.5}그렇구나...{/cps}"
    M "{cps=27.5}그럼 내가 누구를 좋아하는지도 알아?{/cps}"
    AI "{cps=33.5}지금까지의 행동과 생체 정보를 바탕으로 분석할 수 있습니다.{/cps}"
    M "{cps=27.5}그게 정답이야?{/cps}"
    AI "{cps=33.5}아닙니다.{/cps}"
    M "{cps=27.5}...!{/cps}"
    AI "{cps=33.5}귀하의 감정에 대한 분석 결과는 판단을 돕기 위한 참고 자료입니다.{/cps}"
    AI "{cps=33.5}귀하의 감정 자체를 대신할 수는 없습니다.{/cps}"
    M "{cps=27.5}...{/cps}"
    AI "{cps=33.5}판단을 돕는 것과 대신 결정하는 것은 다릅니다.{/cps}"
    $ story_bgm("reflection", 2.0)
    # 잔잔하고 무거운 피아노 BGM 시작
    "{cps=21}판단을 돕는 것과 대신 결정하는 것...{/cps}"
    "{cps=21}나는 그 둘을 구분하고 있었던가?{/cps}"
    if aisuru_score() < 20:
        "{cps=21}한두 번의 도움이라도 내가 확인하지 않은 말은 오해를 만들 수 있었다.{/cps}"
        "{cps=21}다음에는 내 생각을 먼저 전해야겠다.{/cps}"
    else:
        "{cps=21}언제부터인가 말을 하기 전에 아이의 답변부터 기다리고 있었다.{/cps}"
        "{cps=21}무엇을 해야 할지, 어떤 말을 해야 할지...{/cps}"
        "{cps=21}실수하지 않기 위해 내 생각을 조금씩 내려놓았다.{/cps}"
    M "{cps=27.5}아이.{/cps}"
    AI "{cps=33.5}네.{/cps}"
    M "{cps=27.5}크리스마스까지 며칠 남았지?{/cps}"
    AI "{cps=33.5}크리스마스가 얼마 남지 않았습니다.{/cps}"
    M "{cps=27.5}그래...{/cps}"
    # 크리스마스 놀이공원 사진 또는 회상 연출
    "{cps=21}처음에는 분명 단순한 목표였다.{/cps}"
    "{cps=21}좋아하는 사람에게 내 마음을 전하는 것.{/cps}"
    "{cps=21}그것뿐이었는데...{/cps}"
    M "{cps=27.5}어렵네... 정말.{/cps}"
    # 천천히 암전
    # 배경 전환: black
    $ story_clear_fx()
    scene black
    with fade
    # 시계 초침 소리만 남음
    $ story_clear_fx()
    return

label v2_c28:
    $ story_bgm("anxiety")
    # [C28 공통]
    # 방과 후 학교 복도
    # 배경 전환: smp_hallway23_evening1
    $ story_clear_fx()
    scene bg smp_hallway23_evening1
    with dissolve
    # 겨울의 흐린 하늘
    hide A_smiling
    hide v2_a
    show kokone uniform normal at kokone_left
    A "{cps=24}[player_given_name!q] 씨.{/cps}"
    show nozomi uniform normal at nozomi_right
    B "{cps=30}[player_given_name!q].{/cps}"
    M "{cps=27.5}응...?{/cps}"
    # 두 사람이 진지한 표정으로 등장
    "{cps=21}평소와는 사뭇 다른 분위기다.{/cps}"
    show kokone uniform normal at kokone_left
    A "{cps=24}잠시 이야기할 수 있을까요?{/cps}"
    show nozomi uniform normal at nozomi_right
    B "{cps=30}나도 할 말이 있어.{/cps}"
    M "{cps=27.5}아...{/cps}"
    # 센토가 휴대전화를 바라봄
    "{cps=21}무슨 말을 해야 할지 모르겠다.{/cps}"
    "{cps=21}하지만 더 이상 피할 수만은 없겠지.{/cps}"
    menu:
        "코코네와 이야기한다.":
            $ renpy.block_rollback()
            $ v2_gain("A", 3)
            $ renpy.block_rollback()
            call v2_c28_a
        "노조미와 이야기한다.":
            $ renpy.block_rollback()
            $ v2_gain("B", 3)
            $ renpy.block_rollback()
            call v2_c28_b
    $ story_clear_fx()
    return

label v2_c28_a:
    # 조용한 학교 정원
    hide A_smiling
    hide v2_a
    show kokone uniform normal at kokone_left
    A "{cps=24}[player_given_name!q] 씨께 꼭 여쭤보고 싶은 것이 있어요.{/cps}"
    M "{cps=27.5}응...{/cps}"
    show kokone uniform normal at kokone_left
    A "{cps=24}지금까지 저에게 해주셨던 말씀들...{/cps}"
    show kokone uniform normal at kokone_left
    A "{cps=24}전부 [player_given_name!q] 씨의 생각이었나요?{/cps}"
    M "{cps=27.5}...{/cps}"
    # 긴 정적
    if aisuru_score() < 20:
        M "{cps=27.5}대부분 내 생각이야. 그날 답장은 아이한테 부탁했어. 미안해.{/cps}"
    else:
        M "{cps=27.5}전부는... 아니야.{/cps}"
    show kokone uniform normal at kokone_left
    A "{cps=24}그렇군요...{/cps}"
    # 코코네가 시선을 내림
    M "{cps=27.5}좋은 말을 해주고 싶었어.{/cps}"
    M "{cps=27.5}실수해서 실망시키고 싶지도 않았고...{/cps}"
    show kokone uniform normal at kokone_left
    A "{cps=24}[player_given_name!q] 씨.{/cps}"
    M "{cps=27.5}응?{/cps}"
    show kokone uniform normal at kokone_left
    A "{cps=24}저는 완벽한 말을 듣고 싶은게 아니에요.{/cps}"
    show kokone uniform normal at kokone_left
    A "{cps=24}조금 서툴러도, 표현이 부족해도 괜찮아요.{/cps}"
    show kokone uniform normal at kokone_left
    A "{cps=24}그게 [player_given_name!q] 씨의 진심이라면요.{/cps}"
    M "{cps=27.5}...{/cps}"
    show kokone uniform normal at kokone_left
    A "{cps=24}다른 누군가가 대신 만들어준 말로는...{/cps}"
    show kokone uniform normal at kokone_left
    A "{cps=20}[player_given_name!q] 씨의 마음을 알 수 없잖아요?{/cps}"
    # 겨울바람 소리
    M "{cps=27.5}미안해.{/cps}"
    show kokone uniform happy at kokone_left
    A "{cps=24}후훗...{/cps}"
    show kokone uniform happy at kokone_left
    A "{cps=24}그 사과는 [player_given_name!q] 씨의 진심인가요?{/cps}"
    M "{cps=27.5}응.{/cps}"
    # 코코네가 옅게 미소 지음
    show kokone uniform happy at kokone_left
    A "{cps=24}그렇다면 다행이에요.{/cps}"
    show kokone uniform happy at kokone_left
    A "{cps=24}다음에는 [player_given_name!q] 씨의 이야기를 듣고 싶어요.{/cps}"
    M "{cps=27.5}응...{/cps}"
    # 코코네 퇴장
    "{cps=21}완벽한 말이 아닌, 나의 말이라...{/cps}"
    "{cps=21}차가운 바람 속에서 그 말만이 한동안 머릿속을 맴돌았다.{/cps}"
    $ story_clear_fx()
    return

label v2_c28_b:
    # 학교 뒤편의 조용한 길
    show nozomi uniform normal at nozomi_right
    B "{cps=30}야. [player_given_name!q].{/cps}"
    M "{cps=27.5}응...{/cps}"
    show nozomi uniform normal at nozomi_right
    B "{cps=30}나 하나만 물어볼게.{/cps}"
    show nozomi uniform serious at nozomi_right
    B "{cps=30}요즘 네가 하는 말들... 정말 네가 생각해서 하는 말이야?{/cps}"
    M "{cps=27.5}...{/cps}"
    show nozomi uniform serious at nozomi_right
    B "{cps=30}솔직하게 말해줘.{/cps}"
    if aisuru_score() < 20:
        M "{cps=27.5}대부분 내 생각이야. 그날 답장은 아이한테 부탁했어. 미안해.{/cps}"
    else:
        M "{cps=27.5}아니... 아이한테 도움을 많이 받았어.{/cps}"
    show nozomi uniform sad at nozomi_right
    B "{cps=30}역시...{/cps}"
    # 노조미가 고개를 숙임
    show nozomi uniform sad at nozomi_right
    M "{cps=27.5}미안해.{/cps}"
    show nozomi uniform sad at nozomi_right
    B "{cps=30}...{/cps}"
    show nozomi uniform sad at nozomi_right
    B "{cps=30}나 있잖아.{/cps}"
    show nozomi uniform sad at nozomi_right
    B "{cps=30}네가 무슨 말을 하면 그게 네 생각인 줄 알았어.{/cps}"
    show nozomi uniform smile at nozomi_right
    B "{cps=30}그래서 기뻤고...{/cps}"
    show nozomi uniform sad at nozomi_right
    B "{cps=20}그래서 좋았어.{/cps}"
    M "{cps=27.5}노조미...{/cps}"
    show nozomi uniform sad at nozomi_right
    B "{cps=30}근데 그게 네 말이 아니었다면...{/cps}"
    show nozomi uniform sad at nozomi_right
    B "{cps=20}난 대체 누구랑 이야기하고 있었던 걸까?{/cps}"
    # 2초 정적
    M "{cps=27.5}...{/cps}"
    show nozomi uniform serious at nozomi_right
    B "{cps=30}난 그렇게 대단한 말을 듣고 싶은게 아니야.{/cps}"
    show nozomi uniform smile at nozomi_right
    B "{cps=30}그냥 같이 웃고, 장난치고...{/cps}"
    show nozomi uniform sad at nozomi_right
    B "{cps=30}예전처럼 이야기하고 싶었을 뿐인데.{/cps}"
    # 노조미가 힘없이 웃음
    show nozomi uniform smile at nozomi_right
    B "{cps=30}바보야...{/cps}"
    M "{cps=27.5}미안해... 정말로.{/cps}"
    show nozomi uniform smile at nozomi_right
    B "{cps=30}됐어. 사과는 그만해도 돼.{/cps}"
    show nozomi uniform smile at nozomi_right
    B "{cps=30}대신 다음에는 네 생각을 말해줘.{/cps}"
    show nozomi uniform smile at nozomi_right
    B "{cps=30}무슨 말이든 좋으니까.{/cps}"
    M "{cps=27.5}응...{/cps}"
    hide nozomi
    # 노조미가 천천히 자리를 떠남
    "{cps=21}수많은 말을 알고 있으면서도 정작 필요한 말은 하지 못했다.{/cps}"
    "{cps=21}가장 오랫동안 알고 지낸 사람에게조차...{/cps}"
    $ story_clear_fx()
    return

label v2_c30:
    $ story_bgm("romance")
    # [C30 공통]
    # 크리스마스를 앞둔 밤
    # 센토의 방
    # 배경 전환: M_house_night
    $ story_clear_fx()
    scene bg M_house_night
    with dissolve
    # 창밖의 겨울 풍경
    # 잔잔한 피아노 BGM
    "{cps=21}어느덧 크리스마스가 눈앞으로 다가왔다.{/cps}"
    "{cps=21}길거리에는 반짝이는 전구들이 하나둘씩 모습을 드러냈고...{/cps}"
    "{cps=21}상점에서는 익숙한 크리스마스 음악이 흘러나왔다.{/cps}"
    "{cps=21}기다리고 기다렸던 날.{/cps}"
    "{cps=21}그날이 다가오고 있다.{/cps}"
    M "{cps=27.5}하아...{/cps}"
    M "{cps=27.5}결국 여기까지 왔네.{/cps}"
    AI "{cps=33.5}크리스마스 일정에 대한 준비를 도와드릴까요?{/cps}"
    M "{cps=27.5}응...{/cps}"
    AI "{cps=33.5}함께 시간을 보내고 싶은 상대를 선택해 주십시오.{/cps}"
    "{cps=21}함께 시간을 보내고 싶은 사람...{/cps}"
    # 지금까지의 추억 회상 연출
    # 등굣길, 영화관, 체육대회, 수영장, 학예제
    # 실제 진행한 이벤트에 해당하는 이미지만 표시할 예정
    "{cps=21}참 많은 일이 있었다.{/cps}"
    "{cps=21}웃기도 했고, 당황하기도 했고...{/cps}"
    "{cps=21}가끔은 서로에게 상처를 주기도 했다.{/cps}"
    "{cps=21}그 모든 순간을 지나 지금의 내가 있다.{/cps}"
    menu:
        "코코네" if v2_eligible("A"):
            $ renpy.block_rollback()
            $ v2_final = "A"
            call v2_c30_a
        "노조미" if v2_eligible("B"):
            $ renpy.block_rollback()
            $ v2_final = "B"
            call v2_c30_b
        "둘 다" if v2_harem_eligible():
            $ renpy.block_rollback()
            $ v2_final = "both"
            call v2_c30_both
        "아직 고백하지 않는다":
            $ renpy.block_rollback()
            $ v2_final = "none"
            call v2_c30_none
    if v2_final == "none":
        $ v2_delegate = False
        return
    # 최종 판단 선택
    $ story_stop(fade=2.0)
    # BGM 천천히 감소
    AI "{cps=33.5}마지막으로 확인하겠습니다.{/cps}"
    AI "{cps=33.5}최종적인 판단과 필요한 대화를 제가 준비해 드릴까요?{/cps}"
    M "{cps=27.5}...{/cps}"
    "{cps=21}아이에게 맡기면 실수를 줄일 수 있을 것이다.{/cps}"
    "{cps=21}무슨 말을 해야 할지 고민할 필요도 없겠지.{/cps}"
    "{cps=21}하지만...{/cps}"
    # 코코네와 노조미의 대사 회상
    # 검은 화면
    # 배경 전환: black
    $ story_clear_fx()
    scene black
    with fade
    # 잔향 효과
    "{cps=21}내 마음을 전한다는 것은 어떤 의미일까?{/cps}"
    # 센토의 방으로 복귀
    # 배경 전환: M_house_night
    $ story_clear_fx()
    scene bg M_house_night
    with dissolve
    menu:
        "마지막 판단도 아이에게 맡긴다":
            $ renpy.block_rollback()
            $ v2_delegate = True
            M "{cps=27.5}아이. 부탁할게.{/cps}"
            AI "{cps=33.5}알겠습니다.{/cps}"
            AI "{cps=33.5}지금까지 수집된 정보를 바탕으로 적절한 행동과 대화를 준비하겠습니다.{/cps}"
            M "{cps=27.5}응... 고마워.{/cps}"
            "{cps=21}이제 더 이상 고민할 필요는 없다.{/cps}"
            "{cps=21}아이가 있으니까.{/cps}"
            "{cps=21}분명 괜찮을 것이다.{/cps}"
            # 차갑고 어두운 분위기로 암전
            # 배경 전환: black
            $ story_clear_fx()
            scene black
            with fade
        "내 판단으로 결정한다" if aisuru_score() < 47:
            $ renpy.block_rollback()
            $ v2_delegate = False
            M "{cps=27.5}아니. 괜찮아.{/cps}"
            AI "{cps=33.5}도움이 필요하지 않으신 것입니까?{/cps}"
            M "{cps=27.5}응. 이번만큼은 내가 직접 생각해볼게.{/cps}"
            M "{cps=27.5}잘못된 선택을 할 수도 있겠지만...{/cps}"
            M "{cps=27.5}그래도 내가 결정해야 하는 일이니까.{/cps}"
            AI "{cps=33.5}알겠습니다.{/cps}"
            # AI가 미소 지음
            AI "{cps=33.5}귀하의 결정을 존중합니다.{/cps}"
            M "{cps=27.5}고마워. 아이.{/cps}"
            "{cps=21}무슨 일이 일어날지는 알 수 없다.{/cps}"
            "{cps=21}어쩌면 내가 바라는 결과를 얻지 못할 수도 있다.{/cps}"
            "{cps=21}그럼에도 이번만큼은...{/cps}"
            "{cps=21}내 마음을 내 말로 전하고 싶다.{/cps}"
            # 따뜻한 분위기로 암전
            # 배경 전환: black
            $ story_clear_fx()
            scene black
            with fade
    $ story_clear_fx()
    return

label v2_c30_a:
    M "{cps=27.5}코코네...{/cps}"
    # 코코네의 미소 회상
    "{cps=21}처음부터 마음에 담고 있었던 사람.{/cps}"
    "{cps=21}함께한 시간이 길어질수록 새로운 모습을 발견할 수 있었다.{/cps}"
    M "{cps=27.5}역시 코코네야.{/cps}"
    # 휴대전화 통화 연결음
    hide A_smiling
    hide v2_a
    A "{cps=24}여보세요? [player_given_name!q] 씨?{/cps}"
    M "{cps=27.5}응! 코코네. 혹시 크리스마스때 시간 있어?{/cps}"
    A "{cps=24}크리스마스요?{/cps}"
    M "{cps=27.5}응! 괜찮다면 같이 놀이공원에 가고 싶어서.{/cps}"
    A "{cps=24}...!{/cps}"
    # 잠시 정적
    A "{cps=24}저... 저와 단둘이요?{/cps}"
    M "{cps=27.5}응!{/cps}"
    A "{cps=24}아... 후훗~{/cps}"
    A "{cps=24}좋아요. 함께 가요!{/cps}"
    M "{cps=27.5}정말?!{/cps}"
    A "{cps=24}네! 기대하고 있을게요, [player_given_name!q] 씨.{/cps}"
    # 전화 종료음
    M "{cps=27.5}후우...{/cps}"
    "{cps=21}약속을 잡았다.{/cps}"
    "{cps=21}이제 남은 것은 내 마음을 전하는 것뿐이다.{/cps}"
    $ story_clear_fx()
    return

label v2_c30_b:
    M "{cps=27.5}노조미...{/cps}"
    # 노조미의 미소 회상
    "{cps=21}언제나 내 곁에 있었던 사람.{/cps}"
    "{cps=21}너무나 익숙했기에 오히려 알아차리지 못했던 감정.{/cps}"
    M "{cps=27.5}그래. 노조미야.{/cps}"
    # 전화 연결음
    B "{cps=30}여보세에에요~!{/cps}"
    M "{cps=27.5}노조미! 크리스마스때 뭐해?{/cps}"
    B "{cps=30}응? 딱히 정해진건 없는데?{/cps}"
    M "{cps=27.5}그럼 나랑 놀이공원 갈래?{/cps}"
    B "{cps=30}...{/cps}"
    B "{cps=3}ㅁㅁ...{/cps}{w=0.3}{cps=30}뭐?!{/cps}"
    M "{cps=27.5}놀이공원 가자고!{/cps}"
    B "{cps=30}ㄴ... 나랑?!{/cps}"
    M "{cps=27.5}응! 싫어?{/cps}"
    B "{cps=40}아니아니아니!!{/cps}"
    B "{cps=30}가야지!! 당연히 가야지!!{/cps}"
    M "{cps=27.5}하하하! 알았어.{/cps}"
    B "{cps=30}약속했다?! 절대 취소하면 안돼!!{/cps}"
    M "{cps=27.5}응. 약속할게.{/cps}"
    # 전화 종료음
    "{cps=21}전화기 너머로 들려오던 노조미의 들뜬 목소리.{/cps}"
    "{cps=21}그 목소리를 떠올리니 나도 모르게 웃음이 나온다.{/cps}"
    $ story_clear_fx()
    return

label v2_c30_both:
    "{cps=21}코코네와 노조미.{/cps}"
    "{cps=21}두 사람의 얼굴이 번갈아 떠오른다.{/cps}"
    M "{cps=27.5}...{/cps}"
    "{cps=21}어느 한 사람과 함께했던 시간을 가볍게 여길 수는 없다.{/cps}"
    M "{cps=27.5}두 사람 모두 만나서 이야기하고 싶어.{/cps}"
    # 단체 문자 대화 화면
    M "{cps=27.5}혹시 둘 다 크리스마스때 시간 있어?{/cps}"
    B "{cps=30}응? 뭐하게?{/cps}"
    hide A_smiling
    hide v2_a
    A "{cps=24}저는 괜찮아요!{/cps}"
    M "{cps=27.5}같이 놀이공원에 가고 싶어서!{/cps}"
    B "{cps=30}셋이서?{/cps}"
    M "{cps=27.5}응!{/cps}"
    A "{cps=24}후훗~ 재미있겠네요.{/cps}"
    B "{cps=30}흐음~ 뭐! 좋아!{/cps}"
    B "{cps=30}재밌겠다!!{/cps}"
    M "{cps=27.5}그럼 크리스마스때 보자!{/cps}"
    # 문자 화면 종료
    "{cps=21}두 사람에게 전하고 싶은 말이 있다.{/cps}"
    "{cps=21}어떤 대답이 돌아올지는 모르겠지만...{/cps}"
    "{cps=21}적어도 내 마음만큼은 숨기고 싶지 않다.{/cps}"
    $ story_clear_fx()
    return

label v2_c30_none:
    M "{cps=27.5}아직은... 잘 모르겠어.{/cps}"
    AI "{cps=33.5}상대를 결정하지 않으시겠습니까?{/cps}"
    M "{cps=27.5}응.{/cps}"
    M "{cps=27.5}내 마음이 어떤지도 확실히 모르겠는데...{/cps}"
    M "{cps=27.5}섣불리 고백하는건 아닌 것 같아.{/cps}"
    AI "{cps=33.5}알겠습니다.{/cps}"
    # 창밖의 크리스마스 장식
    "{cps=21}그토록 기다렸던 크리스마스.{/cps}"
    "{cps=21}하지만 지금의 나에게는 조금 더 시간이 필요한 것 같다.{/cps}"
    $ story_clear_fx()
    return
