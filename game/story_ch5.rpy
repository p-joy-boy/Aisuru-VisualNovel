label v2_b16_17:
    $ story_bgm("memory")
    # [B16+17 공통] 평소와 달리 기운 없는 노조미
    # 늦은 오후의 하굣길
    # 배경 전환: go_home
    $ story_clear_fx()
    scene bg go_home
    with dissolve
    # 가을바람 소리
    "{cps=21}어느덧 나무를 가득 채웠던 푸른 잎들이 하나둘씩 붉게 물들기 시작했다.{/cps}"
    "{cps=21}그토록 무더웠던 여름이 엊그제 같은데...{/cps}"
    M "{cps=27.5}으으... 춥다.{/cps}"
    "{cps=21}옷깃 사이로 들어오는 차가운 바람에 절로 몸이 움츠러든다.{/cps}"
    # 어린 시절의 놀이터 배경
    # 배경 전환: old_playground
    $ story_clear_fx()
    scene bg old_playground
    with dissolve
    M "{cps=27.5}응...?{/cps}"
    # 그네에 앉아 고개를 숙이고 있는 노조미
    "{cps=21}놀이터 한편에 익숙한 모습이 보인다.{/cps}"
    M "{cps=27.5}노조미?{/cps}"
    show nozomi uniform sad at nozomi_center
    B "{cps=20}...{/cps}"
    M "{cps=27.5}노조미~?{/cps}"
    # 노조미가 뒤늦게 고개를 듦
    show nozomi uniform surprised at nozomi_center
    B "{cps=30}어...? 아! [aisuru_name_with('구나', '이구나')!q].{/cps}"
    M "{cps=27.5}뭐해? 또 그네 타고 있었어?{/cps}"
    show nozomi uniform sad at nozomi_center
    B "{cps=30}응... 뭐. 그렇지.{/cps}"
    M "{cps=27.5}흐음...?{/cps}"
    "{cps=21}이상하다.{/cps}"
    "{cps=21}평소 같았으면 벌써 옆에 앉으라며 난리를 피웠을텐데...{/cps}"
    M "{cps=27.5}너 어디 아파?{/cps}"
    show nozomi uniform smile at nozomi_center
    B "{cps=30}아니야~ 괜찮아!{/cps}"
    # 노조미가 애써 웃는 표정
    show nozomi uniform smile at nozomi_center
    B "{cps=30}그냥 생각할게 좀 있어서...{/cps}"
    "{cps=21}분명 웃고 있는데...{/cps}"
    "{cps=21}내가 알고 있던 노조미의 웃음과는 어딘가 다르다.{/cps}"
    menu:
        "무슨 일이든 이야기해도 돼.":
            $ renpy.block_rollback()
            $ v2_gain("B", 3)
            $ renpy.block_rollback()
            call v2_b16_17_success
        "혼자 생각할 시간이 필요한가 보다.":
            $ renpy.block_rollback()
            M "{cps=27.5}그래? 너무 늦게까지 있지는 말고.{/cps}"
            show nozomi uniform worried at nozomi_center
            B "{cps=30}응! 걱정마~{/cps}"
            M "{cps=27.5}그럼 내일 봐!{/cps}"
            show nozomi uniform sad at nozomi_center
            B "{cps=20}응... 내일 봐.{/cps}"
            # 센토가 놀이터를 떠남
            # 노조미가 다시 고개를 숙임
            # 그네가 삐걱거리는 소리
    $ story_clear_fx()
    return

label v2_b16_17_success:
    $ story_bgm("memory")
    # [B16+17 성공]
    # 센토가 노조미 옆 그네에 앉음
    M "{cps=27.5}뭐든 이야기해도 돼.{/cps}"
    show nozomi uniform worried at nozomi_center
    B "{cps=30}응?{/cps}"
    M "{cps=27.5}우리가 하루이틀 알고 지낸 사이도 아니잖아.{/cps}"
    M "{cps=27.5}무슨 일인데 그래?{/cps}"
    show nozomi uniform sad at nozomi_center
    B "{cps=20}...{/cps}"
    # 노조미가 잠시 하늘을 바라봄
    # 잔잔한 BGM
    show nozomi uniform sad at nozomi_center
    B "{cps=30}[aisuru_name_with('는', '은')!q] 말이야...{/cps}"
    M "{cps=27.5}응.{/cps}"
    show nozomi uniform normal at nozomi_center
    B "{cps=30}고등학교 졸업하면 뭐할거야?{/cps}"
    M "{cps=27.5}갑자기?{/cps}"
    M "{cps=27.5}글쎄... 대학에 가겠지?{/cps}"
    show nozomi uniform sad at nozomi_center
    B "{cps=30}그렇겠지...?{/cps}"
    show nozomi uniform sad at nozomi_center
    B "{cps=20}그럼 우리도 지금처럼 매일 볼 수는 없겠네.{/cps}"
    M "{cps=27.5}뭐야~ 아직 졸업하려면 한참 남았잖아!{/cps}"
    show nozomi uniform sad at nozomi_center
    B "{cps=30}그렇긴 한데...{/cps}"
    # 노조미가 발밑의 낙엽을 바라봄
    show nozomi uniform normal at nozomi_center
    B "{cps=30}어릴때는 있잖아.{/cps}"
    show nozomi uniform normal at nozomi_center
    B "{cps=30}그냥 계속 이렇게 지낼 줄 알았거든.{/cps}"
    show nozomi uniform smile at nozomi_center
    B "{cps=30}같이 학교 가고, 같이 놀고...{/cps}"
    show nozomi uniform smile at nozomi_center
    B "{cps=30}주말에는 같이 계곡도 가고!{/cps}"
    M "{cps=27.5}하하. 그랬었지.{/cps}"
    show nozomi uniform sad at nozomi_center
    B "{cps=20}근데 요즘은 시간이 너무 빨리 가는 것 같아.{/cps}"
    show nozomi uniform sad at nozomi_center
    B "{cps=20}조금만 지나면 전부 옛날 이야기가 되어버릴 것 같아서...{/cps}"
    # 잠시 정적
    "{cps=21}바람에 밀려온 낙엽 하나가 노조미의 운동화 앞에 멈춰선다.{/cps}"
    show nozomi uniform normal at nozomi_center
    B "{cps=30}있잖아. [player_given_name!q].{/cps}"
    M "{cps=27.5}응?{/cps}"
    show nozomi uniform worried at nozomi_center
    B "{cps=30}나중에도 나랑 놀아줄거지?{/cps}"
    M "{cps=27.5}뭐야. 당연한걸 왜 물어봐?{/cps}"
    # 노조미가 놀라는 표정
    show nozomi uniform surprised at nozomi_center
    B "{cps=30}당연해...?{/cps}"
    M "{cps=27.5}응. 대학 간다고 갑자기 모르는 사람이 되는 것도 아니고.{/cps}"
    M "{cps=27.5}시간이 안되면 시간을 내면 되잖아.{/cps}"
    show nozomi uniform sad at nozomi_center
    B "{cps=20}...{/cps}"
    show nozomi uniform worried at nozomi_center
    B "{cps=30}진짜지?{/cps}"
    M "{cps=27.5}그럼~{/cps}"
    # 노조미가 새끼손가락을 내밂
    show nozomi uniform smile at nozomi_center
    B "{cps=30}약속해!{/cps}"
    M "{cps=27.5}으엑? 고등학생이나 돼서 손가락 약속?{/cps}"
    # 노조미가 인상을 씀
    show nozomi uniform annoyed at nozomi_center
    B "{cps=30}아 빨리이이~!!{/cps}"
    M "{cps=27.5}알았어 알았어!{/cps}"
    # 새끼손가락을 걸고 약속하는 연출
    M "{cps=27.5}자! 약속했다!{/cps}"
    # 노조미가 손가락을 바라보며 미소 지음
    show nozomi uniform smile at nozomi_center
    B "{cps=20}이번에는... 잊으면 안돼.{/cps}"
    M "{cps=27.5}이번에는?{/cps}"
    show nozomi uniform shy at nozomi_center
    B "{cps=3}ㅇ...{/cps}{w=0.3}{cps=30}아무것도 아니야!!{/cps}"
    M "{cps=27.5}뭐야...?{/cps}"
    # 노조미가 그네에서 일어남
    show nozomi uniform smile at nozomi_center
    B "{cps=30}아아~ 춥다! 이제 집에 가자!{/cps}"
    M "{cps=27.5}기분은 좀 괜찮아졌어?{/cps}"
    # 노조미가 활짝 웃음
    show nozomi uniform happy at nozomi_center
    B "{cps=30}응!!{/cps}"
    show nozomi uniform smile at nozomi_center
    B "{cps=30}역시 [aisuru_name_with('랑', '이랑')!q] 이야기하면 기분이 좋아져!{/cps}"
    M "{cps=27.5}하하하! 다행이네.{/cps}"
    # 두 사람이 함께 놀이터를 떠남
    # 노을이 지는 하굣길
    # 배경 전환: go_home
    $ story_clear_fx()
    scene bg go_home
    with dissolve
    "{cps=21}다시금 평소의 노조미로 돌아왔다.{/cps}"
    "{cps=21}그렇게 밝은 녀석도 혼자 고민하는 일이 있었구나...{/cps}"
    "{cps=21}오랫동안 알고 지냈기에 모든 것을 안다고 생각했는데.{/cps}"
    "{cps=21}어쩌면 나는 노조미에 대해 모르는 것이 더 많을지도 모르겠다.{/cps}"
    $ story_clear_fx()
    return

label v2_a2:
    $ story_bgm("warm")
    # [A02 공통] 음악실에서 들려오는 코코네의 노래
    # 방과 후 학교 복도
    # 배경 전환: smp_hallway23_evening1
    $ story_clear_fx()
    scene bg smp_hallway23_evening1
    with dissolve
    # 멀리서 희미하게 들려오는 피아노 반주와 노랫소리
    "{cps=21}수업이 끝난 학교의 복도는 언제나 한산하다.{/cps}"
    "{cps=21}시끌벅적했던 교실도, 학생들로 가득했던 복도도 어느새 고요해졌다.{/cps}"
    M "{cps=27.5}오늘 저녁은 뭐먹지...{/cps}"
    # 노랫소리가 조금씩 커짐
    M "{cps=27.5}응...?{/cps}"
    "{cps=21}어디선가 아름다운 노랫소리가 들려온다.{/cps}"
    "{cps=21}맑고 부드러운 목소리.{/cps}"
    "{cps=21}마치 잔잔한 호수 위로 바람이 스쳐가는 듯한 느낌이다.{/cps}"
    "{cps=21}나도 모르게 소리가 들려오는 곳으로 발걸음을 옮겼다.{/cps}"
    # 음악실 배경
    # 배경 전환: music_room
    $ story_clear_fx()
    scene bg music_room
    with dissolve
    # 창가에서 노래하는 코코네
    # 노을빛이 음악실 안으로 들어옴
    M "{cps=10}코코네...?{/cps}"
    "{cps=21}노래의 주인공은 역시 코코네였다.{/cps}"
    "{cps=21}붉게 물든 햇살과 그 사이로 흩날리는 머리카락.{/cps}"
    "{cps=21}평범했던 음악실이 마치 작은 공연장처럼 느껴진다.{/cps}"
    # 노래가 끝남
    # 잠시 정적
    M "{cps=27.5}와아...{/cps}"
    # 코코네가 놀라며 뒤돌아봄
    hide A_smiling
    hide v2_a
    show kokone uniform surprised at kokone_left
    A "{cps=24}히익!!{/cps}"
    show kokone uniform surprised at kokone_left
    A "{cps=24}[aisuru_name_stutter()!q]... [player_given_name!q] 씨?!{/cps}"
    M "{cps=27.5}아! 미안. 놀랐어?{/cps}"
    show kokone uniform surprised at kokone_left
    A "{cps=24}언제부터 거기 계셨어요?!{/cps}"
    M "{cps=27.5}음... 조금 전부터?{/cps}"
    # 코코네가 당황하는 표정
    show kokone uniform shy at kokone_left
    A "{cps=24}으으... 전혀 몰랐네요...{/cps}"
    menu:
        "노래 연습하는 거야?":
            $ renpy.block_rollback()
            $ v2_gain("A", 3)
            $ renpy.block_rollback()
            call v2_a2_success
        "연습을 방해하지 말고 돌아가자.":
            $ renpy.block_rollback()
            M "{cps=27.5}미안! 연습 방해할 생각은 없었어.{/cps}"
            show kokone uniform shy at kokone_left
            A "{cps=24}아뇨! 괜찮아요.{/cps}"
            M "{cps=27.5}그럼 연습 열심히 해!{/cps}"
            show kokone uniform shy at kokone_left
            A "{cps=24}네! 조심해서 가세요~{/cps}"
            # 센토가 음악실을 떠남
            # 다시 들려오는 코코네의 노랫소리
    $ story_clear_fx()
    return

label v2_a2_success:
    # [A02 성공] 코코네의 노래에 관한 이야기
    M "{cps=27.5}노래 연습하는 거야?{/cps}"
    hide A_smiling
    hide v2_a
    show kokone uniform normal at kokone_left
    A "{cps=24}네! 곧 학예제가 있잖아요?{/cps}"
    show kokone uniform normal at kokone_left
    A "{cps=24}이번에도 무대에 서게 되었거든요.{/cps}"
    M "{cps=27.5}오오~ 역시 우리 학교의 가희!{/cps}"
    # 코코네가 부끄러워하는 표정
    show kokone uniform shy at kokone_left
    A "{cps=24}아아... 그 별명은 언제 들어도 부끄럽네요.{/cps}"
    M "{cps=27.5}왜? 정말 잘 부르던데?{/cps}"
    show kokone uniform happy at kokone_left
    A "{cps=24}후훗~ 감사합니다.{/cps}"
    M "{cps=27.5}코코네는 언제부터 노래를 그렇게 잘했어?{/cps}"
    show kokone uniform happy at kokone_left
    A "{cps=24}으음... 글쎄요?{/cps}"
    show kokone uniform happy at kokone_left
    A "{cps=24}어릴때부터 노래하는걸 좋아했어요.{/cps}"
    show kokone uniform happy at kokone_left
    A "{cps=24}기분이 좋을때도, 슬플때도...{/cps}"
    show kokone uniform happy at kokone_left
    A "{cps=24}저도 모르게 노래를 흥얼거리곤 했거든요.{/cps}"
    M "{cps=27.5}그렇구나...{/cps}"
    # 코코네가 창밖을 바라봄
    show kokone uniform happy at kokone_left
    A "{cps=24}노래는 참 신기한 것 같아요.{/cps}"
    M "{cps=27.5}신기해?{/cps}"
    show kokone uniform happy at kokone_left
    A "{cps=24}네. 말로는 표현하기 어려운 감정도 노래로는 전할 수 있잖아요?{/cps}"
    show kokone uniform happy at kokone_left
    A "{cps=24}같은 노래를 들어도 사람마다 느끼는 감정이 다르고요.{/cps}"
    M "{cps=27.5}음... 그러네.{/cps}"
    show kokone uniform happy at kokone_left
    A "{cps=24}그래서 좋아해요. 노래를 부르는 것도, 듣는 것도요.{/cps}"
    # 코코네가 미소 지음
    M "{cps=27.5}그럼 아까 부르던 노래는 어떤 감정을 담은거야?{/cps}"
    # 코코네가 잠시 당황함
    show kokone uniform shy at kokone_left
    A "{cps=24}아... 그 노래요?{/cps}"
    show kokone uniform shy at kokone_left
    A "{cps=24}으음...{/cps}"
    # 코코네가 얼굴을 살짝 붉힘
    show kokone uniform shy at kokone_left
    A "{cps=24}그건 비밀이에요!{/cps}"
    M "{cps=27.5}에에~?{/cps}"
    show kokone uniform happy at kokone_left
    A "{cps=24}후훗~{/cps}"
    show kokone uniform happy at kokone_left
    A "{cps=24}학예제때 직접 들어보시면 알게 될지도 모르겠네요.{/cps}"
    M "{cps=27.5}오오! 그럼 기대하고 있을게!{/cps}"
    show kokone uniform happy at kokone_left
    A "{cps=24}네! 열심히 연습할게요.{/cps}"
    # 코코네가 악보를 정리함
    show kokone uniform happy at kokone_left
    A "{cps=24}아! [player_given_name!q] 씨.{/cps}"
    M "{cps=27.5}응?{/cps}"
    show kokone uniform happy at kokone_left
    A "{cps=24}혹시 시간이 괜찮으시다면...{/cps}"
    show kokone uniform happy at kokone_left
    A "{cps=24}한 곡만 더 들어주시겠어요?{/cps}"
    M "{cps=27.5}물론이지!{/cps}"
    # 센토가 음악실 의자에 앉음
    # 코코네가 기쁘게 웃음
    # 피아노 반주와 함께 노래 시작
    # 노을빛이 비치는 음악실 CG
    "{cps=21}텅 빈 음악실.{/cps}"
    "{cps=21}관객은 오직 한 명뿐인 작은 공연이 시작되었다.{/cps}"
    "{cps=21}눈을 감으니 조금 전까지 느껴졌던 차가운 가을바람마저 잊혀진다.{/cps}"
    "{cps=21}이토록 아름다운 목소리를 가진 사람이라니...{/cps}"
    "{cps=21}가희라는 별명이 괜히 붙은 것이 아니구나.{/cps}"
    # 천천히 암전
    # 배경 전환: black
    $ story_clear_fx()
    scene black
    with fade
    # 노랫소리는 잠시 유지되다가 사라짐
    $ story_clear_fx()
    return

label v2_c12:
    $ story_bgm("daily")
    # [C12 공통] 학예제 역할 분담
    # 교실 배경
    # 배경 전환: bright_classroom
    $ story_clear_fx()
    scene bg bright_classroom
    with dissolve
    # 학생들이 떠드는 소리
    "선생님" "{cps=25}자자~ 다들 조용히!{/cps}"
    "선생님" "{cps=25}학예제까지 얼마 안남은거 알지?{/cps}"
    "학생들" "{cps=25}네에에~{/cps}"
    "선생님" "{cps=25}이번에는 각자 맡은 역할을 확실하게 해주도록 하자.{/cps}"
    "선생님" "{cps=25}공연에 참가하는 학생들은 공연 준비를, 나머지는 반에서 운영할 카페를 준비하면 된다.{/cps}"
    "학생" "{cps=25}쌤! 카페 메뉴는 누가 정해요?{/cps}"
    "선생님" "{cps=25}AI한테 추천받아 놓은게 있으니까 나중에 보내줄게.{/cps}"
    "학생" "{cps=25}또 AI예요?!{/cps}"
    "선생님" "{cps=25}요즘 이런건 AI가 더 잘한다니까~{/cps}"
    # 학생들의 웃음소리
    "{cps=21}학예제 준비에도 AI라...{/cps}"
    "{cps=21}이제는 별로 놀랍지도 않다.{/cps}"
    # 수업 종료 종소리
    $ story_fx("school_bell")
    show nozomi uniform smile at nozomi_right
    B "{cps=30}[aisuru_name_stretched(2)!q]~!!{/cps}"
    # 노조미 등장
    M "{cps=27.5}으악! 왜?{/cps}"
    show nozomi uniform smile at nozomi_right
    B "{cps=30}우리 카페 준비하는거 같이 하자!{/cps}"
    M "{cps=27.5}카페?{/cps}"
    show nozomi uniform smile at nozomi_right
    B "{cps=30}응! 메뉴판도 만들고~ 장식도 하고~{/cps}"
    show nozomi uniform smile at nozomi_right
    B "{cps=30}재밌을 것 같지 않아?!{/cps}"
    M "{cps=27.5}오오... 나쁘지 않은데?{/cps}"
    hide A_smiling
    hide v2_a
    show kokone uniform normal at kokone_left
    A "{cps=24}[player_given_name!q] 씨?{/cps}"
    # 코코네 등장
    M "{cps=27.5}응? 코코네!{/cps}"
    show kokone uniform normal at kokone_left
    A "{cps=24}혹시 학예제때 맡으실 역할을 정하셨나요?{/cps}"
    M "{cps=27.5}아니. 아직!{/cps}"
    show kokone uniform normal at kokone_left
    A "{cps=24}그렇다면 혹시 제 공연 준비를 도와주실 수 있을까요?{/cps}"
    show kokone uniform normal at kokone_left
    A "{cps=24}악보도 정리해야 하고 무대 준비도 해야해서요...{/cps}"
    show nozomi uniform surprised at nozomi_right
    B "{cps=30}에엣?!{/cps}"
    show nozomi uniform annoyed at nozomi_right
    B "{cps=30}마시로 상! 내가 먼저 말했는데!{/cps}"
    show kokone uniform surprised at kokone_left
    A "{cps=24}어머! 그러셨나요?{/cps}"
    show nozomi uniform annoyed at nozomi_right
    B "{cps=30}으으... [player_given_name!q]!!{/cps}"
    show kokone uniform surprised at kokone_left
    A "{cps=24}물론 이미 정하셨다면 어쩔 수 없지만요...{/cps}"
    "{cps=21}아아...{/cps}"
    "{cps=21}이 상황. 어딘가 익숙하다.{/cps}"
    M "{cps=27.5}으음...{/cps}"
    menu:
        "코코네의 공연 준비를 도와준다.":
            $ renpy.block_rollback()
            $ v2_gain("A", 3)
            $ renpy.block_rollback()
            $ v2_festival_prep = "A"
            call v2_c12_a
        "노조미와 함께 카페를 준비한다.":
            $ renpy.block_rollback()
            $ v2_gain("B", 3)
            $ renpy.block_rollback()
            $ v2_festival_prep = "B"
            call v2_c12_b
    $ story_clear_fx()
    return

label v2_c12_a:
    M "{cps=27.5}미안 노조미! 이번에는 코코네를 도와주고 싶어.{/cps}"
    # 노조미가 볼을 부풀림
    show nozomi uniform annoyed at nozomi_right
    B "{cps=30}에에에~!!{/cps}"
    show nozomi uniform annoyed at nozomi_right
    B "{cps=30}흥! 그럼 나중에 우리 카페에 꼭 와야돼!{/cps}"
    M "{cps=27.5}응! 꼭 갈게.{/cps}"
    show nozomi uniform smile at nozomi_right
    B "{cps=30}약속했다?!{/cps}"
    hide nozomi
    # 노조미가 자리를 떠남
    hide A_smiling
    hide v2_a
    show kokone uniform normal at kokone_left
    A "{cps=24}정말 괜찮으시겠어요?{/cps}"
    M "{cps=27.5}그럼! 나도 코코네 공연이 기대되거든.{/cps}"
    # 코코네가 기뻐하는 표정
    show kokone uniform happy at kokone_left
    A "{cps=24}와아~ 정말 감사합니다!{/cps}"
    # 음악실 배경
    # 배경 전환: music_room
    $ story_clear_fx()
    scene bg music_room
    with dissolve
    # 책상 위에 놓인 여러 장의 악보
    M "{cps=27.5}으엑... 이게 다 뭐야?{/cps}"
    hide A_smiling
    hide v2_a
    show kokone uniform normal at kokone_left
    A "{cps=24}지금까지 연습했던 곡들의 악보예요.{/cps}"
    M "{cps=27.5}이걸 전부 연습했다고?{/cps}"
    show kokone uniform normal at kokone_left
    A "{cps=24}네!{/cps}"
    M "{cps=27.5}대단하네...{/cps}"
    show kokone uniform happy at kokone_left
    A "{cps=24}후훗~ 그럼 이 악보들을 순서대로 정리해주실래요?{/cps}"
    M "{cps=27.5}좋아! 맡겨만 줘!{/cps}"
    # 시간이 흐르는 연출
    M "{cps=27.5}이건 첫번째 곡... 이건 두번째...{/cps}"
    show kokone uniform happy at kokone_left
    A "{cps=24}아! 그건 반대예요!{/cps}"
    M "{cps=27.5}아앗! 미안!{/cps}"
    show kokone uniform happy at kokone_left
    A "{cps=24}후훗~ 괜찮아요.{/cps}"
    "{cps=21}익숙하지 않은 악보를 정리하는 것은 생각보다 어려웠다.{/cps}"
    "{cps=21}하지만 코코네가 하나하나 알려준 덕분에 무사히 정리를 마칠 수 있었다.{/cps}"
    M "{cps=27.5}으아아~ 끝났다!{/cps}"
    show kokone uniform happy at kokone_left
    A "{cps=24}정말 수고하셨어요!{/cps}"
    show kokone uniform happy at kokone_left
    A "{cps=24}[player_given_name!q] 씨 덕분에 연습할 시간이 더 생겼네요.{/cps}"
    M "{cps=27.5}이 정도야 뭐!{/cps}"
    # 코코네가 미소 지음
    show kokone uniform happy at kokone_left
    A "{cps=24}앞으로도 잘 부탁드릴게요!{/cps}"
    M "{cps=27.5}응!{/cps}"
    $ story_clear_fx()
    return

label v2_c12_b:
    M "{cps=27.5}미안 코코네. 이번에는 노조미랑 같이 준비할게.{/cps}"
    hide A_smiling
    hide v2_a
    show kokone uniform normal at kokone_left
    A "{cps=24}아... 그러시군요!{/cps}"
    # 코코네가 미소 지음
    show kokone uniform happy at kokone_left
    A "{cps=24}그럼 학예제때 제 공연을 보러 와주세요!{/cps}"
    M "{cps=27.5}물론이지!{/cps}"
    # 코코네가 자리를 떠남
    # 노조미가 기뻐하는 표정
    show nozomi uniform happy at nozomi_right
    B "{cps=30}예에에에~!!{/cps}"
    show nozomi uniform happy at nozomi_right
    B "{cps=30}역시 [aisuru_name_with('야', '이야')!q]!{/cps}"
    M "{cps=27.5}그래서 뭐부터 하면 되는데?{/cps}"
    show nozomi uniform smile at nozomi_right
    B "{cps=30}일단 메뉴판부터 만들자!{/cps}"
    # 책상 위에 색종이와 여러 가지 준비물
    M "{cps=27.5}으음... 커피, 주스, 쿠키...{/cps}"
    show nozomi uniform happy at nozomi_right
    B "{cps=30}그리고 [player_given_name!q] 특별 메뉴!!{/cps}"
    M "{cps=27.5}뭐?{/cps}"
    show nozomi uniform tease at nozomi_right
    B "{cps=30}[aisuru_name_with('가', '이')!q] 직접 만들어주는 음료!{/cps}"
    M "{cps=27.5}아니... 내가 언제 음료를 만든다고 했어?{/cps}"
    show nozomi uniform smile at nozomi_right
    B "{cps=30}지금부터!{/cps}"
    M "{cps=27.5}이런...{/cps}"
    # 시간이 흐르는 연출
    show nozomi uniform worried at nozomi_right
    B "{cps=30}아! [player_given_name!q] 잠깐만!{/cps}"
    M "{cps=27.5}응?{/cps}"
    show nozomi uniform smile at nozomi_right
    B "{cps=30}이거 봐봐!{/cps}"
    # 노조미가 직접 그린 메뉴판을 보여줌
    # 삐뚤빼뚤한 커피잔 그림
    M "{cps=27.5}이건... 화분?{/cps}"
    show nozomi uniform angry at nozomi_right
    B "{cps=30}커피잔이거든?!{/cps}"
    M "{cps=27.5}푸하하하하!!{/cps}"
    show nozomi uniform angry at nozomi_right
    B "{cps=30}아 진짜!!{/cps}"
    # 노조미가 화난 표정
    # 가벼운 화면 흔들림
    M "{cps=27.5}아하하하! 미안미안!{/cps}"
    show nozomi uniform angry at nozomi_right
    B "{cps=30}흥! 그럼 네가 그려봐!{/cps}"
    # 시간이 흐름
    show nozomi uniform normal at nozomi_right
    B "{cps=30}...{/cps}"
    M "{cps=27.5}...{/cps}"
    show nozomi uniform question at nozomi_right
    B "{cps=30}이건 뭔데?{/cps}"
    M "{cps=27.5}커피잔...{/cps}"
    show nozomi uniform happy at nozomi_right
    B "{cps=30}푸하하하하!!{/cps}"
    show nozomi uniform tease at nozomi_right
    B "{cps=30}너도 못그리잖아!!{/cps}"
    M "{cps=27.5}으으...{/cps}"
    # 두 사람이 함께 웃음
    "{cps=21}결국 두 사람이 그린 커피잔을 모두 메뉴판에 넣기로 했다.{/cps}"
    "{cps=21}누가 보더라도 잘 그렸다고는 할 수 없는 그림이지만...{/cps}"
    "{cps=21}이상하게도 꽤 마음에 든다.{/cps}"
    show nozomi uniform smile at nozomi_right
    B "{cps=30}학예제 빨리 왔으면 좋겠다~!{/cps}"
    M "{cps=27.5}그러게. 기대되네!{/cps}"
    $ story_clear_fx()
    return

label v2_a11_12:
    $ story_bgm("reflection")
    # [A11+12 종속 이벤트]
    # 코코네의 공연 준비를 돕기로 했을 때만 발생
    # 방과 후 음악실
    if v2_festival_prep != "A":
        return
    # 배경 전환: music_room
    $ story_clear_fx()
    scene bg music_room
    with dissolve
    # 피아노 반주
    # 코코네가 노래를 연습하고 있음
    # 노래가 갑자기 멈춤
    hide A_smiling
    hide v2_a
    show kokone uniform normal at kokone_left
    A "{cps=24}으음...{/cps}"
    # 악보를 넘기는 소리
    # 다시 반주 시작
    # 또다시 중간에 멈춤
    show kokone uniform normal at kokone_left
    A "{cps=24}하아...{/cps}"
    M "{cps=27.5}코코네?{/cps}"
    # 코코네가 놀라며 뒤돌아봄
    show kokone uniform surprised at kokone_left
    A "{cps=24}아! [player_given_name!q] 씨!{/cps}"
    M "{cps=27.5}연습은 잘 돼?{/cps}"
    show kokone uniform surprised at kokone_left
    A "{cps=24}네! 물론이죠!{/cps}"
    # 코코네가 웃음
    show kokone uniform happy at kokone_left
    A "{cps=24}거의 완벽하게 준비되었답니다!{/cps}"
    M "{cps=27.5}오오~ 역시!{/cps}"
    "{cps=21}그런데...{/cps}"
    "{cps=21}책상 위에 놓인 악보에는 수많은 표시가 그어져 있었다.{/cps}"
    "{cps=21}몇 번이고 지웠다 다시 쓴 흔적들.{/cps}"
    "{cps=21}그리고 아까부터 들려오던 작은 한숨.{/cps}"
    M "{cps=27.5}정말 괜찮은거 맞아?{/cps}"
    # 코코네가 당황하는 표정
    show kokone uniform shy at kokone_left
    A "{cps=24}네...?{/cps}"
    M "{cps=27.5}아까부터 같은 부분을 계속 연습하는 것 같아서.{/cps}"
    show kokone uniform shy at kokone_left
    A "{cps=24}아아... 그게...{/cps}"
    # 코코네가 시선을 내림
    show kokone uniform shy at kokone_left
    A "{cps=24}조금 부족한 부분이 있거든요.{/cps}"
    menu:
        "한 번 더 연습해 볼까?":
            $ renpy.block_rollback()
            $ v2_gain("A", 3)
            $ renpy.block_rollback()
            call v2_a11_12_success
        "혼자 집중할 수 있도록 자리를 비켜준다.":
            $ renpy.block_rollback()
            M "{cps=27.5}그렇구나. 그럼 연습 열심히 해!{/cps}"
            show kokone uniform happy at kokone_left
            A "{cps=24}네! 감사합니다.{/cps}"
            M "{cps=27.5}너무 무리하지는 말고!{/cps}"
            show kokone uniform happy at kokone_left
            A "{cps=24}후훗~ 네.{/cps}"
            # 센토가 음악실을 떠남
            # 다시 악보를 바라보는 코코네
    $ story_clear_fx()
    return

label v2_a11_12_success:
    $ story_bgm("reflection")
    M "{cps=27.5}그럼 한 번 더 연습해 볼까?{/cps}"
    hide A_smiling
    hide v2_a
    show kokone uniform normal at kokone_left
    A "{cps=24}네?{/cps}"
    M "{cps=27.5}내가 들어줄게!{/cps}"
    show kokone uniform normal at kokone_left
    A "{cps=24}아... 그래주시겠어요?{/cps}"
    M "{cps=27.5}물론이지!{/cps}"
    # 센토가 의자에 앉음
    # 피아노 반주 시작
    # 코코네가 노래를 부름
    # 잠시 후 반주 중단
    show kokone uniform normal at kokone_left
    A "{cps=24}아...{/cps}"
    show kokone uniform normal at kokone_left
    A "{cps=24}또 틀렸네요...{/cps}"
    M "{cps=27.5}응? 어디가?{/cps}"
    show kokone uniform normal at kokone_left
    A "{cps=24}방금 마지막 음이 조금 낮았어요.{/cps}"
    show kokone uniform normal at kokone_left
    A "{cps=24}다시 해볼게요!{/cps}"
    # 다시 노래를 부르는 연출
    # 또다시 반주 중단
    show kokone uniform normal at kokone_left
    A "{cps=24}으으...{/cps}"
    M "{cps=27.5}코코네. 잠깐 쉬었다 하는게 어때?{/cps}"
    show kokone uniform normal at kokone_left
    A "{cps=24}아뇨! 괜찮아요.{/cps}"
    show kokone uniform normal at kokone_left
    A "{cps=24}조금만 더 하면 될 것 같아요.{/cps}"
    M "{cps=27.5}하지만 벌써 몇 번째잖아.{/cps}"
    # 코코네가 고개를 숙임
    show kokone uniform sad at kokone_left
    A "{cps=24}...{/cps}"
    show kokone uniform sad at kokone_left
    A "{cps=20}잘해야 하니까요.{/cps}"
    M "{cps=27.5}응?{/cps}"
    show kokone uniform sad at kokone_left
    A "{cps=24}다들 기대하고 계시잖아요.{/cps}"
    show kokone uniform sad at kokone_left
    A "{cps=24}선생님도... 친구들도...{/cps}"
    show kokone uniform sad at kokone_left
    A "{cps=24}제가 노래를 잘 부르는게 당연하다고 생각하시니까요.{/cps}"
    # 코코네가 악보를 내려다봄
    show kokone uniform sad at kokone_left
    A "{cps=24}이번에도 잘해야죠.{/cps}"
    show kokone uniform sad at kokone_left
    A "{cps=24}실수하면 안돼요.{/cps}"
    "{cps=21}언제나 자신감 넘치던 코코네의 목소리가 조금씩 작아진다.{/cps}"
    show kokone uniform sad at kokone_left
    A "{cps=24}그런데...{/cps}"
    show kokone uniform sad at kokone_left
    A "{cps=20}혹시 실수하면 어떡하죠...?{/cps}"
    M "{cps=27.5}...{/cps}"
    show kokone uniform sad at kokone_left
    A "{cps=24}다들 실망하시겠죠?{/cps}"
    show kokone uniform sad at kokone_left
    A "{cps=24}가희라는 별명까지 붙여주셨는데...{/cps}"
    # 코코네가 힘없이 웃음
    show kokone uniform happy at kokone_left
    A "{cps=24}후훗... 이상하죠?{/cps}"
    show kokone uniform happy at kokone_left
    A "{cps=24}제가 좋아해서 시작한 일인데...{/cps}"
    show kokone uniform happy at kokone_left
    A "{cps=20}요즘은 노래를 부르는게 조금 무서워요.{/cps}"
    $ story_stop(fade=2.0)
    # BGM 천천히 감소
    # 잠시 정적
    M "{cps=27.5}코코네.{/cps}"
    show kokone uniform happy at kokone_left
    A "{cps=24}네...?{/cps}"
    M "{cps=27.5}노래는 꼭 완벽해야만 마음을 전할 수 있는 걸까?{/cps}"
    show kokone uniform happy at kokone_left
    A "{cps=24}...{/cps}"
    M "{cps=27.5}솔직히 난 아까 어디서 틀렸는지도 모르겠어.{/cps}"
    M "{cps=27.5}그냥 듣기 좋았거든.{/cps}"
    show kokone uniform happy at kokone_left
    A "{cps=24}정말... 그러셨어요?{/cps}"
    M "{cps=27.5}응. 정말로!{/cps}"
    M "{cps=27.5}코코네가 노래하는걸 좋아한다는게 느껴졌으니까.{/cps}"
    # 코코네가 놀라는 표정
    M "{cps=27.5}그리고 혹시 실수하면 어때?{/cps}"
    M "{cps=27.5}음 하나 틀렸다고 코코네가 코코네가 아닌게 되는 것도 아니잖아.{/cps}"
    show kokone uniform happy at kokone_left
    A "{cps=24}...{/cps}"
    M "{cps=27.5}나는 가희의 노래가 아니라 코코네의 노래를 듣고 싶은걸?{/cps}"
    # 코코네가 눈을 크게 뜸
    $ story_bgm("reflection", 2.0)
    # 잔잔한 피아노 BGM 시작
    show kokone uniform happy at kokone_left
    A "{cps=10}아...{/cps}"
    # 코코네가 잠시 눈을 감음
    show kokone uniform happy at kokone_left
    A "{cps=24}정말이지... [player_given_name!q] 씨는...{/cps}"
    M "{cps=27.5}응?{/cps}"
    show kokone uniform happy at kokone_left
    A "{cps=24}아무것도 아니에요.{/cps}"
    # 코코네가 편안하게 미소 지음
    show kokone uniform happy at kokone_left
    A "{cps=24}후훗~{/cps}"
    show kokone uniform happy at kokone_left
    A "{cps=24}그럼 마지막으로 한 번만 더 불러볼게요.{/cps}"
    M "{cps=27.5}응!{/cps}"
    show kokone uniform happy at kokone_left
    A "{cps=24}이번에는 조금 틀리더라도... 끝까지 들어주세요.{/cps}"
    M "{cps=27.5}물론이지!{/cps}"
    # 피아노 반주 시작
    # 코코네가 노래하는 장면
    # 노을빛이 들어오는 음악실
    "{cps=21}다시금 음악실을 가득 채우는 아름다운 목소리.{/cps}"
    "{cps=21}조금 전과 같은 노래임에도 어딘가 다르게 들린다.{/cps}"
    "{cps=21}정확히 무엇이 달라졌는지는 모르겠다.{/cps}"
    "{cps=21}다만...{/cps}"
    "{cps=21}노래를 부르는 코코네의 얼굴이 무척이나 편안해 보였다.{/cps}"
    # 노래 종료
    # 센토의 박수 소리
    M "{cps=27.5}와아아~!!{/cps}"
    M "{cps=27.5}최고였어!{/cps}"
    # 코코네가 활짝 웃음
    show kokone uniform happy at kokone_left
    A "{cps=24}후훗~ 감사합니다!{/cps}"
    show kokone uniform happy at kokone_left
    A "{cps=24}[player_given_name!q] 씨.{/cps}"
    M "{cps=27.5}응?{/cps}"
    show kokone uniform happy at kokone_left
    A "{cps=24}학예제때... 꼭 보러 와주셔야 해요?{/cps}"
    M "{cps=27.5}응! 약속할게!{/cps}"
    show kokone uniform happy at kokone_left
    A "{cps=24}네!{/cps}"
    # 천천히 암전
    # 배경 전환: black
    $ story_clear_fx()
    scene black
    with fade
    $ story_clear_fx()
    return

label v2_festival:
    $ story_bgm("date")
    # [학예제 공통] 학예제 당일
    # 학예제로 꾸며진 학교 정문
    # 배경 전환: smp_front_day1
    $ story_clear_fx()
    scene bg smp_front_day1
    with dissolve
    # 밝고 활기찬 BGM
    # 사람들의 웅성거리는 소리
    "{cps=21}드디어 학예제 당일이다!{/cps}"
    "{cps=21}언제나 똑같은 모습이었던 학교가 오늘만큼은 전혀 다른 장소처럼 느껴진다.{/cps}"
    "{cps=21}복도를 가득 채운 알록달록한 장식들.{/cps}"
    "{cps=21}곳곳에서 들려오는 음악소리와 학생들의 웃음소리.{/cps}"
    M "{cps=27.5}이야아~ 제대로 준비했네!{/cps}"
    $ v2_focus = v2_higher()
    if v2_focus == "A":
        call v2_festival_a
        $ v2_gain("A", 4)
        $ renpy.block_rollback()
    else:
        call v2_festival_b
        $ v2_gain("B", 4)
        $ renpy.block_rollback()
    $ story_clear_fx()
    return

label v2_festival_a:
    $ story_bgm("date")
    # [학예제-A] 코코네 전용 스토리
    # 학예제 공연장 입구
    # 배경 전환: hallway
    $ story_clear_fx()
    scene bg hallway
    with dissolve
    # 무대 뒤에서 들려오는 준비 소리
    "{cps=21}코코네의 공연까지 얼마 남지 않았다.{/cps}"
    M "{cps=27.5}어디있으려나...{/cps}"
    hide A_smiling
    hide v2_a
    show kokone cafe normal at kokone_left
    A "{cps=24}[player_given_name!q] 씨!{/cps}"
    # 공연용 드레스를 입은 코코네 등장
    # 발끝부터 천천히 보여주는 전신 연출
    M "{cps=27.5}오오! 코코...{/cps}"
    M "{cps=27.5}...{/cps}"
    "{cps=21}평소의 교복 차림과는 사뭇 다른 모습.{/cps}"
    "{cps=21}은은한 빛을 머금은 드레스와 정갈하게 꾸민 머리카락.{/cps}"
    "{cps=21}잠시 말을 잊을 만큼 공연 의상이 잘 어울린다.{/cps}"
    show kokone cafe normal at kokone_left
    A "{cps=24}[player_given_name!q] 씨...?{/cps}"
    M "{cps=27.5}아! 미안!{/cps}"
    show kokone cafe normal at kokone_left
    A "{cps=24}혹시... 이상한가요?{/cps}"
    M "{cps=27.5}아니아니! 정말 예쁘다!{/cps}"
    # 코코네가 부끄러워하는 표정
    show kokone cafe shy at kokone_left
    A "{cps=24}아...!{/cps}"
    show kokone cafe happy at kokone_left
    A "{cps=24}후훗~ 감사합니다.{/cps}"
    M "{cps=27.5}공연은 잘 준비했어?{/cps}"
    show kokone cafe happy at kokone_left
    A "{cps=24}네!{/cps}"
    if v2_festival_prep == "A":
        show kokone cafe happy at kokone_left
        A "{cps=24}[player_given_name!q] 씨께서 도와주신 덕분에 무사히 준비할 수 있었어요.{/cps}"
        M "{cps=27.5}하하! 다행이네.{/cps}"
    else:
        show kokone cafe happy at kokone_left
        A "{cps=24}열심히 준비했으니까 기대해주세요!{/cps}"
        M "{cps=27.5}오오~ 기대하고 있을게!{/cps}"
    # 공연 시작 안내 방송
    "방송" "{cps=25}잠시 후 공연이 시작될 예정입니다. 관객 여러분께서는 자리에 착석해주시기 바랍니다.{/cps}"
    show kokone cafe happy at kokone_left
    A "{cps=24}아! 이제 가봐야겠네요.{/cps}"
    M "{cps=27.5}응! 화이팅 코코네!{/cps}"
    # 코코네가 밝게 웃음
    show kokone cafe happy at kokone_left
    A "{cps=24}네!{/cps}"
    show kokone cafe happy at kokone_left
    A "{cps=24}그럼 무대에서 뵐게요!{/cps}"
    # 코코네가 무대 뒤로 이동
    # 공연장 내부 배경
    # 배경 전환: festival_stage
    $ story_clear_fx()
    scene bg festival_stage
    with dissolve
    # 관객들이 자리에 앉아 있음
    "{cps=21}공연장은 이미 수많은 학생들로 가득 차 있었다.{/cps}"
    "학생" "{cps=25}다음이 마시로 상 공연이지?{/cps}"
    "학생" "{cps=25}응! 완전 기대된다!{/cps}"
    "{cps=21}역시 코코네의 인기는 상당하구나...{/cps}"
    # 공연장 조명이 꺼짐
    # 관객들의 목소리가 잦아듦
    # 검은 화면
    "사회자" "{cps=25}다음 무대는 마시로 코코네 학생의 노래 공연입니다!{/cps}"
    $ story_fx("applause")
    # 관객들의 박수와 환호
    # 무대 중앙에 스포트라이트
    # 마이크를 들고 있는 코코네 등장
    hide A_smiling
    hide v2_a
    show kokone cafe normal at kokone_left
    A "{cps=24}안녕하세요. 마시로 코코네입니다.{/cps}"
    $ story_fx("applause")
    # 관객들의 박수
    show kokone cafe normal at kokone_left
    A "{cps=24}오늘 여러분께 들려드릴 곡은...{/cps}"
    # 코코네가 관객석을 바라봄
    # 센토가 있는 방향을 발견함
    show kokone cafe normal at kokone_left
    A "{cps=24}제가 평소 말로는 표현하지 못했던 감정을 담은 곡입니다.{/cps}"
    show kokone cafe happy at kokone_left
    A "{cps=24}부족하더라도 끝까지 들어주시면 감사하겠습니다.{/cps}"
    # 코코네가 인사함
    $ story_stop(fade=0.8)
    $ story_clear_fx()
    # 공연 반주 시작
    # 실제 노래 재생
    # 무대 조명이 천천히 변화함
    "{cps=21}첫 소절이 울려퍼지는 순간.{/cps}"
    "{cps=21}조금 전까지 웅성거리던 관객석이 거짓말처럼 조용해졌다.{/cps}"
    "{cps=21}수많은 사람들 앞에서도 흔들림 없이 이어지는 목소리.{/cps}"
    "{cps=21}무대 위의 작은 빛이 공연장 전체를 밝히는 듯했다.{/cps}"
    # 코코네가 눈을 감고 노래함
    "{cps=21}노래에 담긴 감정을 정확히 이해할 수는 없었다.{/cps}"
    "{cps=21}그럼에도 한 가지는 분명하게 느껴졌다.{/cps}"
    "{cps=21}코코네는 지금 진심으로 노래를 즐기고 있다.{/cps}"
    # 노래의 절정
    # 조명이 밝아짐
    # 코코네가 미소 지으며 노래함
    "{cps=21}시간이 멈춘 것만 같다.{/cps}"
    "{cps=21}이 순간만큼은 아무 생각도 하고 싶지 않았다.{/cps}"
    # 노래 종료
    # 잠시 완전한 정적
    $ story_fx("applause")
    # 관객들의 커다란 박수와 환호
    "학생들" "{cps=30}와아아아아아~!!{/cps}"
    M "{cps=27.5}와아아아~!!{/cps}"
    # 코코네가 관객들에게 인사함
    # 무대 조명 천천히 감소
    show kokone cafe happy at kokone_left
    A "{cps=24}감사합니다!{/cps}"
    $ story_bgm("warm")
    # 공연장 밖 복도
    # 배경 전환: hallway
    $ story_clear_fx()
    scene bg hallway
    with dissolve
    # 시간이 흐르는 연출
    M "{cps=27.5}코코네!!{/cps}"
    # 공연을 마친 코코네 등장
    hide A_smiling
    hide v2_a
    show kokone cafe normal at kokone_left
    A "{cps=24}[player_given_name!q] 씨!{/cps}"
    M "{cps=27.5}최고였어!! 정말로!{/cps}"
    # 코코네가 활짝 웃음
    show kokone cafe happy at kokone_left
    A "{cps=24}와아~ 정말요?!{/cps}"
    M "{cps=27.5}응! 진짜 대단했어!{/cps}"
    show kokone cafe happy at kokone_left
    A "{cps=24}후훗... 다행이네요.{/cps}"
    # 코코네가 안도하며 한숨을 내쉼
    show kokone cafe happy at kokone_left
    A "{cps=24}하아... 이제야 긴장이 좀 풀리는 것 같아요.{/cps}"
    M "{cps=27.5}많이 긴장했었어?{/cps}"
    show kokone cafe happy at kokone_left
    A "{cps=24}그럼요!{/cps}"
    show kokone cafe happy at kokone_left
    A "{cps=24}무대에 오르기 직전까지 심장이 얼마나 뛰던지...{/cps}"
    M "{cps=27.5}전혀 몰랐는데?{/cps}"
    show kokone cafe happy at kokone_left
    A "{cps=24}후훗~ 티내지 않으려고 노력했거든요.{/cps}"
    show kokone cafe happy at kokone_left
    A "{cps=24}그런데 막상 노래를 시작하니까 괜찮아졌어요.{/cps}"
    M "{cps=27.5}그래?{/cps}"
    show kokone cafe happy at kokone_left
    A "{cps=24}네!{/cps}"
    # 코코네가 센토를 바라봄
    show kokone cafe happy at kokone_left
    A "{cps=24}관객석에 [player_given_name!q] 씨가 계신 것도 보였고요.{/cps}"
    M "{cps=27.5}엇? 내가 보였어?{/cps}"
    show kokone cafe happy at kokone_left
    A "{cps=24}물론이죠!{/cps}"
    show kokone cafe happy at kokone_left
    A "{cps=24}그렇게 열심히 박수를 치고 계셨는데 어떻게 모르겠어요?{/cps}"
    M "{cps=27.5}아하하하...{/cps}"
    # 코코네가 웃음
    show kokone cafe happy at kokone_left
    A "{cps=24}저기... [player_given_name!q] 씨.{/cps}"
    M "{cps=27.5}응?{/cps}"
    show kokone cafe happy at kokone_left
    A "{cps=24}오늘 공연을 보러 와주셔서 정말 고마워요.{/cps}"
    M "{cps=27.5}에이~ 당연히 와야지!{/cps}"
    show kokone cafe happy at kokone_left
    A "{cps=24}후훗...{/cps}"
    show kokone cafe happy at kokone_left
    A "{cps=24}오늘은 정말 오랫동안 기억에 남을 것 같네요.{/cps}"
    M "{cps=27.5}나도 그래!{/cps}"
    # 코코네가 미소 지음
    # 늦은 오후의 학교 배경
    # 배경 전환: smp_front_day1
    $ story_clear_fx()
    scene bg smp_front_day1
    with dissolve
    "{cps=21}언제나 수많은 사람들에게 둘러싸여 있는 학교 최고의 가희.{/cps}"
    "{cps=21}하지만 이제는 그 별명보다도 먼저 떠오르는 것이 있다.{/cps}"
    "{cps=21}노래를 좋아하고, 작은 실수에 고민하고, 칭찬 한마디에 기뻐하는 사람.{/cps}"
    "{cps=21}마시로 코코네.{/cps}"
    "{cps=21}그녀의 노래가 아직도 귓가에 맴돈다.{/cps}"
    # 천천히 암전
    # 배경 전환: black
    $ story_clear_fx()
    scene black
    with fade
    $ story_clear_fx()
    return

label v2_festival_b:
    $ story_bgm("date")
    # [학예제-B] 노조미 전용 스토리
    # 학예제로 꾸며진 학교 복도
    # 배경 전환: hallway
    $ story_clear_fx()
    scene bg hallway
    with dissolve
    show nozomi cafe smile at nozomi_center
    B "{cps=30}어서오세요오오~!!{/cps}"
    M "{cps=27.5}응...?{/cps}"
    show nozomi cafe smile at nozomi_center
    B "{cps=30}맛있는 음료와 쿠키가 준비되어 있습니다~!!{/cps}"
    "{cps=21}복도 끝에서도 들릴 정도로 우렁찬 목소리.{/cps}"
    "{cps=21}굳이 확인하지 않아도 누군지 알 것 같다.{/cps}"
    M "{cps=27.5}노조미~!{/cps}"
    # 카페 앞치마를 입은 노조미 등장
    show nozomi cafe normal at nozomi_center
    B "{cps=30}어서오세...{/cps}"
    show nozomi cafe surprised at nozomi_center
    B "{cps=30}어! [aisuru_name_with('다', '이다')!q]!!{/cps}"
    M "{cps=27.5}엄청 열심히 하네?{/cps}"
    show nozomi cafe happy at nozomi_center
    B "{cps=30}당연하지! 우리 반이 제일 잘돼야 한다고!{/cps}"
    M "{cps=27.5}하하하!{/cps}"
    # 노조미가 앞치마를 보여줌
    show nozomi cafe smile at nozomi_center
    B "{cps=30}어때? 잘 어울려?{/cps}"
    M "{cps=27.5}오오~ 진짜 카페 직원 같은데?{/cps}"
    show nozomi cafe happy at nozomi_center
    B "{cps=30}히히~ 그렇지?!{/cps}"
    if v2_festival_prep == "B":
        show nozomi cafe happy at nozomi_center
        B "{cps=30}아! 우리가 만든 메뉴판도 봐봐!{/cps}"
        # 두 사람이 만들었던 메뉴판 이미지
        M "{cps=27.5}으엑! 그걸 진짜 사용했어?!{/cps}"
        show nozomi cafe happy at nozomi_center
        B "{cps=30}당연하지!! 얼마나 잘 만들었는데!{/cps}"
        M "{cps=27.5}저 화분같은 커피잔까지 그대로네...{/cps}"
        show nozomi cafe annoyed at nozomi_center
        B "{cps=30}커피잔이라고!!{/cps}"
    else:
        show nozomi cafe happy at nozomi_center
        B "{cps=30}자자! 들어와! 우리 카페 구경시켜줄게!{/cps}"
        M "{cps=27.5}좋아!{/cps}"
    # 카페로 꾸며진 교실 배경
    # 배경 전환: festival_cafe
    $ story_clear_fx()
    scene bg festival_cafe
    with dissolve
    # 학생들이 음료를 마시며 이야기하는 소리
    M "{cps=27.5}이야아... 교실 맞아?{/cps}"
    show nozomi cafe happy at nozomi_center
    B "{cps=30}히히~ 우리가 얼마나 열심히 준비했는데!{/cps}"
    show nozomi cafe smile at nozomi_center
    B "{cps=30}자! 여기 앉아봐!{/cps}"
    # 센토가 자리에 앉음
    # 노조미가 메뉴판을 건네줌
    show nozomi cafe smile at nozomi_center
    B "{cps=30}주문하시겠습니까~ 손님?{/cps}"
    M "{cps=27.5}으음... 추천 메뉴가 뭔가요?{/cps}"
    show nozomi cafe happy at nozomi_center
    B "{cps=30}당연히 노조미 특별 음료입니다!{/cps}"
    M "{cps=27.5}뭐가 들어가는데요?{/cps}"
    show nozomi cafe smile at nozomi_center
    B "{cps=30}비밀입니다!{/cps}"
    M "{cps=27.5}...먹어도 되는거 맞죠?{/cps}"
    show nozomi cafe annoyed at nozomi_center
    B "{cps=30}야!!{/cps}"
    # 화면 가볍게 흔들림
    M "{cps=27.5}아하하하하!!{/cps}"
    show nozomi cafe annoyed at nozomi_center
    B "{cps=30}흥! 잠시만 기다리세요!{/cps}"
    hide nozomi
    # 노조미가 자리를 떠남
    # 음료를 만드는 소리
    # 잠시 시간이 흐름
    show nozomi cafe happy at nozomi_center
    B "{cps=30}짜자잔~!!{/cps}"
    # 알록달록한 과일 음료 이미지
    M "{cps=27.5}오오... 생각보다 멀쩡한데?{/cps}"
    show nozomi cafe smile at nozomi_center
    B "{cps=30}당연하지!{/cps}"
    M "{cps=27.5}그럼 잘 먹겠습니다~{/cps}"
    # 음료를 마시는 소리
    M "{cps=27.5}...{/cps}"
    show nozomi cafe surprised at nozomi_center
    B "{cps=30}어때어때?!{/cps}"
    M "{cps=27.5}어...?{/cps}"
    show nozomi cafe surprised at nozomi_center
    B "{cps=30}응?{/cps}"
    M "{cps=27.5}진짜 맛있는데?!{/cps}"
    # 노조미가 기뻐하는 표정
    show nozomi cafe happy at nozomi_center
    B "{cps=30}그치그치?!{/cps}"
    show nozomi cafe happy at nozomi_center
    B "{cps=30}내가 어제 집에서 몇번이나 만들어봤다고!{/cps}"
    M "{cps=27.5}오오~ 츠키시로 셰프님!{/cps}"
    show nozomi cafe happy at nozomi_center
    B "{cps=30}에헴!{/cps}"
    # 노조미가 자신만만한 표정
    show nozomi cafe tease at nozomi_center
    B "{cps=30}맛있게 드세요~ 손님!{/cps}"
    # 시간이 흐르는 연출
    # 노조미가 앞치마를 벗고 등장
    show nozomi uniform smile at nozomi_center
    B "{cps=30}으아아아~ 끝났다!!{/cps}"
    M "{cps=27.5}이제 쉬는 시간이야?{/cps}"
    show nozomi uniform smile at nozomi_center
    B "{cps=30}응! 이제 다른 애들이 맡기로 했어.{/cps}"
    show nozomi uniform smile at nozomi_center
    B "{cps=30}[player_given_name!q]! 우리 다른 반 구경하러 가자!{/cps}"
    M "{cps=27.5}좋아!{/cps}"
    # 학예제 복도 배경
    # 배경 전환: hallway
    $ story_clear_fx()
    scene bg hallway
    with dissolve
    # 여러 반의 부스를 구경하는 연출
    "{cps=21}노조미와 함께 학교 곳곳을 돌아다니기 시작했다.{/cps}"
    "{cps=21}평소에는 교과서와 책상으로 가득했던 교실들이 저마다 다른 모습으로 변해있다.{/cps}"
    # 미니게임 부스 배경
    # 배경 전환: bright_classroom
    $ story_clear_fx()
    scene bg bright_classroom
    with dissolve
    show nozomi uniform surprised at nozomi_center
    B "{cps=30}오오! [player_given_name!q]! 저거 하자!{/cps}"
    M "{cps=27.5}뭔데?{/cps}"
    show nozomi uniform smile at nozomi_center
    B "{cps=30}공 던져서 컵 쓰러뜨리는거!{/cps}"
    M "{cps=27.5}하하! 내가 이건 또 자신있지!{/cps}"
    show nozomi uniform tease at nozomi_center
    B "{cps=30}흐음~? 정말?{/cps}"
    show nozomi uniform happy at nozomi_center
    B "{cps=30}그럼 누가 더 많이 쓰러뜨리나 내기하자!{/cps}"
    M "{cps=27.5}좋아!{/cps}"
    # 공을 던지는 소리
    # 컵이 쓰러지는 소리
    # 여러 차례 반복
    show nozomi uniform happy at nozomi_center
    B "{cps=30}예에에에~!!{/cps}"
    M "{cps=27.5}아니... 이게 왜 안쓰러지냐고!!{/cps}"
    show nozomi uniform happy at nozomi_center
    B "{cps=30}푸하하하!! 내가 이겼다!{/cps}"
    M "{cps=27.5}으으... 한번만 더!{/cps}"
    show nozomi uniform smile at nozomi_center
    B "{cps=30}싫은데~?{/cps}"
    M "{cps=27.5}이런...!!{/cps}"
    # 노조미가 웃는 표정
    "학생" "{cps=25}축하드립니다! 여기 상품 받아가세요!{/cps}"
    # 작은 동물 모양의 열쇠고리 이미지
    show nozomi uniform happy at nozomi_center
    B "{cps=30}우와! 귀엽다!!{/cps}"
    M "{cps=27.5}좋겠다...{/cps}"
    show nozomi uniform happy at nozomi_center
    B "{cps=30}히히~{/cps}"
    # 노조미가 열쇠고리를 바라봄
    show nozomi uniform smile at nozomi_center
    B "{cps=30}자!{/cps}"
    M "{cps=27.5}응?{/cps}"
    # 노조미가 열쇠고리를 센토에게 건네줌
    show nozomi uniform smile at nozomi_center
    B "{cps=30}너 가져!{/cps}"
    M "{cps=27.5}엥? 네가 이긴건데?{/cps}"
    show nozomi uniform smile at nozomi_center
    B "{cps=30}뭐 어때~{/cps}"
    show nozomi uniform smile at nozomi_center
    B "{cps=30}오늘 같이 논 기념이야!{/cps}"
    M "{cps=27.5}오오... 고맙다!{/cps}"
    show nozomi uniform annoyed at nozomi_center
    B "{cps=30}잃어버리면 안돼?!{/cps}"
    M "{cps=27.5}알았어 알았어!{/cps}"
    # 두 사람이 다른 부스를 구경함
    # 시간이 빠르게 흐르는 몽타주 연출
    # 늦은 오후의 학교
    "{cps=21}그렇게 몇 시간이나 돌아다녔을까.{/cps}"
    "{cps=21}어느덧 창문 너머의 하늘이 붉게 물들기 시작했다.{/cps}"
    # 학예제 종료 안내 방송
    "방송" "{cps=25}이상으로 오늘의 학예제 일정을 모두 마치겠습니다. 학생 여러분께서는 정리를 시작해주시기 바랍니다.{/cps}"
    show nozomi uniform happy at nozomi_center
    B "{cps=30}에에에~ 벌써?!{/cps}"
    M "{cps=27.5}그러게. 시간이 왜 이렇게 빨리 갔지?{/cps}"
    show nozomi uniform sad at nozomi_center
    B "{cps=30}아아... 아쉽다.{/cps}"
    # 시간이 흐르는 연출
    # 정리가 끝난 교실
    # 배경 전환: festival_cafe
    $ story_clear_fx()
    scene bg festival_cafe
    with dissolve
    # 창밖으로 보이는 노을
    "{cps=21}조금 전까지 사람들로 가득했던 교실에는 어느새 평소의 책상과 의자만이 남았다.{/cps}"
    "{cps=21}하루 동안의 축제가 마치 꿈처럼 사라져간다.{/cps}"
    show nozomi uniform smile at nozomi_center
    B "{cps=30}[player_given_name!q]~{/cps}"
    M "{cps=27.5}응?{/cps}"
    show nozomi uniform happy at nozomi_center
    B "{cps=30}오늘 재밌었지?{/cps}"
    M "{cps=27.5}응! 엄청!{/cps}"
    show nozomi uniform happy at nozomi_center
    B "{cps=30}히히~ 나도!{/cps}"
    # 노조미가 창밖을 바라봄
    show nozomi uniform sad at nozomi_center
    B "{cps=20}이런 날이 좀 더 많았으면 좋겠다...{/cps}"
    M "{cps=27.5}학예제?{/cps}"
    show nozomi uniform sad at nozomi_center
    B "{cps=30}아니...{/cps}"
    show nozomi uniform smile at nozomi_center
    B "{cps=20}그냥 이렇게 같이 웃으면서 노는 날.{/cps}"
    M "{cps=27.5}뭐야~ 앞으로도 많을거잖아!{/cps}"
    # 노조미가 센토를 바라봄
    show nozomi uniform sad at nozomi_center
    B "{cps=30}그렇겠지...?{/cps}"
    M "{cps=27.5}그럼!{/cps}"
    # 노조미가 잠시 미소 지음
    show nozomi uniform smile at nozomi_center
    B "{cps=30}히히... 그렇네!{/cps}"
    show nozomi uniform smile at nozomi_center
    B "{cps=30}자! 이제 집에 가자!{/cps}"
    M "{cps=27.5}그래!{/cps}"
    # 노을이 지는 하굣길
    # 배경 전환: go_home
    $ story_clear_fx()
    scene bg go_home
    with dissolve
    # 두 사람이 함께 걸어가는 장면
    "{cps=21}오늘 하루를 떠올리니 절로 웃음이 나온다.{/cps}"
    "{cps=21}맛있는 음료, 함께 웃었던 순간, 몇 번이고 패배했던 내기까지...{/cps}"
    "{cps=21}특별할 것 없는 작은 일들이었는데.{/cps}"
    "{cps=21}노조미와 함께였기에 특별한 하루가 되었다.{/cps}"
    # 센토의 가방에 달린 열쇠고리 CG
    "{cps=21}가방에 달린 작은 열쇠고리가 걸음을 옮길 때마다 흔들린다.{/cps}"
    "{cps=21}오늘의 추억을 잊지 말라는 듯이.{/cps}"
    # 천천히 암전
    # 배경 전환: black
    $ story_clear_fx()
    scene black
    with fade
    $ story_clear_fx()
    return
