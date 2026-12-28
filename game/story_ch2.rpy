label v2_c2:
    $ story_bgm("daily")
    # [C02 공통] 4교시 수업 종료 직전
    # 교실 배경
    # 배경 전환: bright_classroom
    $ story_clear_fx()
    scene bg bright_classroom
    with dissolve
    # 선생님이 교탁 앞에서 수업 중
    # 잔잔한 일상 BGM
    "선생님" "{cps=25}자~ 오늘 수업은 여기까지 하고.{/cps}"
    "선생님" "{cps=25}너희들 요즘 인공지능 많이 쓰지?{/cps}"
    "{cps=21}갑자기 무슨 인공지능...?{/cps}"
    "선생님" "{cps=25}선생님도 요즘엔 수업 준비할 때 인공지능을 많이 쓴단 말이야.{/cps}"
    "선생님" "{cps=25}자료도 찾아주고, 문제도 만들어주고...{/cps}"
    "선생님" "{cps=25}심지어 내가 설명하는 것보다 더 잘 설명할 때도 있어.{/cps}"
    # 학생들의 웃음소리
    "선생님" "{cps=25}이러다가 나중에는 선생님도 인공지능으로 대체되는거 아닌가 몰라~{/cps}"
    # 잠시 정적
    # 선생님이 진지한 목소리로
    "선생님" "{cps=25}근데 말이다.{/cps}"
    "선생님" "{cps=25}모든걸 대신해주는게 꼭 좋은 일인지는 모르겠어.{/cps}"
    "선생님" "{cps=25}편리하다고 해서 모든걸 맡겨버리면...{/cps}"
    "선생님" "{cps=25}나중에는 우리 스스로 뭘 할 수 있을까?{/cps}"
    # 수업 종료 종소리
    $ story_fx("school_bell")
    "선생님" "{cps=25}어이쿠. 벌써 점심시간이네.{/cps}"
    "선생님" "{cps=25}밥 맛있게 먹고 와라~{/cps}"
    # 학생들이 자리에서 일어나는 소리
    "{cps=21}드디어 점심시간이다!{/cps}"
    "{cps=21}선생님이 뭐라뭐라 하셨지만 지금 나에게 중요한건 그게 아니다.{/cps}"
    "{cps=21}오늘은 반드시 코코네와 함께 밥을 먹을거다!{/cps}"
    # 코코네가 자리에서 도시락을 챙기고 있음
    # 센토가 자리에서 일어남
    M "{cps=27.5}코코...{/cps}"
    # 노조미가 갑작스럽게 등장
    # 화면이 살짝 흔들림
    show nozomi uniform smile at nozomi_center
    B "{cps=30}[aisuru_name_stretched(2)!q]~!!{/cps}"
    M "{cps=40}으악!{/cps}"
    M "{cps=27.5}깜짝이야!{/cps}"
    # 노조미가 밝게 웃는 표정
    show nozomi uniform happy at nozomi_center
    B "{cps=30}밥 먹으러 가자!{/cps}"
    M "{cps=27.5}갑자기?{/cps}"
    show nozomi uniform happy at nozomi_center
    B "{cps=30}오늘 급식에 맛있는거 나온단 말이야!{/cps}"
    show nozomi uniform smile at nozomi_center
    B "{cps=30}빨리 안가면 줄 길어진다고~{/cps}"
    M "{cps=27.5}아니 그게...{/cps}"
    # 센토가 코코네 쪽을 바라봄
    # 코코네는 도시락을 들고 있음
    show nozomi uniform question at nozomi_center
    B "{cps=30}응?{/cps}"
    # 노조미가 의아해하는 표정
    show nozomi uniform question at nozomi_center
    B "{cps=30}왜? 다른 약속이라도 있어?{/cps}"
    "{cps=21}아아...{/cps}"
    "{cps=21}또다시 선택의 기로에 놓였다.{/cps}"
    menu:
        "오늘은 반드시 코코네와 함께 밥을 먹을거다!":
            $ renpy.block_rollback()
            $ v2_gain("A", 3)
            $ renpy.block_rollback()
            call v2_c2_a
        "오랜만에 노조미와 급식을 먹자.":
            $ renpy.block_rollback()
            $ v2_gain("B", 3)
            $ renpy.block_rollback()
            call v2_c2_b
    $ story_clear_fx()
    return

label v2_c2_a:
    $ story_bgm("warm")
    # [C02-A] 코코네와 점심을 먹는 장면
    M "{cps=27.5}미안 노조미. 오늘은 코코네랑 같이 밥을 먹고 싶어서...{/cps}"
    # 노조미가 살짝 시무룩한 표정
    show nozomi uniform sad at nozomi_right
    B "{cps=30}에에~?{/cps}"
    show nozomi uniform sad at nozomi_right
    B "{cps=30}흥~ 알았어!{w=0.3} 밥 맛있게 먹어..{/cps}"
    # 노조미가 교실 밖으로 나감
    # 코코네에게 다가감
    M "{cps=27.5}코코네!{/cps}"
    # 코코네가 의아해하는 표정
    hide A_smiling
    hide v2_a
    show kokone uniform question at kokone_left
    A "{cps=24}어머. [player_given_name!q] 씨?{/cps}"
    M "{cps=27.5}혹시 오늘 같이 밥 먹을래?{/cps}"
    # 코코네가 놀라는 표정
    show kokone uniform surprised at kokone_left
    A "{cps=24}저랑요?{/cps}"
    M "{cps=27.5}응. 밥은 자고로 함께 먹어야 제맛인걸?{/cps}"
    # 코코네가 밝게 미소 짓는 표정
    show kokone uniform happy at kokone_left
    A "{cps=24}후훗~ 좋아요.{/cps}"
    show kokone uniform happy at kokone_left
    A "{cps=24}마침 같이 먹고싶은 장소가 있어요. 절 따라와요.{/cps}"
    # 학교 뒤편 벤치 배경으로 전환
    # 배경 전환: bench
    $ story_clear_fx()
    scene bg bench
    with dissolve
    # 새소리와 잔잔한 바람소리
    "{cps=21}학교에 이런 곳이 있었구나…{w=0.3} 전혀 몰랐다.{/cps}"
    "{cps=21}건물 뒷편, {w=0.3}아름다운 꽃들과 나즈막히 울리는 새 소리가 마음을 편안하게 하고, 푸른 나무를 흔들고 가는 바람이 반찬의 향기를 퍼뜨린다.{/cps}"
    # 코코네가 미소 지으며 주변을 바라봄
    hide A_smiling
    hide v2_a
    show kokone uniform happy at kokone_left
    A "{cps=24}어때요?{w=0.3} 좋지 않나요?{/cps}"
    M "{cps=27.5}새로워. 이런 곳에서 함께 밥을 먹는건 처음이야.{/cps}"
    M "{cps=27.5}주변에 온통 아름다운 것 밖에 없으니…{w=0.3} 황홀한 기분이야.{/cps}"
    # 코코네가 놀라며 얼굴을 붉힘
    show kokone uniform shy at kokone_left
    A "{cps=24}!!!{/cps}"
    "{cps=21}놀라는 표정을 하며 얼굴을 붉힌다.{/cps}"
    show kokone uniform shy at kokone_left
    A "{cps=10}크흠…{/cps}{w=0.3}{cps=24} 제 밥은 맛있는 불고기입니다~{/cps}"
    M "{cps=27.5}오오~ 맛있겠다!{/cps}"
    show kokone uniform happy at kokone_left
    A "{cps=24}후훗~ 제가 직접 만든거랍니다.{/cps}"
    M "{cps=27.5}뭐? 직접?{/cps}"
    M "{cps=27.5}코코네는 요리도 잘하는구나...{/cps}"
    # 코코네가 뿌듯한 표정
    show kokone uniform happy at kokone_left
    A "{cps=24}이 정도는 기본이라구요~{/cps}"
    show kokone uniform happy at kokone_left
    A "{cps=24}[player_given_name!q] 씨도 조금 드셔보실래요?{/cps}"
    M "{cps=27.5}그래도 돼?{/cps}"
    show kokone uniform happy at kokone_left
    A "{cps=24}물론이죠!{/cps}"
    # 두 사람이 도시락을 먹는 장면
    M "{cps=27.5}그럼, 잘 먹겠습니다.{/cps}"
    # 잠시 시간이 흐름
    "{cps=21}코코네와 함께 말하며 식사한 덕분일까?{w=0.3} 포만감이 상당하다.{/cps}"
    "{cps=21}어쩌면 이 포만감…{w=0.3} 밥 덕분이 아닐지도?{/cps}"
    # 입가에 밥풀이 묻은 코코네 이미지
    M "{cps=27.5}엇. 코코네!{/cps}"
    show kokone uniform happy at kokone_left
    A "{cps=24}네?{/cps}"
    "{cps=21}코코네의 입술 옆에 밥풀 하나가 묻어있다.{/cps}"
    menu:
        "조심스럽게 밥풀을 떼어준다.":
            $ renpy.block_rollback()
            $ v2_gain("A", 2)
            $ renpy.block_rollback()
            call v2_c2_a_success
        "밥풀이 묻었다고 알려준다.":
            $ renpy.block_rollback()
            call v2_c2_a_normal
    $ story_clear_fx()
    return

label v2_c2_a_success:
    # [C02-A 성공] 밥풀을 직접 떼어주는 장면
    M "{cps=27.5}잠시만... 움직이지 말아봐.{/cps}"
    # 코코네가 의아해하는 표정
    hide A_smiling
    hide v2_a
    show kokone uniform question at kokone_left
    A "{cps=24}네...?{/cps}"
    # 코코네가 가까이 보이도록 화면 확대
    # 센토가 밥풀을 조심스럽게 떼어줌
    # 코코네가 놀라는 표정
    show kokone uniform surprised at kokone_left
    A "{cps=24}...{w=0.3} 흐업!{/cps}"
    M "{cps=27.5}됐다!{/cps}"
    M "{cps=27.5}여기 밥풀이 묻어있었어.{/cps}"
    # 밥풀이 없는 코코네 이미지
    # 코코네의 얼굴이 새빨개짐
    show kokone uniform surprised at kokone_left
    A "{cps=24}!!!{/cps}"
    M "{cps=27.5}코코네도 소문처럼 완벽한건 아닌가 보네~{/cps}"
    # 코코네가 부끄러워하며 인상을 씀
    show kokone uniform shy at kokone_left
    A "{cps=24}아니에요..!{w=0.3} 이이...{/cps}"
    show kokone uniform shy at kokone_left
    A "{cps=24}그런건 말로 해주셔도 되잖아요!{/cps}"
    M "{cps=27.5}아... 미안.{/cps}"
    # 코코네가 고개를 숙임
    show kokone uniform sad at kokone_left
    A "{cps=10}아니... 그게...{/cps}"
    show kokone uniform sad at kokone_left
    A "{cps=24}싫다는건 아니구요...{/cps}"
    M "{cps=27.5}응?{/cps}"
    # 코코네가 화들짝 놀라는 표정
    show kokone uniform surprised at kokone_left
    A "{cps=30}아무것도 아니에요!{/cps}"
    # 코코네가 황급히 도시락을 정리함
    show kokone uniform surprised at kokone_left
    A "{cps=24}맛있게 잘 먹었습니다…!{w=0.3} 이만..{/cps}"
    M "{cps=27.5}어? 벌써 가게?{/cps}"
    # 코코네가 얼굴을 가리며 떠남
    show kokone uniform surprised at kokone_left
    A "{cps=10}부끄러워…{/cps}"
    # 센토 혼자 남음
    "{cps=5}..{/cps}{w=0.3}{cps=21}.{/cps}"
    "{cps=21}잘못한 건 아니겠지?{/cps}"
    $ story_clear_fx()
    return

label v2_c2_a_normal:
    # [C02-A 일반] 밥풀이 묻었다고 알려주는 장면
    M "{cps=27.5}코코네. 여기 밥풀 묻었어.{/cps}"
    # 코코네가 놀라는 표정
    hide A_smiling
    hide v2_a
    show kokone uniform surprised at kokone_left
    A "{cps=24}에엣?{/cps}"
    show kokone uniform surprised at kokone_left
    A "{cps=24}어... 어디요?{/cps}"
    M "{cps=27.5}입술 옆에. 조금 더 오른쪽.{/cps}"
    # 코코네가 직접 밥풀을 떼어냄
    show kokone uniform surprised at kokone_left
    A "{cps=24}아...!{/cps}"
    # 코코네가 살짝 부끄러워하는 표정
    show kokone uniform shy at kokone_left
    A "{cps=24}부끄럽네요...{/cps}"
    show kokone uniform shy at kokone_left
    A "{cps=24}알려주셔서 고마워요.{/cps}"
    M "{cps=27.5}뭐 그럴수도 있지~{/cps}"
    # 코코네가 살짝 인상을 씀
    show kokone uniform shy at kokone_left
    A "{cps=24}다른 사람한테 말하시면 안돼요!{/cps}"
    M "{cps=27.5}하하하! 알았어.{/cps}"
    # 코코네가 웃는 표정
    show kokone uniform happy at kokone_left
    A "{cps=24}후훗~{/cps}"
    # 식사를 마치고 도시락을 정리함
    show kokone uniform happy at kokone_left
    A "{cps=24}오늘 같이 먹어서 즐거웠어요.{/cps}"
    M "{cps=27.5}나도. 다음에 또 같이 먹자.{/cps}"
    show kokone uniform happy at kokone_left
    A "{cps=24}네!{/cps}"
    # 두 사람이 교실로 돌아감
    # 배경 전환: bright_classroom
    $ story_clear_fx()
    scene bg bright_classroom
    with dissolve
    $ story_clear_fx()
    return

label v2_c2_b:
    $ story_bgm("comedy")
    # [C02-B] 노조미와 점심을 먹는 장면
    M "{cps=27.5}아니. 가자!{/cps}"
    # 노조미가 밝게 웃는 표정
    show nozomi uniform happy at nozomi_right
    B "{cps=30}좋았어~!!{/cps}"
    show nozomi uniform happy at nozomi_right
    B "{cps=30}빨리빨리!{/cps}"
    # 노조미가 센토를 재촉하며 교실 밖으로 나감
    # 학교 급식실 배경으로 전환
    # 배경 전환: cafeteria
    $ story_clear_fx()
    scene bg cafeteria
    with dissolve
    # 학생들의 대화 소리
    "{cps=21}노조미의 재촉 덕분에 줄이 길어지기 전에 급식실에 도착했다.{/cps}"
    show nozomi uniform smile at nozomi_right
    B "{cps=30}오오오~!{/cps}"
    M "{cps=27.5}뭐가 그렇게 좋아?{/cps}"
    # 노조미가 신난 표정
    show nozomi uniform happy at nozomi_right
    B "{cps=30}돈까스잖아! 돈까스!!{/cps}"
    M "{cps=27.5}너는 어릴때부터 입맛이 변하질 않는구나...{/cps}"
    show nozomi uniform happy at nozomi_right
    B "{cps=30}맛있는건 평생 맛있는거라고!{/cps}"
    # 급식을 받아 자리에 앉음
    # 노조미가 식판을 바라보다가 인상을 씀
    show nozomi uniform annoyed at nozomi_right
    B "{cps=30}으엑...{/cps}"
    M "{cps=27.5}왜 그래?{/cps}"
    show nozomi uniform sad at nozomi_right
    B "{cps=30}땅콩 있잖아...{/cps}"
    M "{cps=27.5}아. 맞다.{/cps}"
    "{cps=21}노조미는 어릴때부터 땅콩 알레르기가 있었다.{/cps}"
    "{cps=21}그래서 어릴적에도 땅콩이 들어간 음식은 항상 피했었지.{/cps}"
    M "{cps=27.5}그건 먹지마. 다른 반찬 먹어.{/cps}"
    show nozomi uniform confident at nozomi_right
    B "{cps=30}당연하지!{/cps}"
    # 지나가던 선생님이 두 사람의 식판을 바라봄
    $ story_bgm("tension")
    "선생님" "{cps=25}어이~ 츠키시로!{/cps}"
    "선생님" "{cps=25}왜 반찬을 남기려고 그래?{/cps}"
    # 노조미가 당황한 표정
    show nozomi uniform flustered at nozomi_right
    B "{cps=30}아... 선생님. 저 그게...{/cps}"
    "선생님" "{cps=25}편식하면 안되지~ 골고루 먹어야 건강해지는거야.{/cps}"
    show nozomi uniform annoyed at nozomi_right
    B "{cps=30}아니 그게 아니라...{/cps}"
    "선생님" "{cps=25}한 개 정도는 괜찮잖아. 자, 먹어봐.{/cps}"
    # 선생님이 노조미에게 땅콩을 권함
    # 노조미가 난처해하는 표정
    show nozomi uniform worried at nozomi_center
    "{cps=21}잠깐만...{/cps}"
    "{cps=21}저거 먹으면 안되는데?{/cps}"
    menu:
        "선생님을 막고 노조미 대신 단호하게 말한다.":
            $ renpy.block_rollback()
            $ v2_gain("B", 3)
            $ renpy.block_rollback()
            call v2_c2_b_success
        "그 땅콩은 내꺼라고 말한다.":
            $ renpy.block_rollback()
            $ v2_gain("B", 1)
            $ renpy.block_rollback()
            call v2_c2_b_normal
    $ story_clear_fx()
    return

label v2_c2_b_success:
    # [C02-B 성공] 센토가 노조미를 대신해 항의함
    # 센토가 급하게 자리에서 일어남
    # 화면 살짝 흔들림
    M "{cps=40}선생님! 잠깐만요!{/cps}"
    # 노조미가 크게 놀라는 표정
    show nozomi uniform surprised at nozomi_center
    B "{cps=30}[player_given_name!q]...?{/cps}"
    "선생님" "{cps=25}어어? 왜 그래?{/cps}"
    M "{cps=27.5}얘 땅콩 알레르기 있어요.{/cps}"
    "선생님" "{cps=25}어...?{/cps}"
    M "{cps=27.5}먹으면 안되는 음식인데 계속 먹으라고 하시면 어떡해요?{/cps}"
    M "{cps=27.5}먹었다가 문제 생기면 책임지실거예요?{/cps}"
    # 잠시 정적
    # 노조미가 놀란 표정으로 센토를 바라봄
    "선생님" "{cps=25}아이고... 알레르기가 있었구나.{/cps}"
    "선생님" "{cps=25}미안하다. 선생님이 먼저 물어봤어야 했는데.{/cps}"
    show nozomi uniform flustered at nozomi_center
    B "{cps=30}아... 네... 괜찮아요.{/cps}"
    "선생님" "{cps=25}그래. 그건 먹지 말고 다른 반찬 먹어.{/cps}"
    # 선생님이 떠남
    # 센토가 다시 자리에 앉음
    M "{cps=27.5}에휴...{/cps}"
    M "{cps=27.5}괜찮아?{/cps}"
    # 노조미가 멍하니 센토를 바라봄
    show nozomi uniform question at nozomi_center
    B "{cps=15}...{/cps}"
    M "{cps=27.5}노조미?{/cps}"
    # 노조미가 화들짝 놀라는 표정
    show nozomi uniform flustered at nozomi_center
    B "{cps=30}ㅇ...어!{/cps}"
    show nozomi uniform flustered at nozomi_center
    B "{cps=30}괜찮아! 괜찮지 당연히!{/cps}"
    M "{cps=27.5}다행이네.{/cps}"
    M "{cps=27.5}다음부터는 알레르기 있다고 제대로 말해.{/cps}"
    # 노조미가 살짝 시무룩한 표정
    show nozomi uniform sad at nozomi_center
    B "{cps=30}말하려고 했는데...{/cps}"
    # 노조미가 얼굴을 붉히며 시선을 피함
    show nozomi uniform shy at nozomi_center
    B "{cps=10}...고마워.{/cps}"
    M "{cps=27.5}뭐라고?{/cps}"
    show nozomi uniform shy at nozomi_center
    B "{cps=30}고맙다고!!{/cps}"
    M "{cps=27.5}으악! 알았어!{/cps}"
    # 노조미가 부끄러워하며 인상을 씀
    show nozomi uniform shy at nozomi_center
    B "{cps=30}너는 꼭 두번 말하게 하더라!{/cps}"
    # 노조미가 살짝 미소 지음
    show nozomi uniform smile at nozomi_center
    B "{cps=20}아직도 기억하고 있었구나...{/cps}"
    M "{cps=27.5}응? 땅콩 알레르기?{/cps}"
    M "{cps=27.5}몇년을 알고 지냈는데 그걸 잊어버리겠냐?{/cps}"
    # 노조미의 얼굴이 더욱 빨개짐
    show nozomi uniform surprised at nozomi_center
    B "{cps=30}!!!{/cps}"
    show nozomi uniform shy at nozomi_center
    B "{cps=10}...바보.{/cps}"
    M "{cps=27.5}아니 내가 왜?!{/cps}"
    # 노조미가 웃는 표정
    show nozomi uniform smile at nozomi_center
    B "{cps=30}히히~ 빨리 밥이나 먹어!{/cps}"
    # 식사를 마치고 급식실을 나감
    "{cps=21}뭐야...{/cps}"
    "{cps=21}아까보다 기분이 더 좋아진거 같은데?{/cps}"
    $ story_clear_fx()
    return

label v2_c2_b_normal:
    # [C02-B 일반] 땅콩이 자신의 것이라고 말하는 장면
    M "{cps=27.5}아 선생님! 그거 제꺼예요.{/cps}"
    "선생님" "{cps=25}응? 네꺼라고?{/cps}"
    M "{cps=27.5}네. 노조미는 땅콩 알레르기가 있거든요.{/cps}"
    M "{cps=27.5}제가 먹기로 한거예요.{/cps}"
    # 선생님이 머쓱해함
    "선생님" "{cps=25}아아... 그런거였어?{/cps}"
    "선생님" "{cps=25}미안하다. 그럼 맛있게 먹어라~{/cps}"
    # 선생님이 떠남
    # 노조미가 안도하는 표정
    show nozomi uniform smile at nozomi_center
    B "{cps=30}휴우...{/cps}"
    show nozomi uniform smile at nozomi_center
    B "{cps=30}고마워 [player_given_name!q]!{/cps}"
    M "{cps=27.5}뭐. 별것도 아닌데.{/cps}"
    # 노조미가 밝게 웃는 표정
    show nozomi uniform happy at nozomi_center
    B "{cps=30}히히~{/cps}"
    show nozomi uniform happy at nozomi_center
    B "{cps=30}그럼 내 땅콩은 네가 가져가!{/cps}"
    M "{cps=27.5}아니... 나도 그렇게 좋아하진 않는데...{/cps}"
    show nozomi uniform smile at nozomi_center
    B "{cps=30}에이~ 이미 네꺼라고 했잖아!{/cps}"
    M "{cps=27.5}에휴...{/cps}"
    # 노조미가 웃으며 밥을 먹음
    # 식사를 마치고 급식실을 나감
    $ story_clear_fx()
    return

label v2_b4:
    $ story_bgm("comedy")
    # [B04 공통] 방과 후 체육대회 연습
    # 방과 후 운동장 배경
    # 배경 전환: playground
    $ story_clear_fx()
    scene bg playground
    with dissolve
    # 운동장에서 학생들이 연습하는 소리
    "{cps=21}체육대회가 얼마 남지 않아서일까?{/cps}"
    "{cps=21}방과 후인데도 운동장에는 학생들이 꽤 많이 남아있다.{/cps}"
    M "{cps=27.5}다들 열심히 하네~{/cps}"
    # 멀리서 노조미의 목소리가 들림
    show nozomi sport normal at nozomi_center
    B "{cps=30}하나! 둘! 하나! 둘!{/cps}"
    show nozomi sport surprised at nozomi_center
    B "{cps=40}으악!!{/cps}"
    M "{cps=27.5}응?{/cps}"
    # 체육복을 입고 머리를 묶은 노조미 등장
    # 옆에 긴 막대기를 끼워놓고 연습 중
    "{cps=21}저 익숙한 목소리는...{/cps}"
    "{cps=21}역시나 노조미다.{/cps}"
    M "{cps=27.5}노조미. 뭐해?{/cps}"
    # 노조미가 놀라는 표정
    show nozomi sport surprised at nozomi_center
    B "{cps=30}어라? [player_given_name!q]!{/cps}"
    show nozomi sport confident at nozomi_center
    B "{cps=30}보면 몰라? 연습중이잖아!{/cps}"
    M "{cps=27.5}그건 알겠는데...{/cps}"
    M "{cps=27.5}옆에 있는 막대기는 뭐야?{/cps}"
    # 노조미가 막대기를 들어보임
    show nozomi sport confident at nozomi_center
    B "{cps=30}내 연습 파트너!{/cps}"
    M "{cps=5}...{/cps}"
    "{cps=21}이 녀석은 도대체 무슨 생각을 하는걸까?{/cps}"
    M "{cps=27.5}막대기랑 2인 3각을 한다고?{/cps}"
    show nozomi sport smile at nozomi_center
    B "{cps=30}같이 연습할 사람이 없으니까 어쩔 수 없잖아!{/cps}"
    show nozomi sport confident at nozomi_center
    B "{cps=30}내가 얼마나 열심히 연구해서 만든건데!{/cps}"
    # 노조미가 뿌듯한 표정
    M "{cps=27.5}그 시간에 연습할 사람을 구하는게 낫지 않았을까...?{/cps}"
    # 노조미가 인상을 씀
    show nozomi sport annoyed at nozomi_center
    B "{cps=30}시끄러워!{/cps}"
    # 노조미가 다시 연습하려다 휘청거림
    # 가벼운 화면 흔들림
    show nozomi sport surprised at nozomi_center
    B "{cps=30}으악!{/cps}"
    "{cps=21}아무리 봐도 저건 연습이 아닌거 같은데...{/cps}"
    menu:
        "막대기보단 내가 낫겠지. 도와줄게.":
            $ renpy.block_rollback()
            $ v2_gain("B", 3)
            $ renpy.block_rollback()
            call v2_b4_success
        "혼자서 잘 해봐!":
            $ renpy.block_rollback()
            call v2_b4_normal
    $ story_clear_fx()
    return

label v2_b4_success:
    # [B04 성공] 노조미와 함께 2인 3각 연습
    M "{cps=27.5}에휴... 내가 도와줄게.{/cps}"
    # 노조미가 크게 기뻐하는 표정
    show nozomi sport happy at nozomi_center
    B "{cps=30}진짜?!{/cps}"
    M "{cps=27.5}그래. 막대기보단 내가 낫겠지.{/cps}"
    show nozomi sport happy at nozomi_center
    B "{cps=30}히히~ 역시 [aisuru_name_with('야', '이야')!q]!{/cps}"
    # 막대기를 치우고 2인 3각 연습 준비
    # 두 사람이 나란히 서 있는 특수 이미지 후보
    show nozomi sport normal at nozomi_center
    B "{cps=30}내가 하나 하면 이쪽 발, 둘 하면 저쪽 발이야!{/cps}"
    M "{cps=27.5}알았어 알았어.{/cps}"
    show nozomi sport normal at nozomi_center
    B "{cps=30}하나! 둘! 하나...{/cps}"
    # 두 사람이 발을 맞추지 못해 부딪침
    # 화면 흔들림
    M "{cps=40}윽!{/cps}"
    show nozomi sport surprised at nozomi_center
    B "{cps=40}악!{/cps}"
    show nozomi sport annoyed at nozomi_center
    B "{cps=30}아잇! [player_given_name!q]! 그쪽 발이 아니잖아!{/cps}"
    M "{cps=27.5}네가 갑자기 빨라졌잖아!{/cps}"
    show nozomi sport normal at nozomi_center
    B "{cps=30}다시!{/cps}"
    # 다시 연습 시작
    show nozomi sport normal at nozomi_center
    B "{cps=30}하나! 둘! 하나! 둘!{/cps}"
    # 다시 부딪침
    # 화면 흔들림
    M "{cps=40}아악!{/cps}"
    show nozomi sport surprised at nozomi_center
    B "{cps=40}으윽!{/cps}"
    M "{cps=27.5}노조미! 잠깐만!{/cps}"
    M "{cps=27.5}이러다가 체육대회 전에 둘 다 보건실 가겠어!{/cps}"
    # 노조미가 웃는 표정
    show nozomi sport smile at nozomi_center
    B "{cps=30}푸하하하!{/cps}"
    show nozomi sport confident at nozomi_center
    B "{cps=30}너 왜 이렇게 못해?!{/cps}"
    M "{cps=27.5}너도 만만치 않거든?!{/cps}"
    # 시간이 흐르며 두 사람의 호흡이 맞기 시작함
    "{cps=21}몇번이고 실패를 반복한 끝에...{/cps}"
    "{cps=21}드디어 조금씩 호흡이 맞기 시작했다.{/cps}"
    show nozomi sport happy at nozomi_center
    B "{cps=30}오오! [player_given_name!q]! 된다 된다!{/cps}"
    M "{cps=27.5}그러게!{/cps}"
    # 연습 종료
    # 노을이 지는 운동장 배경
    # 땀을 흘리며 웃는 노조미
    show nozomi sport smile at nozomi_center
    B "{cps=30}하아... 하아...{/cps}"
    show nozomi sport smile at nozomi_center
    B "{cps=30}힘들다아~{/cps}"
    M "{cps=27.5}이야... 운동 제대로 했네.{/cps}"
    # 노조미가 소매로 이마의 땀을 닦음
    # 자신의 체육복을 바라봄
    show nozomi sport question at nozomi_center
    B "{cps=30}아...{/cps}"
    # 노조미가 살짝 부끄러워하는 표정
    show nozomi sport shy at nozomi_center
    B "{cps=20}[player_given_name!q].{/cps}"
    M "{cps=27.5}응?{/cps}"
    show nozomi sport question at nozomi_center
    B "{cps=20}나 혹시... 땀냄새 나?{/cps}"
    M "{cps=27.5}갑자기?{/cps}"
    # 노조미가 시선을 피함
    show nozomi sport flustered at nozomi_center
    B "{cps=30}아니! 그냥...{/cps}"
    show nozomi sport flustered at nozomi_center
    B "{cps=20}아까부터 계속 붙어서 연습했으니까...{/cps}"
    menu:
        "그러게. 어디서 퀴퀴한 냄새가 나더라.":
            $ renpy.block_rollback()
            $ v2_gain("B", -2)
            $ renpy.block_rollback()
            call v2_b4_tease
        "땀냄새? 향기 나는데?":
            $ renpy.block_rollback()
            $ v2_gain("B", 2)
            $ renpy.block_rollback()
            call v2_b4_compliment
    $ story_clear_fx()
    return

label v2_b4_tease:
    # [B04 부정] 노조미를 놀리는 선택지
    M "{cps=27.5}그러게. 아까부터 어디서 퀴퀴한 냄새가 나더라~{/cps}"
    # 노조미가 충격받은 표정
    show nozomi sport surprised at nozomi_center
    B "{cps=30}!!!{/cps}"
    # 노조미가 얼굴을 붉히며 화냄
    show nozomi sport shy at nozomi_center
    B "{cps=40}야아아!!{/cps}"
    show nozomi sport annoyed at nozomi_center
    B "{cps=30}그걸 꼭 그렇게 말해야돼?!{/cps}"
    M "{cps=27.5}하하하! 장난이야 장난!{/cps}"
    # 노조미가 볼을 부풀리며 인상을 씀
    show nozomi sport annoyed at nozomi_center
    B "{cps=30}됐어!{/cps}"
    show nozomi sport sad at nozomi_center
    B "{cps=30}너랑 다시는 연습 안해!{/cps}"
    M "{cps=27.5}에이~ 미안하다니까?{/cps}"
    show nozomi sport annoyed at nozomi_center
    B "{cps=30}흥!!{/cps}"
    # 노조미가 짐을 챙겨 떠남
    "{cps=21}...{/cps}"
    "{cps=21}장난이 조금 심했나?{/cps}"
    $ story_clear_fx()
    return

label v2_b4_compliment:
    # [B04 긍정] 노조미를 안심시키는 선택지
    M "{cps=27.5}땀냄새?{/cps}"
    M "{cps=27.5}향기 나는데?{/cps}"
    # 노조미가 크게 놀라는 표정
    show nozomi sport surprised at nozomi_center
    B "{cps=30}!!!{/cps}"
    show nozomi sport flustered at nozomi_center
    B "{cps=3}ㅁㅁ...{/cps}{w=0.3}{cps=30}뭐?{/cps}"
    M "{cps=27.5}딱히 이상한 냄새는 안난다고.{/cps}"
    M "{cps=27.5}뭐 그렇게 신경써?{/cps}"
    # 노조미가 얼굴을 붉히며 시선을 피함
    show nozomi sport shy at nozomi_center
    B "{cps=30}아니... 뭐...{/cps}"
    show nozomi sport flustered at nozomi_center
    B "{cps=20}그냥 물어본거야...{/cps}"
    M "{cps=27.5}그래?{/cps}"
    # 노조미가 고개를 숙임
    show nozomi sport smile at nozomi_center
    B "{cps=10}...고마워.{/cps}"
    M "{cps=27.5}응?{/cps}"
    # 노조미가 당황하며 큰소리로 말함
    show nozomi sport flustered at nozomi_center
    B "{cps=30}연습 도와줘서 고맙다고!!{/cps}"
    M "{cps=27.5}아아~ 그거?{/cps}"
    M "{cps=27.5}다음에 또 도와줄게.{/cps}"
    # 노조미가 부끄러워하며 웃는 표정
    show nozomi sport shy at nozomi_center
    B "{cps=30}히히... 약속한거다?{/cps}"
    M "{cps=27.5}그래그래.{/cps}"
    # 노조미가 짐을 챙김
    show nozomi sport happy at nozomi_center
    B "{cps=30}그럼 내일 봐!{/cps}"
    M "{cps=27.5}응. 조심해서 가!{/cps}"
    # 노조미가 손을 흔들며 떠남
    "{cps=21}뭐...{/cps}"
    "{cps=21}가끔은 이렇게 운동하는것도 나쁘지 않네.{/cps}"
    $ story_clear_fx()
    return

label v2_b4_normal:
    # [B04 거절] 노조미를 혼자 연습하게 둠
    M "{cps=27.5}그래~ 혼자서 잘 해봐!{/cps}"
    # 노조미가 시무룩해하는 표정
    show nozomi sport sad at nozomi_center
    B "{cps=30}에에...{/cps}"
    show nozomi sport sad at nozomi_center
    B "{cps=30}안 도와주는거야?{/cps}"
    M "{cps=27.5}오늘은 좀 피곤해서.{/cps}"
    M "{cps=27.5}다음에 도와줄게.{/cps}"
    show nozomi sport sad at nozomi_center
    B "{cps=20}힝...{/cps}"
    # 노조미가 막대기를 다시 들어올림
    show nozomi sport annoyed at nozomi_center
    B "{cps=30}흥! 나한테는 얘가 있으니까 괜찮아!{/cps}"
    M "{cps=27.5}그래... 둘이 열심히 해봐.{/cps}"
    # 센토가 운동장을 떠남
    show nozomi sport normal at nozomi_center
    B "{cps=30}하나! 둘! 하나...{/cps}"
    show nozomi sport surprised at nozomi_center
    B "{cps=40}으악!!{/cps}"
    "{cps=21}...{/cps}"
    "{cps=21}괜찮겠지?{/cps}"
    $ story_clear_fx()
    return

label v2_sports:
    $ story_bgm("activity")
    # [체육대회 공통] 체육대회 시작
    # 만국기와 천막이 설치된 운동장 배경
    # 배경 전환: sports_festival
    $ story_clear_fx()
    scene bg sports_festival
    with dissolve
    # 학생들의 환호성
    # 활기찬 체육대회 BGM
    "{cps=21}드디어 체육대회 당일이다!{/cps}"
    "{cps=21}평소에는 조용했던 운동장이 학생들의 함성으로 가득하다.{/cps}"
    "선생님" "{cps=25}지금부터 체육대회를 시작하겠습니다!{/cps}"
    # 학생들의 환호성 및 박수 소리
    M "{cps=27.5}으아~ 오늘은 수업 안한다!{/cps}"
    # 현재 호감도에 따라 메인 히로인 결정
    $ v2_focus = v2_higher()
    if v2_focus == "A":
        call v2_sports_a
        $ v2_gain("A", 4)
        $ renpy.block_rollback()
    else:
        call v2_sports_b
        $ v2_gain("B", 4)
        $ renpy.block_rollback()
    $ story_clear_fx()
    return

label v2_sports_a:
    $ story_bgm("activity")
    # [체육대회-A] 코코네 전용 스토리
    # 체육대회 운동장 배경
    # 학생들의 환호성 및 활기찬 BGM
    "{cps=21}어디보자... 코코네가 어디있으려나?{/cps}"
    # 주변을 둘러보는 연출
    M "{cps=27.5}오! 저기 있다!{/cps}"
    M "{cps=27.5}코코네~!!{/cps}"
    # 체육복을 입은 코코네 등장
    # 놀란 표정에서 웃는 표정으로 전환
    hide A_smiling
    hide v2_a
    show kokone sport happy at kokone_left
    A "{cps=24}어머. [player_given_name!q] 씨!{/cps}"
    show kokone sport happy at kokone_left
    A "{cps=24}여기까지 무슨 일이세요?{/cps}"
    M "{cps=27.5}그냥 같이 돌아다니고 싶어서 왔어.{/cps}"
    # 코코네가 살짝 놀라는 표정
    show kokone sport surprised at kokone_left
    A "{cps=24}저랑요?{/cps}"
    M "{cps=27.5}응. 혹시 바빠?{/cps}"
    # 코코네가 미소 짓는 표정
    show kokone sport happy at kokone_left
    A "{cps=24}아뇨~ 마침 저도 심심하던 참이었어요.{/cps}"
    show kokone sport happy at kokone_left
    A "{cps=24}같이 가요!{/cps}"
    # 두 사람이 운동장을 돌아다님
    "{cps=21}평소에는 교복을 입은 모습만 봐서 그런가?{/cps}"
    "{cps=21}오늘따라 코코네가 조금 새롭게 느껴진다.{/cps}"
    show kokone sport happy at kokone_left
    A "{cps=24}[player_given_name!q] 씨?{/cps}"
    M "{cps=27.5}응?{/cps}"
    # 코코네가 의아해하는 표정
    show kokone sport question at kokone_left
    A "{cps=24}아까부터 뭘 그렇게 쳐다보세요?{/cps}"
    M "{cps=3}ㅇ..{/cps}{w=0.3}{cps=27.5}아니! 아무것도 아니야!{/cps}"
    show kokone sport question at kokone_left
    A "{cps=24}흐음~?{/cps}"
    # 코코네가 장난스럽게 미소 지음
    show kokone sport happy at kokone_left
    A "{cps=24}수상하시네요~{/cps}"
    M "{cps=27.5}아니라니까!{/cps}"
    # 경기 안내 방송
    "방송" "{cps=25}잠시 후 달리기 경기가 시작됩니다. 참가 학생들은 출발선으로 모여주시기 바랍니다.{/cps}"
    # 코코네가 놀라는 표정
    show kokone sport surprised at kokone_left
    A "{cps=24}앗! 벌써 시간이 이렇게 됐네요.{/cps}"
    M "{cps=27.5}코코네도 달리기 나가?{/cps}"
    show kokone sport surprised at kokone_left
    A "{cps=24}네!{/cps}"
    show kokone sport surprised at kokone_left
    A "{cps=24}제가 운동도 꽤 잘한다는 사실을 보여드리죠!{/cps}"
    # 코코네가 자신만만한 표정
    M "{cps=27.5}오오~ 기대하겠어!{/cps}"
    show kokone sport happy at kokone_left
    A "{cps=24}후훗~ 응원해주세요!{/cps}"
    # 코코네가 출발선으로 이동
    # 달리기 경기장 배경
    "선생님" "{cps=25}준비~{/cps}"
    # 출발 호루라기
    # 학생들의 환호성
    # 달리는 코코네 이미지
    M "{cps=40}코코네! 화이팅!!{/cps}"
    "{cps=21}오오...{/cps}"
    "{cps=21}생각보다 엄청 빠른데?{/cps}"
    "{cps=21}공부도 잘하고 노래도 잘하고 운동까지 잘하다니...{/cps}"
    "{cps=21}도대체 못하는게 뭐지?{/cps}"
    # 달리던 코코네가 발을 헛디딤
    # 코코네가 크게 놀라는 표정
    show kokone sport surprised at kokone_left
    A "{cps=24}흐...{w=0.3} ㅇ..{w=0.3} 어...{w=0.3} 안돼..!!{/cps}"
    # 넘어지는 효과음
    # 화면 흔들림
    $ story_stop(fade=0.2)
    # BGM 중단
    M "{cps=40}코코네!!{/cps}"
    # 센토가 코코네에게 달려감
    # 운동장에 주저앉아 아파하는 코코네
    M "{cps=27.5}코코네! 괜찮아?!{/cps}"
    show kokone sport surprised at kokone_left
    A "{cps=24}아야야...{w=0.3} 아파!{/cps}"
    M "{cps=27.5}어디 다쳤어?{/cps}"
    show kokone sport surprised at kokone_left
    A "{cps=10}으...{/cps}{w=0.3}{cps=24}괜찮아요... 그냥 발을 헛디뎠을 뿐이에요.{/cps}"
    "{cps=21}코코네의 무릎에는 넘어지면서 생긴 상처가 있었다.{/cps}"
    M "{cps=27.5}다쳤잖아!{/cps}"
    # 코코네가 일어나려고 함
    show kokone sport surprised at kokone_left
    A "{cps=24}이 정도는 괜찮...{/cps}"
    show kokone sport surprised at kokone_left
    A "{cps=24}아야!{/cps}"
    M "{cps=27.5}아니... 무리하지 말고!{/cps}"
    # 선생님이 다가와 상태를 확인함
    "선생님" "{cps=25}마시로, 괜찮니? 보건실에 가서 치료받자.{/cps}"
    M "{cps=27.5}제가 데려갈게요!{/cps}"
    # 센토가 코코네 앞에 등을 돌리고 앉음
    M "{cps=27.5}자. 업혀.{/cps}"
    # 코코네가 크게 놀라는 표정
    show kokone sport surprised at kokone_left
    A "{cps=24}네...?{/cps}"
    M "{cps=27.5}보건실까지 데려다줄게.{/cps}"
    # 코코네가 얼굴을 붉힘
    show kokone sport shy at kokone_left
    A "{cps=3}ㅇㅇ...{/cps}{w=0.3}{cps=24}업히라구요?!{/cps}"
    M "{cps=27.5}응. 걸어가기 힘들잖아.{/cps}"
    show kokone sport shy at kokone_left
    A "{cps=24}하... 하지만...{/cps}"
    M "{cps=27.5}괜찮아. 천천히 가면 돼.{/cps}"
    # 코코네가 잠시 망설임
    show kokone sport shy at kokone_left
    A "{cps=10}그럼... 실례할게요...{/cps}"
    # 코코네를 업고 이동하는 장면
    # 학교 복도 배경으로 전환
    # 배경 전환: hallway
    $ story_clear_fx()
    scene bg hallway
    with dissolve
    hide A_smiling
    hide v2_a
    show kokone sport normal at kokone_left
    A "{cps=20}...{/cps}"
    M "{cps=27.5}괜찮아? 많이 아파?{/cps}"
    show kokone sport normal at kokone_left
    A "{cps=24}아뇨... 괜찮아요.{/cps}"
    # 코코네가 부끄러워하며 고개를 숙임
    show kokone sport sad at kokone_left
    A "{cps=10}그냥... 조금 부끄러워서...{/cps}"
    M "{cps=27.5}응? 뭐라고?{/cps}"
    show kokone sport sad at kokone_left
    A "{cps=30}아무것도 아니에요!{/cps}"
    call v2_sports_a_infirmary
    # 보건실에서 치료를 마친 후
    # 선생님에게 상태를 확인받고 운동장으로 복귀
    # 잠시 시간이 흐르는 연출
    call v2_sports_a_mission
    $ story_clear_fx()
    return

label v2_sports_a_infirmary:
    $ story_bgm("warm")
    # [체육대회-A] 보건실
    # 보건실 배경
    # 배경 전환: heal_room
    $ story_clear_fx()
    scene bg heal_room
    with dissolve
    # 조용한 분위기의 BGM
    M "{cps=27.5}저기...{w=0.3} 아무도 안 계세요..?{/cps}"
    # 잠시 정적
    "{cps=21}하필 선생님이 없다니...{/cps}"
    "{cps=21}체육대회 때문에 운동장에 나가신건가?{/cps}"
    M "{cps=27.5}일단 여기 앉아봐.{/cps}"
    # 침대에 앉아있는 코코네
    # 살짝 아파하는 표정
    hide A_smiling
    hide v2_a
    show kokone sport normal at kokone_left
    A "{cps=24}네...{/cps}"
    # 센토가 구급용품을 찾음
    # 서랍을 여는 효과음
    M "{cps=27.5}어디보자...{/cps}"
    M "{cps=27.5}아! 여기 있다.{/cps}"
    "{cps=21}구급상자 안에서 필요한 치료용품을 발견했다.{/cps}"
    M "{cps=27.5}코코네. 상처부터 확인하자.{/cps}"
    show kokone sport normal at kokone_left
    A "{cps=24}으응...{/cps}"
    # 코코네가 난처해하는 표정
    menu:
        "괜찮다면 내가 치료를 도와줄게.":
            $ renpy.block_rollback()
            $ v2_gain("A", 2)
            $ renpy.block_rollback()
            call v2_sports_a_heal_success
        "코코네에게 약을 건네준다.":
            $ renpy.block_rollback()
            call v2_sports_a_heal_normal
    $ story_clear_fx()
    return

label v2_sports_a_heal_success:
    # [보건실-A 성공] 센토가 치료를 도와줌
    M "{cps=27.5}혼자 하기 힘들면 내가 도와줄까?{/cps}"
    # 코코네가 살짝 놀라는 표정
    hide A_smiling
    hide v2_a
    show kokone sport surprised at kokone_left
    A "{cps=24}[player_given_name!q] 씨가요...?{/cps}"
    M "{cps=27.5}응. 괜찮다면 말이야.{/cps}"
    # 코코네가 잠시 망설이다가 고개를 끄덕임
    show kokone sport surprised at kokone_left
    A "{cps=24}그럼... 부탁드릴게요.{/cps}"
    M "{cps=27.5}잠깐. 스타킹 때문에 상처가 잘 안보이네.{/cps}"
    M "{cps=27.5}코코네. 치료하려면 스타킹을 잠시 벗어야 할 것 같은데, 괜찮겠어?{/cps}"
    # 코코네가 당황하는 표정
    show kokone sport shy at kokone_left
    A "{cps=24}네...? 아... 그렇네요.{/cps}"
    show kokone sport shy at kokone_left
    A "{cps=24}잠시만 기다려주세요.{/cps}"
    # 잠시 화면 암전
    # 배경 전환: black
    $ story_clear_fx()
    scene black
    with fade
    # 코코네가 스스로 스타킹을 벗고 치료를 준비함  ##############################################################################
    # 보건실 배경으로 복귀
    # 배경 전환: heal_room
    $ story_clear_fx()
    scene bg heal_room
    with dissolve
    hide A_smiling
    hide v2_a
    show kokone sport normal at kokone_left
    A "{cps=24}됐어요. 부탁드릴게요.{/cps}"
    # 센토가 코코네의 상처를 조심스럽게 치료함
    show kokone sport normal at kokone_left
    A "{cps=24}아야...{w=0.3} 따가워요...{/cps}"
    M "{cps=27.5}미안! 많이 따갑지?{/cps}"
    show kokone sport normal at kokone_left
    A "{cps=24}으으... 괜찮아요.{/cps}"
    M "{cps=27.5}조금만 참아줘. 거의 다 됐어.{/cps}"
    show kokone sport normal at kokone_left
    A "{cps=24}네...{/cps}"
    # 치료 종료
    M "{cps=27.5}됐다! 이제 좀 괜찮아?{/cps}"
    # 코코네가 상처를 확인함
    show kokone sport normal at kokone_left
    A "{cps=24}네. 훨씬 괜찮아졌어요.{/cps}"
    # 코코네가 살짝 얼굴을 붉히며 고개를 숙임
    show kokone sport sad at kokone_left
    A "{cps=20}정말이지...{/cps}"
    M "{cps=27.5}응?{/cps}"
    show kokone sport sad at kokone_left
    A "{cps=24}이렇게까지 신경써주실 줄은 몰랐어요.{/cps}"
    M "{cps=27.5}친구가 다쳤는데 당연한거 아니야?{/cps}"
    # 코코네가 놀라는 표정
    show kokone sport surprised at kokone_left
    A "{cps=24}...{/cps}"
    # 코코네가 부끄러워하며 미소 지음
    show kokone sport shy at kokone_left
    A "{cps=20}[player_given_name!q] 씨...{/cps}"
    show kokone sport shy at kokone_left
    A "{cps=24}정말 고마워요.{/cps}"
    M "{cps=27.5}이 정도야 뭐. 별거 아니야.{/cps}"
    # 코코네가 웃는 표정
    show kokone sport happy at kokone_left
    A "{cps=24}후훗~{/cps}"
    "{cps=21}조용한 보건실에 나눠진 짧은 대화는 두 사람만으로도 방 속 온기를 채우는 데 충분했다.{/cps}"
    $ story_clear_fx()
    return

label v2_sports_a_heal_normal:
    # [보건실-A 일반] 코코네에게 약을 건네줌
    M "{cps=27.5}자. 여기 있어.{/cps}"
    hide A_smiling
    hide v2_a
    show kokone sport normal at kokone_left
    A "{cps=24}앗. 고마워요!{/cps}"
    M "{cps=27.5}혼자 할 수 있겠어?{/cps}"
    show kokone sport normal at kokone_left
    A "{cps=24}물론이죠~ 이 정도는 괜찮아요.{/cps}"
    # 코코네가 스스로 상처를 치료함
    # 잠시 시간이 흐름
    show kokone sport normal at kokone_left
    A "{cps=24}으으... 따가워라...{/cps}"
    M "{cps=27.5}괜찮아?{/cps}"
    show kokone sport normal at kokone_left
    A "{cps=24}네! 거의 다 됐어요.{/cps}"
    # 치료 종료
    # 코코네가 안도하는 표정
    show kokone sport normal at kokone_left
    A "{cps=24}휴우~ 끝났네요.{/cps}"
    M "{cps=27.5}다행이다. 다음부터는 조심해.{/cps}"
    show kokone sport normal at kokone_left
    A "{cps=24}네~ 걱정해주셔서 고마워요.{/cps}"
    # 코코네가 미소 짓는 표정
    $ story_clear_fx()
    return

label v2_sports_a_mission:
    $ story_bgm("activity")
    # [체육대회-A 공통] 미션 달리기
    # 운동장 배경
    # 배경 전환: sports_festival
    $ story_clear_fx()
    scene bg sports_festival
    with dissolve
    # 시간이 흐른 후 코코네가 회복한 상태
    # 코코네는 관중석에서 경기를 관람 중
    "방송" "{cps=25}다음 경기는 미션 달리기입니다!{/cps}"
    M "{cps=27.5}아. 벌써 내 차례네.{/cps}"
    # 코코네가 웃는 표정
    hide A_smiling
    hide v2_a
    show kokone sport happy at kokone_left
    A "{cps=24}[player_given_name!q] 씨도 나가시는군요!{/cps}"
    show kokone sport happy at kokone_left
    A "{cps=24}열심히 응원할게요!{/cps}"
    M "{cps=27.5}오오~ 그럼 무조건 1등 해야겠는데?{/cps}"
    show kokone sport happy at kokone_left
    A "{cps=24}후훗~ 기대하겠습니다!{/cps}"
    # 센토가 출발선으로 이동
    # 달리기 출발선 배경
    "선생님" "{cps=25}준비~{/cps}"
    # 잠시 정적
    # 출발 호루라기
    # 달리는 효과음
    # 배경 이동 연출
    M "{cps=40}으랏차아아!!{/cps}"
    "{cps=21}좋아! 출발은 완벽하다!{/cps}"
    # 미션 종이가 놓인 책상에 도착
    M "{cps=27.5}어디보자...{/cps}"
    # 종이를 펼치는 효과음
    # 화면 중앙에 미션 종이 표시
    "{cps=21}가장 오랫동안 보고 싶은 사람과 함께 결승선을 통과하시오.{/cps}"
    M "{cps=5}...{/cps}"
    M "{cps=27.5}뭐?{/cps}"
    "{cps=21}가장 오랫동안 보고 싶은 사람이라...{/cps}"
    # 관중석을 바라봄
    # 코코네와 노조미가 각각 앉아있음
    "{cps=21}으음...{/cps}"
    "{cps=21}아니! 지금 고민할 시간이 없잖아!{/cps}"
    menu:
        "앞으로도 계속 보고 싶은 사람... 코코네다!":
            $ renpy.block_rollback()
            $ v2_gain("A", 5)
            $ renpy.block_rollback()
            call v2_sports_a_mission_a
        "아무래도 오랜 소꿉친구인 노조미지!":
            $ renpy.block_rollback()
            $ v2_gain("B", 4)
            $ renpy.block_rollback()
            call v2_sports_a_mission_b
    $ story_clear_fx()
    return

label v2_sports_a_mission_a:
    # [체육대회-A 미션] 코코네 선택
    # 관중석 배경
    M "{cps=40}코코네에에!!{/cps}"
    # 앉아있던 코코네가 크게 놀람
    hide A_smiling
    hide v2_a
    show kokone sport normal at kokone_left
    A "{cps=24}네엣?!{/cps}"
    M "{cps=27.5}다리는 이제 괜찮아?{/cps}"
    show kokone sport normal at kokone_left
    A "{cps=24}네. 이제 괜찮은데... 왜요?{/cps}"
    M "{cps=27.5}그럼 나랑 같이 결승선까지 가줄래?{/cps}"
    # 코코네가 당황하는 표정
    show kokone sport shy at kokone_left
    A "{cps=24}저... 저랑요?!{/cps}"
    M "{cps=27.5}응! 무리하지 말고 천천히 가자!{/cps}"
    show kokone sport shy at kokone_left
    A "{cps=24}네... 넵!{/cps}"
    # 두 사람이 함께 결승선으로 이동
    # 체육복을 입고 머리카락을 휘날리는 코코네
    # 배경 이동 연출
    show kokone sport shy at kokone_left
    A "{cps=24}[player_given_name!q] 씨! 도대체 무슨 미션이길래 저를 데려가시는거예요?{/cps}"
    M "{cps=27.5}이따 알려줄게!{/cps}"
    show kokone sport shy at kokone_left
    A "{cps=24}에에~?{/cps}"
    # 코코네가 센토를 바라보는 이미지
    # 살짝 미소 짓는 표정
    "{cps=21}옆에서 함께 달리는 코코네가 나를 바라보고 있다.{/cps}"
    M "{cps=27.5}왜 그래?{/cps}"
    show kokone sport shy at kokone_left
    A "{cps=24}아무것도 아니에요~{/cps}"
    # 결승선 도착
    # 호루라기 및 학생들의 환호성
    M "{cps=27.5}도착했다!{/cps}"
    show kokone sport shy at kokone_left
    A "{cps=24}하아... 하아...{/cps}"
    M "{cps=27.5}괜찮아?{/cps}"
    show kokone sport shy at kokone_left
    A "{cps=24}네~ 괜찮아요!{/cps}"
    # 코코네가 웃는 표정
    show kokone sport happy at kokone_left
    A "{cps=24}그나저나 이제 알려주실 수 있죠?{/cps}"
    M "{cps=27.5}아. 미션?{/cps}"
    show kokone sport happy at kokone_left
    A "{cps=24}네! 아까부터 궁금했단 말이에요.{/cps}"
    # 센토가 미션 종이를 건네줌
    M "{cps=27.5}자. 직접 봐봐.{/cps}"
    # 코코네가 종이를 읽음
    show kokone sport happy at kokone_left
    A "{cps=24}어디보자...{/cps}"
    show kokone sport happy at kokone_left
    A "{cps=24}가장 오랫동안 보고 싶은 사람과 함께...{/cps}"
    # 잠시 정적
    # 코코네가 순간 굳어버림
    show kokone sport happy at kokone_left
    A "{cps=5}...{/cps}"
    # 코코네가 크게 놀라는 표정
    show kokone sport surprised at kokone_left
    A "{cps=24}!!!{/cps}"
    show kokone sport surprised at kokone_left
    A "{cps=3}ㅈㅈ...{/cps}{w=0.3}{cps=24}저요?!{/cps}"
    M "{cps=27.5}응. 코코네.{/cps}"
    # 코코네의 얼굴이 새빨개짐
    show kokone sport surprised at kokone_left
    A "{cps=24}아니... 그게...{/cps}"
    show kokone sport surprised at kokone_left
    A "{cps=24}그런 말씀을 그렇게 아무렇지도 않게 하시면...{/cps}"
    M "{cps=27.5}왜? 이상해?{/cps}"
    show kokone sport surprised at kokone_left
    A "{cps=30}이상하죠!!{/cps}"
    M "{cps=27.5}으악!{/cps}"
    # 코코네가 고개를 숙이며 부끄러워함
    show kokone sport sad at kokone_left
    A "{cps=10}정말이지...{/cps}"
    # 잠시 정적
    # 코코네가 살짝 미소 지으며 센토를 바라봄
    show kokone sport happy at kokone_left
    A "{cps=24}그럼...{/cps}"
    show kokone sport happy at kokone_left
    A "{cps=24}언제까지 저를 보고 싶으신건데요?{/cps}"
    M "{cps=27.5}응?{/cps}"
    # 코코네가 장난스럽게 미소 지음
    show kokone sport happy at kokone_left
    A "{cps=24}내일까지? 일년 뒤까지?{/cps}"
    show kokone sport happy at kokone_left
    A "{cps=24}아니면... 영원히요?{/cps}"
    M "{cps=3}ㅇㅇ...{/cps}{w=0.3}{cps=27.5}어?!{/cps}"
    # 센토가 당황함
    M "{cps=27.5}그... 그건...{/cps}"
    # 코코네가 웃는 표정
    show kokone sport happy at kokone_left
    A "{cps=24}후훗~{/cps}"
    show kokone sport happy at kokone_left
    A "{cps=24}[player_given_name!q] 씨도 당황하실 줄 아시는군요?{/cps}"
    M "{cps=27.5}아니... 갑자기 그런걸 물어보니까 그렇지!{/cps}"
    # 코코네가 부끄러워하며 미소 지음
    show kokone sport shy at kokone_left
    A "{cps=24}장난이에요~{/cps}"
    # 잠시 정적
    show kokone sport shy at kokone_left
    A "{cps=20}그래도...{/cps}"
    show kokone sport shy at kokone_left
    A "{cps=24}저를 골라주셔서 정말 고마워요.{/cps}"
    M "{cps=27.5}응... 나야말로.{/cps}"
    # 코코네가 밝게 웃음
    show kokone sport happy at kokone_left
    A "{cps=24}앞으로도 잘 부탁드려요! [player_given_name!q] 씨!{/cps}"
    # 코코네가 손을 흔들며 관중석으로 돌아감
    "{cps=21}...{/cps}"
    "{cps=21}영원히라...{/cps}"
    "{cps=21}크리스마스까지 아직 한참 남았는데...{/cps}"
    # 잔잔한 BGM
    # 운동장 배경에서 천천히 암전
    # 배경 전환: black
    $ story_clear_fx()
    scene black
    with fade
    $ story_clear_fx()
    return

label v2_sports_a_mission_b:
    # [체육대회-A 미션] 노조미 선택
    # 관중석 배경
    # 체육복을 입고 머리를 묶은 노조미
    M "{cps=40}노조미이이!!{/cps}"
    # 앉아있던 노조미가 크게 놀람
    show nozomi sport surprised at nozomi_center
    B "{cps=30}으엑?! [player_given_name!q]?!{/cps}"
    M "{cps=27.5}빨리! 나랑 같이 뛰어줘!{/cps}"
    show nozomi sport surprised at nozomi_center
    B "{cps=30}나랑?!{/cps}"
    M "{cps=27.5}그래! 빨리빨리!{/cps}"
    # 노조미가 밝게 웃으며 자리에서 일어남
    show nozomi sport happy at nozomi_center
    B "{cps=30}오오오~!!{/cps}"
    show nozomi sport happy at nozomi_center
    B "{cps=30}좋았어! 가자!!{/cps}"
    # 두 사람이 함께 달림
    # 달리는 효과음 및 배경 이동 연출
    show nozomi sport question at nozomi_center
    B "{cps=30}[player_given_name!q]! 무슨 미션인데?!{/cps}"
    M "{cps=27.5}이따 알려줄게!{/cps}"
    show nozomi sport smile at nozomi_center
    B "{cps=30}에에~? 궁금하잖아!{/cps}"
    # 노조미가 장난스럽게 웃는 표정
    show nozomi sport tease at nozomi_center
    B "{cps=30}설마 세상에서 제일 귀여운 사람 데려오기?!{/cps}"
    M "{cps=27.5}그랬으면 너한테 안왔지!{/cps}"
    show nozomi sport annoyed at nozomi_center
    B "{cps=40}야아아!!{/cps}"
    M "{cps=27.5}하하하하!{/cps}"
    # 노조미가 웃으며 속도를 높임
    show nozomi sport smile at nozomi_center
    B "{cps=30}두고봐! 내가 먼저 도착할거야!{/cps}"
    M "{cps=27.5}아니! 같이 들어가야 된다고!!{/cps}"
    # 결승선 통과
    # 호루라기 및 환호성
    "선생님" "{cps=25}1등!{/cps}"
    show nozomi sport happy at nozomi_center
    B "{cps=40}좋았어어어!!{/cps}"
    M "{cps=27.5}하아... 하아...{/cps}"
    M "{cps=27.5}너는 진짜 체력이 끝이 없냐...?{/cps}"
    show nozomi sport happy at nozomi_center
    B "{cps=30}푸하하하!{/cps}"
    show nozomi sport confident at nozomi_center
    B "{cps=30}[aisuru_name_with('가', '이')!q] 운동을 안하는거지!{/cps}"
    # 노조미가 미션 종이를 바라봄
    show nozomi sport normal at nozomi_center
    B "{cps=30}그래서! 미션이 뭔데?{/cps}"
    M "{cps=27.5}아. 맞다. 여기.{/cps}"
    # 센토가 종이를 건네줌
    # 노조미가 미션 종이를 읽음
    show nozomi sport smile at nozomi_center
    B "{cps=30}어디보자~{/cps}"
    show nozomi sport normal at nozomi_center
    B "{cps=30}가장 오랫동안 보고 싶은 사람과 함께...{/cps}"
    # 노조미가 순간 굳어버림
    show nozomi sport surprised at nozomi_center
    B "{cps=5}...{/cps}"
    # 노조미가 크게 놀라는 표정
    show nozomi sport surprised at nozomi_center
    B "{cps=3}ㅁㅁ...{/cps}{w=0.3}{cps=30}뭐어어?!{/cps}"
    M "{cps=27.5}으악! 깜짝이야!{/cps}"
    # 노조미가 얼굴을 붉히며 센토를 바라봄
    show nozomi sport shy at nozomi_center
    B "{cps=30}이거 진짜야?!{/cps}"
    M "{cps=27.5}응. 종이에 그렇게 적혀있잖아.{/cps}"
    show nozomi sport flustered at nozomi_center
    B "{cps=30}아니! 그게 아니라...{/cps}"
    # 노조미가 시선을 피하며 머뭇거림
    show nozomi sport shy at nozomi_center
    B "{cps=20}왜... 나한테 온거냐구...{/cps}"
    M "{cps=27.5}뭐... 어릴때부터 계속 같이 지냈잖아.{/cps}"
    M "{cps=27.5}앞으로도 계속 볼 사이 아니야?{/cps}"
    # 노조미의 얼굴이 더욱 빨개짐
    show nozomi sport surprised at nozomi_center
    B "{cps=30}!!!{/cps}"
    # 노조미가 부끄러워하며 웃음
    show nozomi sport shy at nozomi_center
    B "{cps=20}히히...{/cps}"
    M "{cps=27.5}왜 웃어?{/cps}"
    # 노조미가 장난스럽게 미소 지음
    show nozomi sport tease at nozomi_center
    B "{cps=30}역시~ [aisuru_name_with('는', '은')!q] 나를 계속 보고 싶은거구나?{/cps}"
    M "{cps=27.5}아니 뭐... 틀린 말은 아니지.{/cps}"
    # 노조미가 예상치 못한 대답에 당황함
    show nozomi sport flustered at nozomi_center
    B "{cps=3}ㅇㅇ...{/cps}{w=0.3}{cps=30}어?!{/cps}"
    M "{cps=27.5}응?{/cps}"
    show nozomi sport flustered at nozomi_center
    B "{cps=30}아니! 뭐... 그...{/cps}"
    # 노조미가 부끄러워하며 고개를 돌림
    show nozomi sport shy at nozomi_center
    B "{cps=20}그렇게 바로 인정하면 어떡해...{/cps}"
    M "{cps=27.5}뭐라는거야?{/cps}"
    show nozomi sport flustered at nozomi_center
    B "{cps=30}아무것도 아니거든!!{/cps}"
    # 노조미가 밝게 웃는 표정
    show nozomi sport happy at nozomi_center
    B "{cps=30}히히~{/cps}"
    show nozomi sport smile at nozomi_center
    B "{cps=30}그럼 앞으로도 나랑 계속 놀아줘야 된다?{/cps}"
    M "{cps=27.5}그래그래. 알았어.{/cps}"
    show nozomi sport happy at nozomi_center
    B "{cps=30}약속한거다!{/cps}"
    # 노조미가 신나게 손을 흔들며 떠남
    "{cps=21}정말이지...{/cps}"
    "{cps=21}어릴때나 지금이나 변한게 없는 녀석이다.{/cps}"
    # 잠시 정적
    "{cps=21}뭐... 앞으로도 변하지 않았으면 좋겠지만.{/cps}"
    # 운동장 배경에서 천천히 암전
    # 배경 전환: black
    $ story_clear_fx()
    scene black
    with fade
    $ story_clear_fx()
    return

label v2_sports_b:
    $ story_bgm("activity")
    # [체육대회-B] 노조미 전용 스토리
    # 체육대회 운동장 배경
    # 배경 전환: sports_festival
    $ story_clear_fx()
    scene bg sports_festival
    with dissolve
    show nozomi sport smile at nozomi_center
    B "{cps=30}[aisuru_name_stretched(2)!q]~!!{/cps}"
    # 체육복을 입고 머리를 묶은 노조미가 등장
    # 활짝 웃는 표정
    M "{cps=27.5}오. 노조미!{/cps}"
    "{cps=21}어라?{/cps}"
    "{cps=21}오늘따라 평소와 조금 다른 모습이다.{/cps}"
    M "{cps=27.5}머리 묶었네?{/cps}"
    # 노조미가 자신의 머리를 만짐
    show nozomi sport happy at nozomi_center
    B "{cps=30}응! 뛰어다닐때 걸리적거리잖아!{/cps}"
    # 노조미가 자신만만하게 웃는 표정
    show nozomi sport tease at nozomi_center
    B "{cps=30}어때? 오늘은 좀 운동선수 같아?{/cps}"
    M "{cps=27.5}그러게. 꽤 잘 어울리는데?{/cps}"
    # 노조미가 살짝 부끄러워하는 표정
    show nozomi sport shy at nozomi_center
    B "{cps=30}에...?{/cps}"
    show nozomi sport happy at nozomi_center
    B "{cps=30}히히~ 당연하지!{/cps}"
    # 경기 안내 방송
    "방송" "{cps=25}잠시 후 피구 경기가 시작될 예정입니다.{/cps}"
    # 노조미가 신나는 표정
    show nozomi sport happy at nozomi_center
    B "{cps=30}오오! 드디어 피구다!{/cps}"
    M "{cps=27.5}그렇게 좋아?{/cps}"
    show nozomi sport confident at nozomi_center
    B "{cps=30}당연하지! 내가 얼마나 기다렸는데!{/cps}"
    call v2_b11
    # 피구 경기 종료 후 시간이 흐름
    call v2_sports_mission
    $ story_clear_fx()
    return

label v2_b11:
    # [B11 종속 이벤트] 노조미와 피구 경기 내기
    # 노조미가 장난스럽게 웃는 표정
    show nozomi sport tease at nozomi_center
    B "{cps=30}[player_given_name!q]! 우리 내기할래?{/cps}"
    M "{cps=27.5}무슨 내기?{/cps}"
    show nozomi sport confident at nozomi_center
    B "{cps=30}이번 피구 경기에서 누가 이길지 맞추는거야!{/cps}"
    M "{cps=27.5}흐음...{/cps}"
    show nozomi sport confident at nozomi_center
    B "{cps=30}이긴 사람이 소원 하나 말하기!{/cps}"
    M "{cps=27.5}소원?{/cps}"
    show nozomi sport confident at nozomi_center
    B "{cps=30}응! 딱 하나만!{/cps}"
    menu:
        "좋아! 나중에 후회하지 마라?":
            $ renpy.block_rollback()
            $ v2_gain("B", 2)
            $ renpy.block_rollback()
            call v2_b11_success
        "내기는 됐고 열심히 응원해줄게.":
            $ renpy.block_rollback()
            call v2_b11_normal
    $ story_clear_fx()
    return

label v2_b11_success:
    # [B11 성공] 노조미의 내기를 받아들임
    # 노조미가 자신만만하게 웃는 표정
    show nozomi sport tease at nozomi_center
    B "{cps=30}오호~? 자신있나본데?{/cps}"
    M "{cps=27.5}당연하지!{/cps}"
    show nozomi sport confident at nozomi_center
    B "{cps=30}그럼 나는 우리팀이 이긴다에 건다!{/cps}"
    M "{cps=27.5}좋아. 그럼 나는 상대팀!{/cps}"
    show nozomi sport surprised at nozomi_center
    B "{cps=30}뭐어어?!{/cps}"
    show nozomi sport annoyed at nozomi_center
    B "{cps=30}친구가 나가는데 상대팀에 걸어?!{/cps}"
    M "{cps=27.5}아니... 그래야 내기가 성립하잖아!{/cps}"
    show nozomi sport annoyed at nozomi_center
    B "{cps=30}흥! 두고봐!{/cps}"
    # 피구 경기장 배경
    # 배경 전환: sports_festival
    $ story_clear_fx()
    scene bg sports_festival
    with dissolve
    # 호루라기 소리
    # 피구 경기 진행
    # 공이 바닥에 튀기는 소리
    # 학생들의 환호성
    "{cps=21}그렇게 시작된 피구 경기.{/cps}"
    "{cps=21}...{/cps}"
    "{cps=21}큰일났다.{/cps}"
    "{cps=21}노조미가 생각보다 너무 잘한다!{/cps}"
    show nozomi sport confident at nozomi_center
    B "{cps=40}으랏차아아!!{/cps}"
    # 공을 던지는 효과음
    # 학생들의 환호성
    M "{cps=27.5}저 녀석...{/cps}"
    M "{cps=27.5}어릴때부터 운동 하나는 기가 막히게 잘했지...{/cps}"
    # 경기 종료 호루라기
    "선생님" "{cps=25}경기 종료!{/cps}"
    # 노조미 팀의 승리
    # 환호성
    show nozomi sport happy at nozomi_center
    B "{cps=40}이겼다아아!!{/cps}"
    M "{cps=27.5}아... 망했다.{/cps}"
    # 노조미가 센토에게 뛰어옴
    # 의기양양한 표정
    show nozomi sport confident at nozomi_center
    B "{cps=30}[aisuru_name_stretched(1)!q]~?{/cps}"
    M "{cps=27.5}...왜.{/cps}"
    show nozomi sport confident at nozomi_center
    B "{cps=30}누가 이겼더라~?{/cps}"
    M "{cps=27.5}너...{/cps}"
    show nozomi sport confident at nozomi_center
    B "{cps=30}누가 소원을 들어줘야 되더라~?{/cps}"
    M "{cps=27.5}나...{/cps}"
    # 노조미가 크게 웃음
    show nozomi sport happy at nozomi_center
    B "{cps=30}푸하하하!{/cps}"
    M "{cps=27.5}그래서 소원이 뭔데?{/cps}"
    # 노조미가 잠시 고민하는 표정
    show nozomi sport normal at nozomi_center
    B "{cps=30}흐음...{/cps}"
    # 노조미가 살짝 미소 지음
    show nozomi sport smile at nozomi_center
    B "{cps=30}이따 미션 달리기 있잖아?{/cps}"
    M "{cps=27.5}응. 그게 왜?{/cps}"
    show nozomi sport smile at nozomi_center
    B "{cps=30}나랑 같이 뛰어줘!{/cps}"
    M "{cps=27.5}그게 소원이야?{/cps}"
    show nozomi sport smile at nozomi_center
    B "{cps=30}응!{/cps}"
    show nozomi sport smile at nozomi_center
    B "{cps=30}미션에 사람이 필요하면 꼭 나한테 와야돼!{/cps}"
    M "{cps=27.5}뭐... 그정도야 어렵지 않지.{/cps}"
    # 노조미가 밝게 웃는 표정
    show nozomi sport happy at nozomi_center
    B "{cps=30}히히~ 약속한거다!{/cps}"
    $ v2_sports_promise = True
    $ story_clear_fx()
    return

label v2_b11_normal:
    # [B11 거절] 내기 대신 노조미를 응원함
    M "{cps=27.5}내기는 됐고 열심히 응원해줄게.{/cps}"
    # 노조미가 시무룩해하는 표정
    show nozomi sport sad at nozomi_center
    B "{cps=30}에에~ 재미없어!{/cps}"
    M "{cps=27.5}괜히 이상한 소원 들어주게 될까봐 무섭거든.{/cps}"
    # 노조미가 인상을 씀
    show nozomi sport annoyed at nozomi_center
    B "{cps=30}내가 뭐 이상한거 시킬 사람으로 보여?!{/cps}"
    M "{cps=27.5}응.{/cps}"
    show nozomi sport annoyed at nozomi_center
    B "{cps=30}야!!{/cps}"
    # 피구 경기 시작
    # 경기 진행 및 종료
    # 노조미 팀 승리
    # 노조미가 신나게 뛰어옴
    show nozomi sport happy at nozomi_center
    B "{cps=30}[player_given_name!q]! 봤어봤어?!{/cps}"
    M "{cps=27.5}봤어. 엄청 잘하던데?{/cps}"
    # 노조미가 뿌듯한 표정
    show nozomi sport happy at nozomi_center
    B "{cps=30}히히~ 당연하지!{/cps}"
    M "{cps=27.5}내기 안하길 잘했네...{/cps}"
    show nozomi sport sad at nozomi_center
    B "{cps=30}흥~ 아쉽다!{/cps}"
    # 노조미가 살짝 미소 지음
    show nozomi sport confident at nozomi_center
    B "{cps=30}그럼 이따 미션 달리기도 열심히 해!{/cps}"
    M "{cps=27.5}그래!{/cps}"
    $ v2_sports_promise = False
    $ story_clear_fx()
    return

label v2_sports_mission:
    $ story_bgm("activity")
    # [체육대회-B 공통] 미션 달리기
    # 달리기 출발선 배경
    # 배경 전환: sports_festival
    $ story_clear_fx()
    scene bg sports_festival
    with dissolve
    "방송" "{cps=25}다음 경기는 미션 달리기입니다!{/cps}"
    "{cps=21}미션 달리기.{/cps}"
    "{cps=21}달리던 도중 미션이 적힌 종이를 받아, 해당 미션을 수행하고 결승선까지 달리는 경기다.{/cps}"
    M "{cps=27.5}제발 쉬운거 걸려라...{/cps}"
    # 출발선에서 준비
    "선생님" "{cps=25}준비~{/cps}"
    # 잠시 정적
    # 출발 호루라기
    # 달리는 효과음
    # 배경 이동 연출
    "{cps=21}출발이다!{/cps}"
    M "{cps=27.5}으랏차!{/cps}"
    # 미션 종이가 놓인 책상에 도착
    # 종이 펼치는 효과음
    M "{cps=27.5}어디보자...{/cps}"
    # 화면 중앙에 미션 종이 이미지 표시
    # 종이에 적힌 문구: 가장 소중한 사람과 함께 결승선을 통과하시오.
    "{cps=21}가장 소중한 사람과 함께 결승선을 통과하시오.{/cps}"
    M "{cps=27.5}...뭐?{/cps}"
    "{cps=21}이게 무슨 미션이야?!{/cps}"
    "{cps=21}아니 잠깐만...{/cps}"
    # 관중석을 바라봄
    # 관중석에 앉아있는 코코네와 노조미
    if v2_sports_promise:
        "{cps=21}노조미와 같이 뛰기로 약속하긴 했는데...{/cps}"
    "{cps=21}가장 소중한 사람이라...{/cps}"
    "{cps=21}으으... 고민할 시간이 없다!{/cps}"
    menu:
        "노조미와 함께 달린다.":
            $ renpy.block_rollback()
            $ v2_gain("B", 5)
            $ renpy.block_rollback()
            call v2_sports_mission_b
        "코코네와 함께 달린다.":
            $ renpy.block_rollback()
            $ v2_gain("A", 4)
            $ renpy.block_rollback()
            if v2_sports_promise:
                $ v2_gain("B", -3)
                $ renpy.block_rollback()
            call v2_sports_mission_a
    $ story_clear_fx()
    return

label v2_sports_mission_b:
    # [미션 달리기-B] 노조미와 함께 달림
    # 관중석 배경
    # 앉아서 경기를 구경하는 노조미
    M "{cps=40}노조미이이!!{/cps}"
    # 노조미가 놀라는 표정
    show nozomi sport surprised at nozomi_center
    B "{cps=30}어? [player_given_name!q]?!{/cps}"
    M "{cps=27.5}빨리빨리! 나랑 같이 뛰어줘!{/cps}"
    # 노조미가 자리에서 벌떡 일어남
    show nozomi sport smile at nozomi_center
    B "{cps=30}오오오~!!{/cps}"
    if v2_sports_promise:
        show nozomi sport confident at nozomi_center
        B "{cps=30}역시 약속 지킬줄 알았다구!{/cps}"
    else:
        show nozomi sport happy at nozomi_center
        B "{cps=30}히히~ 나한테 온거야?!{/cps}"
    M "{cps=27.5}그래! 빨리 가자!{/cps}"
    # 두 사람이 운동장을 함께 달림
    # 머리를 묶고 활짝 웃으며 달리는 노조미 이미지
    # 배경 이동 및 달리는 효과음
    show nozomi sport happy at nozomi_center
    B "{cps=30}[player_given_name!q]! 더 빨리!{/cps}"
    M "{cps=27.5}으아아! 나도 최선을 다하고 있다고!{/cps}"
    show nozomi sport confident at nozomi_center
    B "{cps=30}저기 결승선이다!{/cps}"
    # 학생들의 응원 소리
    # 달리기 속도가 빨라지는 연출
    show nozomi sport confident at nozomi_center
    B "{cps=40}으랏차아아!!{/cps}"
    M "{cps=40}으아아아!!{/cps}"
    # 결승선 통과
    # 호루라기 및 환호성
    "선생님" "{cps=25}1등!{/cps}"
    # 노조미가 신나게 뛰어오르는 표정
    show nozomi sport happy at nozomi_center
    B "{cps=40}우와아아!!{/cps}"
    show nozomi sport happy at nozomi_center
    B "{cps=30}[player_given_name!q]! 우리 1등이야! 1등!!{/cps}"
    M "{cps=27.5}하아... 하아...{/cps}"
    M "{cps=27.5}너 진짜 빠르구나...{/cps}"
    show nozomi sport happy at nozomi_center
    B "{cps=30}푸하하하!{/cps}"
    # 선생님이 다가옴
    "선생님" "{cps=25}자~ 미션 확인할게. 종이 줘봐.{/cps}"
    M "{cps=27.5}아. 네!{/cps}"
    # 선생님이 미션 종이를 확인함
    "선생님" "{cps=25}어디보자... 가장 소중한 사람과 함께 결승선을 통과하시오.{/cps}"
    # 노조미가 순간 굳어버림
    show nozomi sport surprised at nozomi_center
    B "{cps=5}...{/cps}"
    "선생님" "{cps=25}좋아! 미션 성공!{/cps}"
    # 선생님이 떠남
    # 잠시 정적
    M "{cps=27.5}휴우~ 다행이다.{/cps}"
    # 노조미가 얼굴을 붉힌 채 센토를 바라봄
    show nozomi sport shy at nozomi_center
    B "{cps=10}[player_given_name!q]...{/cps}"
    M "{cps=27.5}응?{/cps}"
    show nozomi sport flustered at nozomi_center
    B "{cps=3}ㄱㄱ...{/cps}{w=0.3}{cps=30}가장 소중한 사람?{/cps}"
    M "{cps=27.5}응. 그렇게 적혀있던데?{/cps}"
    # 노조미의 얼굴이 더욱 빨개짐
    show nozomi sport flustered at nozomi_center
    B "{cps=30}그... 그럼...{/cps}"
    show nozomi sport shy at nozomi_center
    B "{cps=30}왜 나한테 온거야...?{/cps}"
    M "{cps=27.5}뭐... 어릴때부터 알고 지낸 사이잖아.{/cps}"
    M "{cps=27.5}나한테 소중한 사람인건 맞지.{/cps}"
    # 노조미가 크게 놀라는 표정
    show nozomi sport surprised at nozomi_center
    B "{cps=30}!!!{/cps}"
    # 노조미가 얼굴을 가리며 고개를 숙임
    show nozomi sport flustered at nozomi_center
    B "{cps=20}으으...{/cps}"
    M "{cps=27.5}왜 그래? 어디 아파?{/cps}"
    show nozomi sport flustered at nozomi_center
    B "{cps=30}아니거든!!{/cps}"
    M "{cps=27.5}깜짝이야!{/cps}"
    # 노조미가 부끄러워하며 살짝 웃는 표정
    show nozomi sport shy at nozomi_center
    B "{cps=15}...고마워.{/cps}"
    M "{cps=27.5}뭐. 나야말로 같이 뛰어줘서 고맙지.{/cps}"
    show nozomi sport flustered at nozomi_center
    B "{cps=15}그거 말고...{/cps}"
    M "{cps=27.5}응?{/cps}"
    # 노조미가 당황하며 손을 저음
    show nozomi sport flustered at nozomi_center
    B "{cps=30}아아아! 아무것도 아니야!{/cps}"
    # 노조미가 부끄러워하며 뛰어감
    show nozomi sport shy at nozomi_center
    B "{cps=30}나 먼저 갈게!!{/cps}"
    M "{cps=27.5}어이~!{/cps}"
    # 노조미가 화면 밖으로 사라짐
    "{cps=21}...{/cps}"
    "{cps=21}방금 그렇게 뛰고도 뛸 힘이 남아있다고?{/cps}"
    "{cps=21}역시 대단한 녀석이다.{/cps}"
    $ story_clear_fx()
    return

label v2_sports_mission_a:
    # [미션 달리기-A] 코코네와 함께 달림
    # 관중석 배경
    # 체육복을 입고 앉아있는 코코네
    M "{cps=40}코코네에에!!{/cps}"
    # 코코네가 크게 놀라는 표정
    hide A_smiling
    hide v2_a
    show kokone sport surprised at kokone_left
    A "{cps=24}네엣?!{/cps}"
    M "{cps=27.5}잠깐만 같이 뛰어줘!{/cps}"
    show kokone sport surprised at kokone_left
    A "{cps=24}네...?{w=0.3} 지금요?{/cps}"
    M "{cps=27.5}응! 빨리빨리!{/cps}"
    # 코코네가 당황하며 자리에서 일어남
    show kokone sport shy at kokone_left
    A "{cps=24}자... 잠시만요!{/cps}"
    # 두 사람이 함께 달리기 시작함
    # 머리카락을 휘날리며 당황한 채 달리는 코코네 이미지
    # 배경 이동 및 달리는 효과음
    show kokone sport shy at kokone_left
    A "{cps=30}[player_given_name!q] 씨이이~!!{/cps}"
    show kokone sport shy at kokone_left
    A "{cps=30}너무 빨라요오오!!{/cps}"
    M "{cps=27.5}미안! 조금만 더!{/cps}"
    show kokone sport shy at kokone_left
    A "{cps=24}아니 도대체 무슨 미션인데요?!{/cps}"
    M "{cps=27.5}이따 알려줄게!{/cps}"
    # 결승선이 가까워짐
    # 학생들의 환호성
    M "{cps=27.5}거의 다 왔어!{/cps}"
    show kokone sport shy at kokone_left
    A "{cps=30}으으으...!!{/cps}"
    # 결승선 통과
    # 호루라기 및 환호성
    "선생님" "{cps=25}1등!{/cps}"
    M "{cps=40}좋았어!!{/cps}"
    # 코코네가 숨을 고르는 표정
    show kokone sport shy at kokone_left
    A "{cps=24}하아... 하아...{/cps}"
    show kokone sport shy at kokone_left
    A "{cps=24}이게 무슨 일이에요...{/cps}"
    M "{cps=27.5}미안미안! 괜찮아?{/cps}"
    # 코코네가 흐트러진 머리카락을 정리함
    show kokone sport shy at kokone_left
    A "{cps=24}정말이지... 갑자기 달리자고 하시면 어떡해요!{/cps}"
    M "{cps=27.5}하하하...{/cps}"
    # 선생님이 다가옴
    "선생님" "{cps=25}자~ 미션 종이 확인할게.{/cps}"
    M "{cps=27.5}여기요!{/cps}"
    "선생님" "{cps=25}가장 소중한 사람과 함께 결승선을 통과하시오...{/cps}"
    # 코코네가 순간 놀라는 표정
    show kokone sport surprised at kokone_left
    A "{cps=24}!!!{/cps}"
    "선생님" "{cps=25}좋아! 미션 성공!{/cps}"
    # 선생님이 떠남
    M "{cps=27.5}휴우~ 살았다.{/cps}"
    # 코코네가 얼굴을 붉힘
    show kokone sport shy at kokone_left
    A "{cps=10}[player_given_name!q] 씨...{/cps}"
    M "{cps=27.5}응?{/cps}"
    show kokone sport shy at kokone_left
    A "{cps=24}방금... 뭐라고 하셨죠?{/cps}"
    M "{cps=27.5}뭐가?{/cps}"
    show kokone sport shy at kokone_left
    A "{cps=24}미션 말이에요...{/cps}"
    M "{cps=27.5}아아. 가장 소중한 사람이랑 같이 뛰는거?{/cps}"
    # 코코네의 얼굴이 새빨개짐
    show kokone sport shy at kokone_left
    A "{cps=24}ㄱ... 그걸 그렇게 아무렇지도 않게...{/cps}"
    M "{cps=27.5}응?{/cps}"
    # 코코네가 부끄러워하며 시선을 피함
    show kokone sport shy at kokone_left
    A "{cps=10}...저였군요.{/cps}"
    M "{cps=27.5}뭐라고?{/cps}"
    show kokone sport shy at kokone_left
    A "{cps=24}아무것도 아니에요!{/cps}"
    # 코코네가 부끄러워하며 미소 짓는 표정
    show kokone sport shy at kokone_left
    A "{cps=24}그... 그래도...{/cps}"
    show kokone sport shy at kokone_left
    A "{cps=24}저한테 와주셔서 고마워요.{/cps}"
    M "{cps=27.5}나야말로 같이 뛰어줘서 고마워!{/cps}"
    # 코코네가 웃는 표정
    show kokone sport happy at kokone_left
    A "{cps=24}후훗~{/cps}"
    show kokone sport happy at kokone_left
    A "{cps=24}다음에는 미리 말씀해주셔야 돼요!{/cps}"
    M "{cps=27.5}알았어!{/cps}"
    # 코코네가 관중석으로 돌아감
    if v2_sports_promise:
        call v2_sports_promise_broken
    else:
        call v2_sports_no_promise
    $ story_clear_fx()
    return

label v2_sports_promise_broken:
    # [미션 달리기-B 약속 위반]
    # 체육대회가 끝나갈 무렵
    # 운동장 한쪽 배경
    show nozomi sport sad at nozomi_right
    B "{cps=20}...[player_given_name!q].{/cps}"
    # 노조미가 인상을 쓴 채 등장
    M "{cps=27.5}어? 노조미!{/cps}"
    show nozomi sport annoyed at nozomi_right
    B "{cps=20}너...{/cps}"
    show nozomi sport sad at nozomi_right
    B "{cps=30}왜 나랑 안 뛰었어?{/cps}"
    M "{cps=5}...{/cps}"
    "{cps=21}아.{/cps}"
    "{cps=21}맞다...{/cps}"
    show nozomi sport sad at nozomi_right
    B "{cps=30}나랑 같이 뛰기로 했잖아.{/cps}"
    M "{cps=27.5}아... 그게...{/cps}"
    M "{cps=27.5}미안. 너무 급해서...{/cps}"
    # 노조미가 실망한 표정
    show nozomi sport sad at nozomi_right
    B "{cps=20}급해서?{/cps}"
    M "{cps=27.5}응...{/cps}"
    show nozomi sport annoyed at nozomi_right
    B "{cps=20}마시로 상한테 갈 시간은 있었나보네.{/cps}"
    M "{cps=27.5}노조미...{/cps}"
    # 노조미가 고개를 돌림
    show nozomi sport sad at nozomi_right
    B "{cps=20}나 계속 기다리고 있었는데...{/cps}"
    # 잠시 정적
    M "{cps=27.5}미안해.{/cps}"
    # 노조미가 볼을 부풀리며 화내는 표정
    show nozomi sport annoyed at nozomi_right
    B "{cps=30}됐어!{/cps}"
    show nozomi sport annoyed at nozomi_right
    B "{cps=30}이제 너랑 내기 안해!{/cps}"
    M "{cps=27.5}아니... 노조미!{/cps}"
    show nozomi sport annoyed at nozomi_right
    B "{cps=30}흥!!{/cps}"
    # 노조미가 뒤돌아 떠남
    hide nozomi
    $ story_stop(fade=2.0)
    # 일상 BGM이 서서히 사라짐
    "{cps=21}...{/cps}"
    "{cps=21}이번에는 확실히 내가 잘못했다.{/cps}"
    "{cps=21}먼저 약속한건 노조미였으니까...{/cps}"
    $ story_clear_fx()
    return

label v2_sports_no_promise:
    # [미션 달리기-A 일반]
    # 내기를 하지 않았으므로 약속 위반은 발생하지 않음
    # 노조미가 운동장 한쪽에서 등장
    # 살짝 아쉬워하는 표정
    show nozomi sport smile at nozomi_center
    B "{cps=30}오~ [player_given_name!q]! 1등 했다며?{/cps}"
    M "{cps=27.5}응. 운이 좋았지.{/cps}"
    show nozomi sport smile at nozomi_center
    B "{cps=30}나랑 뛰었으면 더 빨랐을텐데~{/cps}"
    M "{cps=27.5}하하하. 그럴지도?{/cps}"
    show nozomi sport smile at nozomi_center
    B "{cps=30}아무튼 축하해!{/cps}"
    M "{cps=27.5}고마워!{/cps}"
    # 노조미가 손을 흔들며 떠남
    $ story_clear_fx()
    return
