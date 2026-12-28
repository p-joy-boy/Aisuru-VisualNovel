label v2_c1:
    $ story_bgm("daily")
    # 이 배경 그대로쓸거
    $ story_clear_fx()
    scene bg go_to_school
    with dissolve
    pause 1.0
    "{cps=21}도망치듯 밖으로 나와보니{/cps}"
    "{cps=21}멀리서 학교로 걸어가는 마시로 코코네가 보인다.{/cps}"
    # 코코네 등장
    show A_smiling:
        xalign 0.28
        yalign 1.0
        zoom 0.45
    with Dissolve(1.5)
    hide A_smiling
    hide v2_a
    show kokone uniform normal at kokone_left
    A "{cps=24}[player_given_name!q] 씨? 좋은 아침이네요.{/cps}"
    "{cps=21}마시로 코코네.{/cps}"
    "{cps=21}만인에게 인정받는 모범의 표본이자{/cps}"
    "{cps=21}우리 학교 최고의 가희(佳姬)이다.{/cps}"
    "{cps=21}또한... 어느새 내 마음 한 켠을 차지해 버린 사람.{/cps}"
    "{cps=5}...{/cps}{w=0.3}{cps=21}나는 크리스마스때 그녀의 마음을 빼앗을거다.{/cps}"
    M "{cps=27.5}좋은 아침. 마시로 상은 일찍 등교하네{/cps}"
    show kokone uniform happy at kokone_left
    A "{cps=24}맑은 아침 공기를 마시는게 좋아요. 선선한 바람이 반갑기도 하고요{/cps}"
    # 의아해하는 코코네 표정
    show kokone uniform question at kokone_left
    A "{cps=24}그런데 어디 아프신가요?{w=0.3} 땀을 좀 흘리시네요{/cps}"
    M "{cps=3}ㄸ..{/cps}{w=0.3}{cps=27.5} 땀..?{/cps}"
    M "{cps=27.5}아하하하 날이 좀 덥나 보네{/cps}"
    show kokone uniform question at kokone_left
    A "{cps=24}잠시 기다려봐요. 어디 손수건이…{/cps}"
    # 노조미 등장
    show nozomi uniform happy at nozomi_right
    B "{cps=30}어이~ [player_given_name!q]~~{/cps}"
    M "{cps=10}아…{/cps}{w=0.3}{cps=27.5} 하필 지금..{/cps}"
    "{cps=21}말괄량이처럼 다가오는 저 여자아이는 츠키시로 노조미.{/cps}"
    "{cps=21}어릴 때부터 알고 지낸 소꿉친구다.{/cps}"
    "{cps=21}가끔씩 등굣길에 마주치기도 하는데, {w=0.3}오늘은 왠지 운이 없군…{/cps}"
    "{cps=21}아니, 마시로 상이 다가와 같이 말하며 걷는 날이야말로 운 좋은 기회인 건가{/cps}"
    # 의아해하는 노조미 표정
    show nozomi uniform question at nozomi_right
    B "{cps=30}어라?{w=0.3} 마시로 상?{w=0.3} 안녕..{w=0.3} 왠일로 [aisuru_name_with('랑', '이랑')!q] 같이 있대?{/cps}"
    show kokone uniform question at kokone_left
    A "{cps=24}츠키시로 상?{w=0.3} 안녕하세요~{/cps}"
    show kokone uniform question at kokone_left
    A "{cps=24}우연히 마주쳐서 같이 등교하는 중이에요.{/cps}"
    # 약간 찡그리지만 웃으며 말하는 노조미 표정
    show nozomi uniform annoyed at nozomi_right
    B "{cps=30}에엣. 코코네상. 미안하지만 [aisuru_name_with('는', '은')!q] 내가 데려가야겠어!{w=0.3} 할 말이 있거든!{/cps}"
    show kokone uniform question at kokone_left
    A "{cps=24}오~ 그러시군요.{/cps}"
    M "{cps=27.5}노조미...{/cps}"
    menu:
        "놓치면 없는 기회! 코코네와 함께 등교한다":
            $ renpy.block_rollback()
            $ v2_gain("A", 3)
            $ renpy.block_rollback()
            call v2_c1_a
        "어쩔 수 없이 노조미와 함께 등교한다":
            $ renpy.block_rollback()
            $ v2_gain("B", 3)
            $ renpy.block_rollback()
            call v2_c1_b
    $ story_clear_fx()
    return

label v2_c1_a:
    # [C01-A] 코코네와 함께 등교하는 루트
    M "{cps=27.5}노조미 미안. 오늘은 코코네랑 등교할게{/cps}"
    # 노조미가 인상쓰는 표정
    show nozomi uniform annoyed at nozomi_right
    B "{cps=30}뭐어어~?{w=0.3} 그렇게 나오시겠다 이거지??{/cps}"
    # 슬퍼하는 표정
    show nozomi uniform sad at nozomi_right
    B "{cps=30}우리의 우정이 이렇게 깨지는거야...?{/cps}"
    M "{cps=27.5}오늘 하루만 마시로상이랑 등교할게.{/cps}"
    show nozomi uniform annoyed at nozomi_right
    B "{cps=30}흥!{w=0.3} 학교에서 두고봐!{/cps}"
    hide nozomi
    # 노조미가 떠나는 장면
    # 코코네와 단둘이 등교하는 장면
    # 놀라는 코코네 표정
    hide A_smiling
    hide v2_a
    show kokone uniform surprised at kokone_left
    A "{cps=24}[player_surname!q] 상?{w=0.3} 안 따라가세요?{/cps}"
    M "{cps=27.5}오늘은 왠지 마시로상이랑 가고싶은걸.{/cps}"
    # 약간 미소짓는 표정
    show kokone uniform happy at kokone_left
    A "{cps=24}뭐에요? 그 낯부끄러운 대사?{/cps}"
    "{cps=21}!!!{/cps}"
    "{cps=21}너무 티났나...?{/cps}"
    show kokone uniform happy at kokone_left
    A "{cps=24}그나저나 츠키시로 상은…{w=0.3} 정말 활기차네요{/cps}"
    M "{cps=27.5}그러게 말이야. 어릴 때부터 그랬으니까 뭐{/cps}"
    "{cps=21}...{/cps}"
    "{cps=21}이런! 할 말이 없다! 아무렇게나 말하자...{/cps}"
    M "{cps=27.5}이렇게 나지막하게 걷는게 얼마나 큰 행복인지{/cps}"
    M "{cps=27.5}마시로 상이랑 등교하니깐 마음이 편안해져.{/cps}"
    # 놀라는 표정
    show kokone uniform surprised at kokone_left
    A "{cps=24}!!!{/cps}"
    # 부끄러워하는 표정
    show kokone uniform shy at kokone_left
    A "{cps=24}저는 츠키시로 상보단 비교적 조용한 편이니 그럴수도 있겠네요{/cps}"
    show kokone uniform shy at kokone_left
    A "{cps=24}흐음~{/cps}"
    # 학교 도착 및 이벤트 종료
    # 배경 전환: smp_front_day1
    $ story_clear_fx()
    scene bg smp_front_day1
    with dissolve
    $ story_clear_fx()
    return

label v2_c1_b:
    # [C01-B] 노조미와 함께 등교하는 루트
    M "{cps=27.5}알았어 알았어. 마시로 상, 이만 가보도록 할게.{/cps}"
    hide A_smiling
    hide v2_a
    show kokone uniform normal at kokone_left
    A "{cps=5}..{/cps}{w=0.3}{cps=24} 네. 나중에 학교에서 봬요~{/cps}"
    # 코코네가 떠나는 장면
    hide kokone
    # 기뻐하는 노조미 표정
    show nozomi uniform happy at nozomi_center
    B "{cps=30}아싸!{/cps}"
    M "{cps=27.5}그래서 노조미. 왜 같이가자고 한거야?{/cps}"
    # 당황하는 노조미 표정
    show nozomi uniform flustered at nozomi_center
    B "{cps=3}ㅇ..{/cps}{w=0.3}{cps=30} 응?{w=0.3} 딱히 할 말 없거든?{w=0.3} 그냥 오랜만에 같이 가보자 쫌!{/cps}"
    M "{cps=27.5}허…{w=0.3} 이때까지 한번도 같이 안 가다가 지금?{w=0.3} 하필 지금?{/cps}"
    # 눈을 감으며 부끄럽지만 소리치는 노조미 표정
    show nozomi uniform shy at nozomi_center
    B "{cps=30}조용히 하고 그냥 가!{/cps}"
    M "{cps=27.5}에휴.{/cps}"
    "{cps=10}뭐…{/cps}{w=0.3}{cps=21} 기회를 놓쳤지만. 학교 가서 만나면 되지.{/cps}"
    "{cps=21}이 녀석..{w=0.3} 못 말린다니깐 진짜{/cps}"
    # 동공이 커지는 노조미 표정
    show nozomi uniform surprised at nozomi_center
    B "{cps=30}!!!{/cps}"
    # 부끄러워하는 노조미 표정
    show nozomi uniform shy at nozomi_center
    B "{cps=30}머리 쓰다듬지마!{w=0.3} 오늘 머리 잘됐는데~!{/cps}"
    show nozomi uniform surprised at nozomi_center
    B "{cps=30}깜짝아…{/cps}"
    M "{cps=27.5}다음엔 같이가고싶으면 먼저 연락해. 기다릴게.{/cps}"
    show nozomi uniform shy at nozomi_center
    B "{cps=30}아! 알았어.{/cps}"
    # 웃는 노조미 표정
    show nozomi uniform smile at nozomi_center
    B "{cps=30}히히{/cps}"
    # 노조미가 센토에게 하려던 이야기
    # 학교 도착 및 이벤트 종료
    # 배경 전환: smp_front_day1
    $ story_clear_fx()
    scene bg smp_front_day1
    with dissolve
    $ story_clear_fx()
    return

label v2_a7:
    $ story_bgm("warm")
    # 학교 교실로 할꺼임.
    $ story_clear_fx()
    scene bg bright_classroom
    with dissolve
    "선생님" "{cps=25}니네 AI 다 쓰지?{w=0.3} 이제 AI 없이 살아가는 건 불가해{/cps}"
    "선생님" "{cps=25}이거 AI 코드니깐!{w=0.3} 잘 받아 적...{/cps}"
    # 화면 옆으로 흔들리면서
    $ story_fx("school_bell")
    "{cps=21}띵~~동~~~댕~~~동~~~{/cps}"
    "{cps=21}드디어 지루하던 3교시도 끝이났다.{/cps}"
    # 배경 전환: hallway
    $ story_clear_fx()
    scene bg hallway
    with dissolve
    "{cps=21}잠도 깰 겸 복도를 걷는데...{/cps}"
    # 노조미 등장
    show A_normal as v2_a at left:
        zoom 0.5
    # 안절부절 못하는 표정
    hide A_smiling
    hide v2_a
    show kokone uniform normal at kokone_left
    A "{cps=24}으아... 어딨지..?{/cps}"
    "{cps=21}빈 교실에서 안절부절 못하는 마시로 상. 뭘 하는걸까?{/cps}"
    M "{cps=27.5}마시로 상? 무슨 문제야?{/cps}"
    # 기뻐하는 표정
    show kokone uniform happy at kokone_left
    A "{cps=24}아! [player_surname!q] 상!{/cps}"
    # 안절부절 못하는 표정
    show kokone uniform happy at kokone_left
    A "{cps=24}사실... 학생증을 잃어버렸거든요.{/cps}"
    M "{cps=27.5}우리 학교 모범학생이란 타이틀과는 다른 모습이네{/cps}"
    # 부끄러워하는 표정
    show kokone uniform shy at kokone_left
    A "{cps=24}!! {/cps}"
    # 소리치는 표정(귀엽게)
    show kokone uniform shy at kokone_left
    A "{cps=24}그 말은 쓰지마세요!{/cps}"
    # 부끄러워하는 표정
    show kokone uniform shy at kokone_left
    A "{cps=24}부끄럽기도 하고... 별로 좋아하지 않다구요.{/cps}"
    M "{cps=27.5}엇! 미안..{/cps}"
    M "{cps=27.5}마시로 상 대신... 코코네라고?{/cps}"
    show kokone uniform shy at kokone_left
    A "{cps=24}그래요!{/cps}"
    # 부끄러워하는 표정으로
    show kokone uniform shy at kokone_left
    A "{cps=24}...아 마음대로 불러요!{/cps}"
    show kokone uniform shy at kokone_left
    A "{cps=24}사람 부끄럽게 하지마세요!{/cps}"
    "{cps=21}윽!! 귀엽다...{/cps}"
    # 다시 학생증을 찾으며 안절부절못하는 표정
    show kokone uniform shy at kokone_left
    A "{cps=24}그나저나 학생증이 대체 어디로 간 걸까요...{/cps}"
    menu:
        "같이 찾아줘야겠다.":
            $ renpy.block_rollback()
            $ v2_gain("A", 3)
            $ renpy.block_rollback()
            # [A07 성공] 코코네와 학생증을 찾는 장면
            M "{cps=27.5}학생증 찾는 거 도와줄게. 어디에서 처음 잃어버렸어?{/cps}"
            show kokone uniform shy at kokone_left
            A "{cps=24}아무래도 교실인 것 같은데 말인데요...{/cps}"
            # 교실 배경으로 전환
            # 배경 전환: bright_classroom
            $ story_clear_fx()
            scene bg bright_classroom
            with dissolve
            M "{cps=27.5}찾았다! 교탁 밑에 있었네.{/cps}"
            # 기쁜 표정
            hide A_smiling
            hide v2_a
            show kokone uniform normal at kokone_left
            A "{cps=24}와! 정말 고마워요, [player_given_name!q] 씨!{/cps}"
            # 장난스럽게 미소 짓는 표정
            show kokone uniform happy at kokone_left
            A "{cps=24}보상으로 아까 모범학생이라고 부른 건 용서해 드릴게요!{/cps}"
            M "{cps=27.5}그거 아직도 마음에 담아두고 있었어?{/cps}"
            show kokone uniform happy at kokone_left
            A "{cps=24}후훗~{/cps}"
        "지금 잠을 깨지 않으면 4교시때 또 잘게 분명하다.":
            $ renpy.block_rollback()
            # [A07 거절] 코코네를 도와주지 않고 떠나는 장면
            M "{cps=27.5}마시로 상. 난 먼저 가볼게. 잘 찾아봐.{/cps}"
            #시무룩해하는 표정
            show kokone uniform sad at kokone_left
            A "{cps=24}네... 알았어요.{/cps}"
    $ story_clear_fx()
    return

label v2_a4:
    $ story_bgm("warm")
    # 교실 시작
    # 배경 전환: bright_classroom
    $ story_clear_fx()
    scene bg bright_classroom
    with dissolve
    "선생님" "{cps=25}여기서 AI비서 쓰는사람?{/cps}"
    "선생님" "{cps=25}내가 AI비서 쓰는데... 이거 너무 좋다~! 수업준비도 AI가 다하니...{/cps}"
    # 화면 옆으로 흔들리면서
    "{cps=21}띵~~동~~~댕~~~동~~~{/cps}"
    "{cps=21}잠의 지옥 5교시가 끝났다.{/cps}"
    "{cps=21}멘정신으론 도저히 못버티겠다!{/cps}"
    "{cps=21}보건실에서 잠 깨는 약이 있는지 물어봐야겠다.{/cps}"
    # 보건실로
    $ story_clear_fx()
    scene bg heal_room
    with dissolve
    # 보건실로 전환하자마자 코코네 나오면서
    # 아파하는 코코네 표정
    hide A_smiling
    hide v2_a
    show kokone uniform normal at kokone_left
    A "{cps=24}으으... 아파!{/cps}"
    menu:
        "왜그래 코코네? 어디 다쳤어?":
            $ renpy.block_rollback()
            $ v2_gain("A", 3)
            $ renpy.block_rollback()
            # [A04 성공] 코코네의 상처를 걱정하는 장면
            M "{cps=27.5}코코네? 어디 문제있어?{/cps}"
            # 약간 안도하는 표정
            show kokone uniform normal at kokone_left
            A "{cps=24}아 [player_surname!q] 상!{/cps}"
            # 아파하는 표정
            show kokone uniform normal at kokone_left
            A "{cps=24}수업중에 종이에 베였거든요... 많이 따끔거리네요.{/cps}"
                        # 밴드 보유 여부 확인
            if shop_owned("bandage") > 0:
                # 밴드 1개 소모
                $ shop_inventory["bandage"] -= 1
                $ renpy.block_rollback()
                if shop_owned("bandage") <= 0:
                    $ del shop_inventory["bandage"]
                    $ renpy.block_rollback()
                # 추가 호감도 2 상승
                $ v2_gain("A", 2)
                $ renpy.block_rollback()
                # [A04 특별] 밴드를 건네주는 장면
                M "{cps=27.5}잠깐만. 가방에 밴드가 있었던 것 같은데...{/cps}"
                M "{cps=27.5}아, 여기 있다. 이거 써.{/cps}"
                # 놀라는 코코네 표정
                show kokone uniform surprised at kokone_left
                A "{cps=24}어머? 밴드도 가지고 다니시는 거예요?{/cps}"
                M "{cps=27.5}뭐, 혹시 모를 일이니까.{/cps}"
                M "{cps=27.5}붙여줄게. 손 줘봐.{/cps}"
                # 아파하는 표정
                show kokone uniform surprised at kokone_left
                A "{cps=12}으..{/cps}{cps=24}으읏!{/cps}"
                # 밴드를 받아 상처에 붙이는 연출
                # 기쁘게 미소 짓는 코코네
                show kokone uniform happy at kokone_left
                A "{cps=24}후훗. 의외로 준비성이 좋으시네요.{/cps}"
                M "{cps=27.5}의외로...?{/cps}"
                # 장난스럽게 웃는 표정
                show kokone uniform happy at kokone_left
                A "{cps=24}칭찬이에요!{w=0.3} 정말 고마워요.{/cps}"
                show kokone uniform happy at kokone_left
                A "{cps=24}히히... 덕분에 남은 수업 열심히 들을 수 있을거 같네요!{/cps}"
            else:
                # [A04 일반] 밴드가 없을 때
                M "{cps=27.5}보건실에 밴드가 있지 않을까?{/cps}"
                M "{cps=27.5}작은 상처라도 그냥 내버려두진 마.{/cps}"
                # 살짝 미소 짓는 표정
                show kokone uniform happy at kokone_left
                A "{cps=24}네. 걱정해 주셔서 고마워요.{/cps}"
        "지금 코코네가 중요한게 아니다. 잠을 깨야돼!":
            $ renpy.block_rollback()
            M "{cps=27.5}으으... 너무 졸려...{/cps}"
            "{cps=21}나는 코코네를 지나쳐 걸어갔다.{/cps}"
            pass
    $ story_clear_fx()
    return

label v2_b1:
    $ story_bgm("comedy")
    # 매점에서
    $ story_clear_fx()
    scene bg market
    with dissolve
    "{cps=21}출출하다. 뭐 좀 사먹을까?{/cps}"
    # 노조미 나타나며
    show nozomi uniform happy at nozomi_center
    B "{cps=30}[player_given_name!q]! 매점왔네?{/cps}"
    M "{cps=27.5}노조미 안녕. 넌 뭐하러왔어?{/cps}"
    show nozomi uniform tease at nozomi_center
    B "{cps=30}나? 내가 왜 왔겠어?{/cps}"
    M "{cps=27.5}그야 빵먹으로 왔겠지{/cps}"
    # 웃는 표정
    show nozomi uniform smile at nozomi_center
    B "{cps=30}정답!!{/cps}"
    # 의미심장한 표정을 짓는 노조미
    show nozomi uniform tease at nozomi_center
    B "{cps=30}맞다! 너 새로운 빵 나온거 알아?{/cps}"
    menu:
        "새로운 빵? 궁금하다. 한번 물어보자":
            $ renpy.block_rollback()
            $ v2_gain("B", 3)
            $ renpy.block_rollback()
            # [B01 성공] 
            M "{cps=27.5}뭐야 신제품이야? 뭔데뭔데?{/cps}"
            # 볼을 빵빵하게 하고 웃는 노조미
            show nozomi uniform smile at nozomi_center
            B "{cps=30}볼빵빵!!{/cps}"
            "{cps=21}!!!{/cps}"
            "{cps=21}갑자기... 조금 놀랐다.{/cps}"
            "{cps=21}귀엽다.{/cps}"
            # 아파하는 노조미
            show nozomi uniform annoyed at nozomi_center
            B "{cps=30}아아아아!{/cps}"
            M "{cps=27.5}으이구. 널 믿은 내가 바보지.{/cps}"
            M "{cps=27.5}빵이나 같이먹자. 내가 사줄게{/cps}"
            # 기뻐하는 표정
            show nozomi uniform happy at nozomi_center
            B "{cps=30}진짜?? 고마워!{/cps}"
            # 부끄러워하는 표정
            show nozomi uniform shy at nozomi_center
            B "{cps=30}히히히...{/cps}"
        "신제품은 도박이다. 먹던걸 먹어야지":
            $ renpy.block_rollback()
            # [B01 거절] 노조미의 제안을 거절하는 장면
            M "{cps=27.5}신제품 그런거는 먹는거 아니야. 병걸려{/cps}"
            # 인상쓰는 노조미
            show nozomi uniform annoyed at nozomi_center
            B "{cps=30}뭐... 그래.{/cps}"
            pass
    $ story_clear_fx()
    return

label v2_c13:
    $ story_bgm("daily")
    # 4일째임. 등교하고 반에서
    $ story_clear_fx()
    scene bg bright_classroom
    with dissolve
    "{cps=21}코코네에게 점수를 따야된다... 3일 전에 마지막으로 대화했으니{/cps}"
    "{cps=21}그렇기에 내가 준비한건...{w=0.3} 영화티켓!{/cps}"
    "{cps=21}이걸로 같이 영화를 보면 엄청난 기회가...!{/cps}"
    # 노조미 등장
    show nozomi uniform happy at nozomi_right
    B "{cps=30}[player_given_name!q]! 주말에 뭐해.{/cps}"
    "{cps=21}코코네와 영화보려는걸 들키면... 무지막지하게 놀릴꺼다!{/cps}"
    "{cps=21}또 엄청 삐지겠지...{w=0.3} 일단 숨기자{/cps}"
    M "{cps=27.5}나야 뭐 한가하지.{/cps}"
    M "{cps=27.5}그나저나 왜이렇게 급하게 뛰어와?{/cps}"
    show nozomi uniform tease at nozomi_right
    B "{cps=30}그건... 바로바로!{/cps}"
    # 영화티켓 두개를 들고 웃고있는 모습
    show nozomi uniform happy at nozomi_right
    B "{cps=30}짜잔~! 영화티켓!{/cps}"
    # 부끄러워하지만 웃고있는 표정
    show nozomi uniform shy at nozomi_right
    B "{cps=30}선물받았는데 우!연!히! 두개를 받아버렸지 뭐야~?{/cps}"
    M "{cps=27.5}그게 말이 되나?{/cps}"
    # 당황하는 표정
    show nozomi uniform flustered at nozomi_right
    B "{cps=30}ㅁㅁ... 뭐.. 우연이니깐!{/cps}"
    # 웃는 표정
    show nozomi uniform smile at nozomi_right
    B "{cps=30}아무튼! 한번 생각해봐라고! 영화! 그것도 무려 로맨스 영화니깐!{/cps}"
    "{cps=21}이런.. 큰일이다.{/cps}"
    "{cps=21}어떻게 해야할까...{/cps}"
    menu:
        "난 코코네에게 호감을 얻어야 해! 코코네와 영화를 보자":
            $ renpy.block_rollback()
            $ v2_gain("A", 3)
            $ renpy.block_rollback()
            $ v2_movie = "A"
            M "{cps=27.5}노조미 미안한데, 다시 생각해보니깐 주말에 약속이 있었어.{/cps}"
            # 화난 얼굴
            show nozomi uniform annoyed at nozomi_right
            B "{cps=30}뭐라고~?! 없다매!{/cps}"
            M "{cps=27.5}미안...{/cps}"
            show nozomi uniform annoyed at nozomi_right
            B "{cps=30}흥! 마음대로 해!{/cps}"
            # 복도로 장소이동
            # 배경 전환: hallway
            $ story_clear_fx()
            scene bg hallway
            with dissolve
            M "{cps=27.5}코코네. 주말에 시간 돼?{/cps}"
            hide A_smiling
            hide v2_a
            show kokone uniform normal at kokone_left
            A "{cps=24}저야 뭐 한가해요. 왜요?{/cps}"
            M "{cps=27.5}그럼 주말에... 나랑 같이 영화보러 갈래?{/cps}"
            # 기뻐하는 표정
            show kokone uniform happy at kokone_left
            A "{cps=24}좋죠? 그런데 무슨 영화에요?{/cps}"
            M "{cps=27.5}호러 영화야{/cps}"
            # 무서워하는 표정
            show kokone uniform happy at kokone_left
            A "{cps=24}호러...요?{/cps}"
            show kokone uniform happy at kokone_left
            A "{cps=24}호러는 좀 무서운데... 한번 봐볼게요.{/cps}"
            "{cps=21}나이스!{/cps}"
            M "{cps=27.5}고마워. 그럼 주말에 영화관 앞에서 보자.{/cps}"
            show kokone uniform happy at kokone_left
            A "{cps=24}네. 그때봐요.{/cps}"
        "노조미에게 거짓말도 했으니... 일단 노조미와 함께 보자":
            $ renpy.block_rollback()
            $ v2_gain("B", 3)
            $ renpy.block_rollback()
            $ v2_movie = "B"
            M "{cps=27.5}알았어. 그때 같이보자.{/cps}"
            show nozomi uniform happy at nozomi_right
            B "{cps=30}그래! 히힛...{w=0.3}주말에 영화관 앞에서 봐!{/cps}"
    $ story_clear_fx()
    return

label v2_movie:
    # [영화관 공통] 영화관 도착
    $ v2_focus = v2_movie
    if v2_focus == "A":
        call v2_movie_a
        $ v2_gain("A", 4)
        $ renpy.block_rollback()
    else:
        call v2_movie_b
        $ v2_gain("B", 4)
        $ renpy.block_rollback()
    if inventory_is_equipped("formalwear"):
        $ v2_gain(v2_focus, 2)
        $ renpy.block_rollback()
    $ story_clear_fx()
    return

label v2_movie_a:
    $ story_bgm("date")
    # [영화관-A] 코코네 전용 영화관 스토리
    # 영화관 외부 배경
    # 배경 전환: movie_out
    $ story_clear_fx()
    scene bg movie_out
    with dissolve
    "{cps=21}드디어 기다리고 기다리던 날이 왔다.{/cps}"
    "{cps=21}코코네와 단둘이 영화라니...!{/cps}"
    "{cps=21}이 기회를 절대로 놓쳐선 안된다.{/cps}"
    # 코코네가 웃으며 등장
    hide A_smiling
    hide v2_a
    show kokone summer happy at kokone_left
    A "{cps=24}[player_given_name!q] 씨~!{/cps}"
    show kokone summer happy at kokone_left
    A "{cps=24}많이 기다리셨나요?{/cps}"
    M "{cps=27.5}아니아니! 나도 방금 왔어.{/cps}"
    if inventory_is_equipped("formalwear"):
        # [정장 특별 이벤트]
        # 코코네가 놀란 표정으로 센토를 바라봄
        show kokone summer happy at kokone_left
        A "{cps=24}어머?{/cps}"
        show kokone summer happy at kokone_left
        A "{cps=24}오늘따라 옷차림이 평소와 다르시네요?{/cps}"
        M "{cps=27.5}뭐... 나름 신경 좀 써봤어.{/cps}"
        # 코코네가 부끄러워하며 미소 짓는 표정
        show kokone summer shy at kokone_left
        A "{cps=24}후훗~ 저랑 영화 본다고 신경 쓰신 거예요?{/cps}"
        M "{cps=5}ㄱ...{/cps}{w=0.3}{cps=27.5}그렇지 뭐.{/cps}"
        # 코코네가 살짝 고개를 돌리며
        show kokone summer shy at kokone_left
        A "{cps=24}잘 어울려요.{w=0.3} 정말 멋있네요...{/cps}"
        "{cps=21}!!!{/cps}"
        "{cps=21}옷을 사길 정말 잘했다!{/cps}"
    # 영화관 내부 로비로 이동
    # 코코네가 공포영화 포스터를 바라봄
    show kokone summer shy at kokone_left
    A "{cps=24}그나저나... 저희가 볼 영화가 저거 맞죠?{/cps}"
    M "{cps=27.5}응. 요즘 꽤 유명하더라고.{/cps}"
    # 겁먹은 코코네 표정
    show kokone summer shy at kokone_left
    A "{cps=24}포스터부터 무섭게 생겼는데요...?{/cps}"
    M "{cps=27.5}에이~ 포스터만 저렇지 별로 안 무서울거야.{/cps}"
    show kokone summer shy at kokone_left
    A "{cps=24}정말이죠?{/cps}"
    M "{cps=27.5}걱정마! 내가 옆에 있잖아.{/cps}"
    # 코코네가 의심스러운 표정으로 바라봄
    show kokone summer shy at kokone_left
    A "{cps=24}흐음...{/cps}"
    show kokone summer shy at kokone_left
    A "{cps=24}[player_given_name!q] 씨가 저보다 먼저 놀라시는 건 아니겠죠?{/cps}"
    M "{cps=27.5}하하하! 그럴리가!{/cps}"
    "{cps=21}사실 나도 공포영화는 그다지 좋아하지 않는다.{/cps}"
    "{cps=21}뭐... 영화인데 무서워봤자 얼마나 무섭겠어?{/cps}"
    # 영화 상영관 내부로 전환
    # 배경 전환: movie
    $ story_bgm("horror")
    $ story_clear_fx()
    scene bg movie
    with dissolve
    # 조명이 천천히 어두워짐
    # 영화 시작 소리
    hide A_smiling
    hide v2_a
    show kokone summer normal at kokone_left
    A "{cps=12}으으...{/cps}{w=0.3}{cps=24}벌써 무서워요.{/cps}"
    M "{cps=27.5}아직 영화사 로고밖에 안 나왔는데...?{/cps}"
    show kokone summer normal at kokone_left
    A "{cps=24}분위기가 무섭다구요!{/cps}"
    # 영화 화면으로 전환
    # 어두운 복도를 걸어가는 영화 속 인물
    # 긴장감을 주는 배경음
    # 잠시 아무 소리도 들리지 않음
    "{cps=21}영화가 시작된 지 어느덧 30분.{/cps}"
    "{cps=21}코코네는 아까부터 눈을 가렸다 떴다를 반복하고 있다.{/cps}"
    show kokone summer normal at kokone_left
    A "{cps=10}[player_given_name!q] 씨...{/cps}"
    show kokone summer normal at kokone_left
    A "{cps=24}저 문 열면 안될거 같은데요...{/cps}"
    M "{cps=27.5}설마 저기서 뭐가 나오겠어?{/cps}"
    $ story_fx("door")
    # 영화 속 인물이 천천히 문을 엶
    # 잠시 정적
    pause 1.0
    # 갑작스러운 점프스케어
    $ story_fx("jumpscare")
    # 큰 효과음과 함께 화면이 강하게 흔들림
    show kokone summer normal at kokone_left
    A "{cps=40}꺄아아악!!{/cps}"
    M "{cps=40}으아악!!{/cps}"
    # 상영관 배경으로 복귀
    # 잔뜩 겁먹은 코코네 표정
    show kokone summer normal at kokone_left
    A "{cps=24}으으으...{/cps}"
    show kokone summer normal at kokone_left
    A "{cps=24}무섭잖아요...!{/cps}"
    menu:
        "코코네가 안심할 수 있도록 손을 잡는다.":
            $ renpy.block_rollback()
            $ v2_gain("A", 2)
            $ renpy.block_rollback()
            call v2_movie_a_success
        "내가 봐도 무섭다. 손으로 얼굴을 가린다.":
            $ renpy.block_rollback()
            call v2_movie_a_normal
    $ story_clear_fx()
    return

label v2_movie_a_success:
    # [영화관-A 성공] 손을 잡아주는 선택지
    M "{cps=27.5}코코네. 괜찮아?{/cps}"
    # 센토가 코코네에게 손을 내밈
    # 코코네가 손을 잡음
    # 코코네가 크게 놀라는 표정
    hide A_smiling
    hide v2_a
    show kokone summer surprised at kokone_left
    A "{cps=40}히익!{/cps}"
    show kokone summer surprised at kokone_left
    A "{cps=3}ㅅ...{/cps}{w=0.3}{cps=24}손...!{/cps}"
    M "{cps=27.5}이렇게 있으면 조금 덜 무섭지 않을까?{/cps}"
    # 얼굴이 빨개지는 코코네
    show kokone summer surprised at kokone_left
    A "{cps=3}ㄴ...{/cps}{w=0.3}{cps=24}네에...{/cps}"
    show kokone summer surprised at kokone_left
    A "{cps=24}그... 그런거 같네요...{/cps}"
    "{cps=21}...{/cps}"
    "{cps=21}잠깐만.{/cps}"
    "{cps=21}내가 지금 코코네의 손을 잡고 있는건가?{/cps}"
    "{cps=21}!!!{/cps}"
    "{cps=21}나도 모르게 엄청난 짓을 해버렸다!{/cps}"
    # 영화 화면으로 전환
    $ story_fx("jumpscare")
    # 다시 공포스러운 효과음
    # 코코네는 부끄러운 표정으로 영화 화면을 바라봄
    "{cps=21}그 이후로 코코네는 이상하리만큼 조용해졌다.{/cps}"
    "{cps=21}아까까지만 해도 그렇게 무서워하더니...{/cps}"
    M "{cps=10}코코네?{/cps}"
    # 코코네가 화들짝 놀라는 표정
    show kokone summer surprised at kokone_left
    A "{cps=40}네엣?!{/cps}"
    M "{cps=27.5}아니... 이제 안 무서운가 해서.{/cps}"
    show kokone summer surprised at kokone_left
    A "{cps=24}ㄴ..네! 괜찮아요!{/cps}"
    show kokone summer surprised at kokone_left
    A "{cps=10}...영화에 집중하세요.{/cps}"
    "{cps=21}다행이다.{/cps}"
    "{cps=21}이제 좀 안심이 되나보다.{/cps}"
    # 영화가 끝나고 조명이 켜짐
    # 영화관 외부 배경으로 전환
    # 배경 전환: movie_out
    $ story_bgm("warm")
    $ story_clear_fx()
    scene bg movie_out
    with dissolve
    M "{cps=27.5}으아~ 드디어 끝났다!{/cps}"
    M "{cps=27.5}코코네. 영화 어땠어?{/cps}"
    # 여전히 부끄러워하는 코코네 표정
    hide A_smiling
    hide v2_a
    show kokone summer shy at kokone_left
    A "{cps=24}재... 재밌었어요.{/cps}"
    M "{cps=27.5}다행이네. 너무 무서워하는거 같아서 걱정했거든.{/cps}"
    show kokone summer happy at kokone_left
    A "{cps=24}후훗...{/cps}"
    # 코코네가 살짝 미소 지으며
    show kokone summer happy at kokone_left
    A "{cps=24}[player_given_name!q] 씨.{/cps}"
    M "{cps=27.5}응?{/cps}"
    # 부끄러워하며 웃는 표정
    show kokone summer shy at kokone_left
    A "{cps=24}아까... 손 잡아주셔서 고마워요.{/cps}"
    show kokone summer shy at kokone_left
    A "{cps=24}덕분에 끝까지 볼 수 있었어요.{/cps}"
    M "{cps=27.5}뭐... 별것도 아닌데.{/cps}"
    "{cps=21}별것도 아니긴 무슨!!{/cps}"
    show kokone summer shy at kokone_left
    A "{cps=24}오늘 정말 즐거웠어요.{/cps}"
    show kokone summer shy at kokone_left
    A "{cps=24}다음에도 같이 놀러가요!{/cps}"
    M "{cps=27.5}그래! 조심해서 들어가.{/cps}"
    # 코코네가 웃으며 손을 흔들고 떠남
    # 센토 혼자 남음
    "{cps=21}...{/cps}"
    "{cps=21}오늘은 정말 잊지 못할 하루가 될 것 같다.{/cps}"
    "{cps=21}크리스마스까지... 열심히 해보자!{/cps}"
    $ story_clear_fx()
    return

label v2_movie_a_normal:
    # [영화관-A 일반] 센토가 얼굴을 가리는 선택지
    # 센토가 양손으로 얼굴을 가림
    M "{cps=27.5}으아아...{/cps}"
    M "{cps=27.5}이거 왜 이렇게 무서워?{/cps}"
    # 코코네가 당황한 표정으로 센토를 바라봄
    hide A_smiling
    hide v2_a
    show kokone summer shy at kokone_left
    A "{cps=24}[player_given_name!q] 씨...?{/cps}"
    show kokone summer shy at kokone_left
    A "{cps=24}별로 안 무서울거라면서요...?{/cps}"
    M "{cps=27.5}나도 이렇게 무서울 줄은 몰랐지!{/cps}"
    $ story_fx("jumpscare")
    # 영화에서 다시 갑작스러운 효과음
    # 화면 흔들림
    M "{cps=40}으아악!!{/cps}"
    # 코코네가 놀란 표정
    show kokone summer shy at kokone_left
    A "{cps=24}깜짝이야!{/cps}"
    show kokone summer shy at kokone_left
    A "{cps=24}[player_given_name!q] 씨 때문에 더 놀랐잖아요!{/cps}"
    M "{cps=27.5}미안...{/cps}"
    # 어이없어하다가 웃는 코코네
    show kokone summer happy at kokone_left
    A "{cps=24}푸흡...{/cps}"
    show kokone summer happy at kokone_left
    A "{cps=24}저보다 더 무서워하시는거 같네요.{/cps}"
    "{cps=21}큰일이다.{/cps}"
    "{cps=21}멋진 모습을 보여주기는 커녕...{/cps}"
    "{cps=21}나 때문에 코코네가 더 놀라고 있다!{/cps}"
    # 영화 종료
    # 영화관 외부로 전환
    # 배경 전환: movie_out
    $ story_bgm("warm")
    $ story_clear_fx()
    scene bg movie_out
    with dissolve
    M "{cps=27.5}드디어 살았다...{/cps}"
    # 코코네가 웃는 표정
    hide A_smiling
    hide v2_a
    show kokone summer happy at kokone_left
    A "{cps=24}후훗~{/cps}"
    show kokone summer happy at kokone_left
    A "{cps=24}다음에는 다른 장르의 영화를 보는게 좋겠어요.{/cps}"
    M "{cps=27.5}그러게... 나도 그게 좋겠어.{/cps}"
    show kokone summer happy at kokone_left
    A "{cps=24}그래도 오늘 즐거웠어요!{/cps}"
    show kokone summer happy at kokone_left
    A "{cps=24}나중에 학교에서 봬요~{/cps}"
    M "{cps=27.5}응. 조심해서 가!{/cps}"
    # 코코네가 떠남
    "{cps=21}으으...{/cps}"
    "{cps=21}앞으로 공포영화는 보지 말아야겠다.{/cps}"
    $ story_clear_fx()
    return

label v2_movie_b:
    $ story_bgm("date")
    # [영화관-B] 노조미 전용 영화관 스토리
    # 영화관 외부 배경
    # 배경 전환: movie_out
    $ story_clear_fx()
    scene bg movie_out
    with dissolve
    "{cps=21}노조미와 영화를 보기로 한 날이다.{/cps}"
    "{cps=21}생각해보니 노조미랑 단둘이 영화를 보는건 꽤 오랜만이다.{/cps}"
    # 멀리서 노조미가 뛰어오며 등장
    show nozomi summer happy at nozomi_center
    B "{cps=30}[aisuru_name_stretched(2)!q]~!!{/cps}"
    M "{cps=27.5}어이~ 천천히 와! 넘어지겠다.{/cps}"
    # 밝게 웃는 노조미
    show nozomi summer happy at nozomi_center
    B "{cps=30}오래 기다렸어?{/cps}"
    M "{cps=27.5}한 5분?{/cps}"
    show nozomi summer smile at nozomi_center
    B "{cps=30}에이~ 그정도면 별로 안 기다렸네!{/cps}"
    M "{cps=27.5}뭐라는거야...{/cps}"
    if inventory_is_equipped("formalwear"):
        # [정장 특별 이벤트]
        # 노조미가 센토를 위아래로 훑어봄
        show nozomi summer question at nozomi_center
        B "{cps=30}어라?{/cps}"
        show nozomi summer tease at nozomi_center
        B "{cps=30}뭐야뭐야~? 오늘 왜 이렇게 꾸몄어?{/cps}"
        M "{cps=27.5}그냥 영화보러 가니까 신경 좀 썼지.{/cps}"
        # 노조미가 놀란 표정
        show nozomi summer surprised at nozomi_center
        B "{cps=30}!!!{/cps}"
        # 장난스럽게 웃지만 부끄러워하는 표정
        show nozomi summer shy at nozomi_center
        B "{cps=30}오호~? 나랑 영화본다고 신경 좀 쓰셨다 이거지?{/cps}"
        M "{cps=27.5}뭐... 그렇게 되나?{/cps}"
        # 노조미가 얼굴을 붉히며 시선을 피함
        show nozomi summer shy at nozomi_center
        B "{cps=10}...멋있네.{/cps}"
        M "{cps=27.5}응? 뭐라고?{/cps}"
        # 당황하며 소리치는 표정
        show nozomi summer flustered at nozomi_center
        B "{cps=30}아무것도 아니야!{/cps}"
        show nozomi summer annoyed at nozomi_center
        B "{cps=30}빨리 들어가기나 해!{/cps}"
        "{cps=21}뭐야 저 녀석...?{/cps}"
    # 영화관 내부 로비로 이동
    M "{cps=27.5}그나저나 노조미.{/cps}"
    show nozomi summer question at nozomi_center
    B "{cps=30}응?{/cps}"
    M "{cps=27.5}왜 하필 로맨스 영화야?{/cps}"
    # 노조미가 당황하는 표정
    show nozomi summer flustered at nozomi_center
    B "{cps=3}ㅁㅁ...{/cps}{w=0.3}{cps=30}뭐?{/cps}"
    show nozomi summer shy at nozomi_center
    B "{cps=30}받은거니까 어쩔 수 없잖아!{/cps}"
    M "{cps=27.5}아니 뭐... 그냥 궁금해서.{/cps}"
    # 노조미가 시선을 피하며
    show nozomi summer shy at nozomi_center
    B "{cps=30}내가 보고싶어서 가져온것도 아니고...{/cps}"
    show nozomi summer shy at nozomi_center
    B "{cps=30}티켓이 두개니까! 어쩔 수 없이 너랑 보는거라고!{/cps}"
    M "{cps=27.5}알았어 알았어. 누가 뭐라했냐?{/cps}"
    show nozomi summer annoyed at nozomi_center
    B "{cps=30}흥!{/cps}"
    "{cps=21}그냥 물어본건데 왜 저렇게 화를 내는거야?{/cps}"
    # 팝콘과 음료를 구매
    # 영화 상영관 내부로 이동
    # 배경 전환: movie
    $ story_bgm("romance")
    $ story_clear_fx()
    scene bg movie
    with dissolve
    show nozomi summer happy at nozomi_center
    B "{cps=30}[player_given_name!q]! 팝콘 줘!{/cps}"
    M "{cps=27.5}네 앞에 있잖아.{/cps}"
    show nozomi summer happy at nozomi_center
    B "{cps=30}손이 안 닿아!{/cps}"
    M "{cps=27.5}에휴... 여기.{/cps}"
    show nozomi summer happy at nozomi_center
    B "{cps=30}히히~ 고마워!{/cps}"
    # 상영관 조명이 어두워짐
    # 영화 시작
    "{cps=21}처음에는 평범한 로맨스 영화였다.{/cps}"
    "{cps=21}두 남녀가 만나고, 서로에게 호감을 느끼고...{/cps}"
    "{cps=21}뭐... 어디서 많이 본 전개다.{/cps}"
    # 노조미가 팝콘을 먹으며 영화에 집중함
    show nozomi summer normal at nozomi_center
    B "{cps=15}오오...{/cps}"
    M "{cps=10}재밌어?{/cps}"
    show nozomi summer normal at nozomi_center
    B "{cps=15}쉿! 조용히 해봐.{/cps}"
    "{cps=21}엄청 집중하고 있네...{/cps}"
    # 영화 속 두 인물이 서로에게 마음을 고백함
    # 잔잔한 배경음
    # 두 인물이 입맞춤을 나눈 뒤 화면이 천천히 어두워짐
    "{cps=21}...{/cps}"
    "{cps=21}어라?{/cps}"
    # 노조미가 얼굴을 붉힘
    # 팝콘을 먹던 손이 멈춤
    show nozomi summer shy at nozomi_center
    B "{cps=5}...{/cps}"
    "{cps=21}아까까지만 해도 팝콘을 열심히 먹던 녀석이...{/cps}"
    "{cps=21}갑자기 조용해졌다.{/cps}"
    menu:
        "노조미의 반응이 궁금하다. 노조미를 바라본다.":
            $ renpy.block_rollback()
            $ v2_gain("B", 2)
            $ renpy.block_rollback()
            call v2_movie_b_success
        "영화 내용이... 내가 봐도 부끄럽다. 손으로 얼굴을 가린다.":
            $ renpy.block_rollback()
            call v2_movie_b_normal
    $ story_clear_fx()
    return

label v2_movie_b_success:
    # [영화관-B 성공] 노조미를 바라보는 선택지
    # 센토가 고개를 돌려 노조미를 바라봄
    # 노조미가 얼굴이 빨개진 채 영화 화면만 바라봄
    "{cps=21}!!!{/cps}"
    "{cps=21}저 녀석... 얼굴이 완전히 빨개졌다!{/cps}"
    # 노조미가 센토의 시선을 눈치챔
    show nozomi summer shy at nozomi_center
    B "{cps=10}...뭐.{/cps}"
    M "{cps=10}아니? 아무것도.{/cps}"
    # 더욱 부끄러워하는 노조미
    show nozomi summer shy at nozomi_center
    B "{cps=10}ㅂ... 보지마...{/cps}"
    M "{cps=10}왜?{/cps}"
    # 눈을 질끈 감고 작은 목소리로
    show nozomi summer shy at nozomi_center
    B "{cps=15}아 진짜...!{/cps}"
    show nozomi summer shy at nozomi_center
    B "{cps=10}부끄러우니까 보지 말라고...{/cps}"
    "{cps=21}푸흡...{/cps}"
    "{cps=21}평소에는 그렇게 당당하던 녀석이 말이야.{/cps}"
    "{cps=21}이런 모습은 또 처음 보는걸.{/cps}"
    M "{cps=10}알았어 알았어.{/cps}"
    # 센토가 웃으며 다시 영화 화면을 바라봄
    # 노조미는 여전히 부끄러운 표정
    show nozomi summer shy at nozomi_center
    B "{cps=10}...바보.{/cps}"
    # 영화가 끝나고 상영관 조명이 켜짐
    # 영화관 외부 배경으로 전환
    # 배경 전환: movie_out
    $ story_bgm("warm")
    $ story_clear_fx()
    scene bg movie_out
    with dissolve
    M "{cps=27.5}으아~ 재밌었다.{/cps}"
    M "{cps=27.5}노조미는 어땠어?{/cps}"
    # 노조미가 얼굴을 붉히며 말을 더듬음
    show nozomi summer shy at nozomi_center
    B "{cps=3}ㅇㅇ...{/cps}{w=0.3}{cps=30}응?{/cps}"
    show nozomi summer shy at nozomi_center
    B "{cps=3}ㅈ...{/cps}{w=0.3}{cps=30}잘 봤지 뭐!{/cps}"
    M "{cps=27.5}뭐야? 아직도 부끄러워?{/cps}"
    # 당황하며 소리치는 노조미
    show nozomi summer flustered at nozomi_center
    B "{cps=30}아니거든?!{/cps}"
    show nozomi summer shy at nozomi_center
    B "{cps=30}그냥 영화가...{w=0.3} 그게...{/cps}"
    # 고개를 푹 숙이며
    show nozomi summer shy at nozomi_center
    B "{cps=24}으으...{/cps}"
    show nozomi summer happy at nozomi_center
    B "{cps=30}아 몰라! 재밌었다고!{/cps}"
    M "{cps=27.5}하하하! 알았어.{/cps}"
    # 노조미가 부끄러워하지만 살짝 웃는 표정
    show nozomi summer shy at nozomi_center
    B "{cps=24}그나저나...{/cps}"
    show nozomi summer smile at nozomi_center
    B "{cps=30}오늘 같이 와줘서 고마워.{/cps}"
    M "{cps=27.5}뭐, 다음에 또 보러오면 되지.{/cps}"
    # 노조미가 놀란 표정
    show nozomi summer surprised at nozomi_center
    B "{cps=30}!!!{/cps}"
    # 밝게 웃는 표정
    show nozomi summer happy at nozomi_center
    B "{cps=30}히히... 그래!{/cps}"
    show nozomi summer smile at nozomi_center
    B "{cps=30}그럼 학교에서 봐!{/cps}"
    # 노조미가 뛰어가다가 뒤돌아봄
    show nozomi summer smile at nozomi_center
    B "{cps=30}다음엔 네가 티켓 사는거다~!!{/cps}"
    M "{cps=27.5}알았다~!{/cps}"
    # 노조미가 떠남
    "{cps=21}...{/cps}"
    "{cps=21}노조미한테도 저런 모습이 있었구나.{/cps}"
    "{cps=21}오랫동안 알고 지냈는데도 아직 모르는게 많네.{/cps}"
    $ story_clear_fx()
    return

label v2_movie_b_normal:
    # [영화관-B 일반] 센토가 얼굴을 가리는 선택지
    # 센토가 양손으로 얼굴을 가림
    M "{cps=10}으으...{/cps}"
    # 노조미가 센토를 바라봄
    # 어이없고 질색하는 표정
    show nozomi summer annoyed at nozomi_center
    B "{cps=15}...너 뭐해?{/cps}"
    M "{cps=10}아니... 좀 부끄러워서.{/cps}"
    # 노조미가 한심하다는 듯 바라봄
    show nozomi summer annoyed at nozomi_center
    B "{cps=15}으엑...{/cps}"
    show nozomi summer annoyed at nozomi_center
    B "{cps=15}너 왜이래 진짜...?{/cps}"
    M "{cps=10}너는 안 부끄러워?{/cps}"
    # 노조미가 순간 당황함
    show nozomi summer shy at nozomi_center
    B "{cps=5}ㄴ...{/cps}{w=0.3}{cps=15}난 아니거든?{/cps}"
    show nozomi summer shy at nozomi_center
    B "{cps=15}그냥 영화잖아!{/cps}"
    M "{cps=10}아까부터 얼굴이 빨간거 같은데...{/cps}"
    # 노조미가 인상을 쓰며
    show nozomi summer annoyed at nozomi_center
    B "{cps=15}조용히 해! 영화나 봐!{/cps}"
    M "{cps=10}네에...{/cps}"
    "{cps=21}뭐야... 자기도 부끄러우면서.{/cps}"
    # 영화 종료
    # 영화관 외부로 전환
    # 배경 전환: movie_out
    $ story_bgm("warm")
    $ story_clear_fx()
    scene bg movie_out
    with dissolve
    show nozomi summer smile at nozomi_center
    B "{cps=30}으아~ 잘 봤다!{/cps}"
    M "{cps=27.5}생각보다 재밌었네.{/cps}"
    show nozomi summer smile at nozomi_center
    B "{cps=30}그치? 내가 뭐랬어!{/cps}"
    M "{cps=27.5}네가 고른 영화도 아니라며?{/cps}"
    # 노조미가 당황한 표정
    show nozomi summer flustered at nozomi_center
    B "{cps=30}아잇! 아무튼!{/cps}"
    # 노조미가 웃는 표정
    show nozomi summer smile at nozomi_center
    B "{cps=30}오늘 재밌었어. 다음에 또 보자!{/cps}"
    M "{cps=27.5}그래. 조심해서 가.{/cps}"
    show nozomi summer smile at nozomi_center
    B "{cps=30}응! 안녕~{/cps}"
    # 노조미가 떠남
    "{cps=21}오랜만에 노조미와 놀러오니 옛날 생각도 나고...{/cps}"
    "{cps=21}나름 괜찮은 하루였다.{/cps}"
    $ story_clear_fx()
    return
