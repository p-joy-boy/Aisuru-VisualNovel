label v2_b5:
    $ story_bgm("activity")
    # [B05 공통] 휴일 오후
    # 배경: 강변 자전거 도로
    # 배경 전환: bicycle_path
    $ story_clear_fx()
    scene bg bicycle_path
    with dissolve
    # 효과음: 자전거 벨, 바람, 새소리
    # 밝고 경쾌한 일상 BGM
    "{cps=21}뜨거웠던 여름이 지나고 선선한 바람이 불어오기 시작했다.{/cps}"
    "{cps=21}오랜만에 아무런 일정도 없는 휴일이다.{/cps}"
    M "{cps=27.5}이야아~ 날씨 좋다!{/cps}"
    # 자전거 벨 소리
    show nozomi sport smile at nozomi_center
    B "{cps=30}어이~ [aisuru_name_stretched(2)!q]!!{/cps}"
    M "{cps=27.5}응?{/cps}"
    # 자전거를 타고 나타나는 노조미
    show nozomi sport happy at nozomi_center
    B "{cps=30}히히~ 안녕!{/cps}"
    M "{cps=27.5}뭐야? 자전거 타고 있었어?{/cps}"
    show nozomi sport happy at nozomi_center
    B "{cps=30}응! 날씨가 너무 좋잖아!{/cps}"
    show nozomi sport smile at nozomi_center
    B "{cps=30}이런 날에 집에만 있으면 얼마나 아까운데~{/cps}"
    M "{cps=27.5}하긴... 그렇긴 하지.{/cps}"
    show nozomi sport happy at nozomi_center
    B "{cps=30}아! 맞다!{/cps}"
    show nozomi sport happy at nozomi_center
    B "{cps=30}너도 나랑 같이 자전거 탈래?{/cps}"
    show nozomi sport happy at nozomi_center
    B "{cps=30}저기 자전거 빌리는 곳도 있거든!{/cps}"
    menu:
        "노조미와 함께 자전거를 탄다.":
            $ renpy.block_rollback()
            $ v2_gain("B", 3)
            $ renpy.block_rollback()
            call v2_b5_success
        "오늘은 그냥 쉬고 싶다.":
            $ renpy.block_rollback()
            call v2_b5_normal
    $ story_clear_fx()
    return

label v2_b5_success:
    M "{cps=27.5}좋아! 오랜만에 한번 타볼까?{/cps}"
    show nozomi sport smile at nozomi_center
    B "{cps=30}오오오~!!{/cps}"
    show nozomi sport happy at nozomi_center
    B "{cps=30}그럼 빨리 가자!{/cps}"
    # 화면 전환
    # 두 사람이 자전거를 타고 강변을 달림
    "{cps=21}페달을 밟을 때마다 선선한 바람이 얼굴을 스쳐 지나간다.{/cps}"
    "{cps=21}햇빛을 머금은 강물은 마치 수천 개의 작은 보석을 흩뿌려 놓은 것처럼 반짝였다.{/cps}"
    show nozomi sport smile at nozomi_center
    B "{cps=30}으아아아~!! 기분 좋다아!!{/cps}"
    M "{cps=27.5}야야! 앞에 봐!{/cps}"
    show nozomi sport confident at nozomi_center
    B "{cps=30}알고 있거든?!{/cps}"
    # 시간이 흐르는 연출
    # 강변 쉼터
    M "{cps=27.5}후우... 잠깐 쉬었다 가자.{/cps}"
    show nozomi sport confident at nozomi_center
    B "{cps=30}뭐야~ 벌써 지쳤어?{/cps}"
    M "{cps=27.5}아니거든! 목말라서 그래!{/cps}"
    show nozomi sport happy at nozomi_center
    B "{cps=30}히히~ 알았어 알았어.{/cps}"
    # 두 사람이 벤치에 앉음
    # 음료수 캔 따는 소리
    show nozomi sport smile at nozomi_center
    B "{cps=30}캬아아~ 시원하다!{/cps}"
    M "{cps=27.5}너 아저씨 같아...{/cps}"
    show nozomi sport surprised at nozomi_center
    B "{cps=40}뭐?!{/cps}"
    M "{cps=27.5}푸하하하하!!{/cps}"
    show nozomi sport annoyed at nozomi_center
    B "{cps=30}흥!{/cps}"
    # 노조미가 볼을 부풀림
    show nozomi sport smile at nozomi_center
    "{cps=21}잠시 후, 노조미는 언제 화를 냈냐는 듯 다시 웃기 시작했다.{/cps}"
    show nozomi sport smile at nozomi_center
    B "{cps=30}있잖아, [player_given_name!q].{/cps}"
    M "{cps=27.5}응?{/cps}"
    show nozomi sport smile at nozomi_center
    B "{cps=30}우리 어릴 때도 이렇게 자전거 타고 놀았잖아.{/cps}"
    M "{cps=27.5}아~ 그랬었지.{/cps}"
    show nozomi sport confident at nozomi_center
    B "{cps=30}너 처음에 자전거 못 타서 엄청 울었는데!{/cps}"
    M "{cps=27.5}야! 그걸 아직도 기억해?!{/cps}"
    show nozomi sport happy at nozomi_center
    B "{cps=30}당연하지! 아하하하!!{/cps}"
    M "{cps=27.5}으으...{/cps}"
    # 노조미가 밝게 웃음
    "{cps=21}참 신기하다.{/cps}"
    "{cps=21}몇 년이나 지난 이야기를 나누고 있는데도 어제 일처럼 생생하게 느껴진다.{/cps}"
    show nozomi sport happy at nozomi_center
    B "{cps=30}앞으로도 가끔 이렇게 놀러 나오자!{/cps}"
    M "{cps=27.5}그래. 좋지!{/cps}"
    show nozomi sport smile at nozomi_center
    B "{cps=30}약속이다~?!{/cps}"
    M "{cps=27.5}응!{/cps}"
    # 노조미가 환하게 웃음
    # 강변 풍경으로 전환
    "{cps=21}그렇게 별다른 목적지도 없이 달렸던 오후.{/cps}"
    "{cps=21}아무것도 특별할 것 없는 하루였지만...{/cps}"
    "{cps=21}이상하리만큼 오래 기억에 남을 것 같았다.{/cps}"
    $ story_clear_fx()
    return

label v2_b5_normal:
    M "{cps=27.5}미안~ 오늘은 좀 쉬고 싶어서.{/cps}"
    show nozomi sport surprised at nozomi_center
    B "{cps=30}에에에~?{/cps}"
    show nozomi sport annoyed at nozomi_center
    B "{cps=30}이렇게 날씨가 좋은데?!{/cps}"
    M "{cps=27.5}다음에 같이 타자.{/cps}"
    show nozomi sport sad at nozomi_center
    B "{cps=30}힝... 알았어.{/cps}"
    show nozomi sport smile at nozomi_center
    B "{cps=30}그럼 나 혼자 실컷 놀다 올거야!{/cps}"
    M "{cps=27.5}그래~ 조심해서 타!{/cps}"
    # 자전거 벨 소리
    # 노조미 퇴장
    show nozomi sport smile at nozomi_center
    B "{cps=30}안녀어어엉~!!{/cps}"
    hide nozomi
    "{cps=21}멀어지는 노조미의 목소리가 바람에 섞여 사라졌다.{/cps}"
    $ story_clear_fx()
    return

label v2_trip:
    $ story_bgm("activity")
    # [수학여행 공통]
    # 배경: 학교 앞 관광버스
    # 배경 전환: smp_front_day1
    $ story_clear_fx()
    scene bg smp_front_day1
    with dissolve
    # 효과음: 학생들의 웅성거림, 버스 엔진
    # 밝고 활기찬 BGM
    "{cps=21}학생이라면 누구나 손꼽아 기다리는 날.{/cps}"
    "{cps=21}드디어 수학여행 당일이 찾아왔다!!!{/cps}"
    M "{cps=27.5}으아아아~ 드디어!!{/cps}"
    "{cps=21}며칠 동안 학교 수업을 듣지 않아도 된다니!!{/cps}"
    "{cps=21}이 얼마나 아름다운 일인가!!{/cps}"
    "선생님" "자자! 인원 확인할 테니까 다들 자리에 앉아!"
    # 버스 내부로 화면 전환
    # 배경 전환: bus
    $ story_clear_fx()
    scene bg bus
    with dissolve
    "{cps=21}평소 같았으면 졸음에 잠겨 있을 시간인데도 버스 안은 학생들의 웃음소리로 가득했다.{/cps}"
    $ v2_focus = v2_higher()
    if v2_focus == "A":
        call v2_trip_a
        $ v2_gain("A", 4)
        $ renpy.block_rollback()
    else:
        call v2_trip_b
        $ v2_gain("B", 4)
        $ renpy.block_rollback()
    $ story_clear_fx()
    return

label v2_trip_a:
    $ story_bgm("date")
    # [수학여행-A]
    # 배경: 관광버스 내부
    hide A_smiling
    hide v2_a
    show kokone summer normal at kokone_left
    A "{cps=24}[player_given_name!q] 씨~!{/cps}"
    M "{cps=27.5}엇! 코코네!{/cps}"
    show kokone summer normal at kokone_left
    A "{cps=24}혹시 옆자리에 아무도 없나요?{/cps}"
    M "{cps=27.5}응! 아무도 없어!{/cps}"
    show kokone summer normal at kokone_left
    A "{cps=24}그럼 실례할게요~{/cps}"
    # 코코네가 옆자리에 앉음
    "{cps=21}뭐... 뭐야?!{/cps}"
    "{cps=21}수학여행 첫날부터 코코네와 나란히 앉아서 이동한다니!!{/cps}"
    "{cps=21}벌써부터 성공적인 수학여행이 될 것 같다.{/cps}"
    show kokone summer happy at kokone_left
    A "{cps=24}후훗~ [player_given_name!q] 씨도 많이 기대되시나 봐요?{/cps}"
    M "{cps=27.5}그럼! 수학여행이잖아!{/cps}"
    show kokone summer happy at kokone_left
    A "{cps=24}저도 어젯밤에 잠을 제대로 못 잤거든요.{/cps}"
    M "{cps=27.5}코코네도?{/cps}"
    show kokone summer happy at kokone_left
    A "{cps=24}네! 너무 기대돼서요!{/cps}"
    "{cps=21}의외다...{/cps}"
    "{cps=21}항상 침착하고 어른스러운 코코네에게도 이런 모습이 있었구나.{/cps}"
    # 버스 출발
    # 창밖 풍경이 지나가는 연출
    show kokone summer happy at kokone_left
    A "{cps=24}와아...!{/cps}"
    show kokone summer happy at kokone_left
    A "{cps=24}[player_given_name!q] 씨! 저기 보세요!{/cps}"
    M "{cps=27.5}오오~ 예쁘다!{/cps}"
    # 코코네가 창밖을 바라보며 미소 지음
    "{cps=21}창문을 통해 들어오는 아침 햇살이 코코네의 얼굴을 부드럽게 비추었다.{/cps}"
    "{cps=21}평소보다 한층 들떠 있는 모습이 어쩐지 귀엽게 느껴진다.{/cps}"
    # 시간이 흐르는 연출
    # 버스 내부가 조용해짐
    show kokone summer happy at kokone_left
    A "{cps=24}으음...{/cps}"
    M "{cps=27.5}졸려?{/cps}"
    show kokone summer happy at kokone_left
    A "{cps=24}아뇨... 괜찮아요...{/cps}"
    # 코코네가 졸기 시작함
    "{cps=21}괜찮다는 말과는 달리 코코네의 눈꺼풀은 점점 무거워지고 있었다.{/cps}"
    # 코코네가 센토의 어깨에 기대어 잠듦
    M "{cps=10}...?!{/cps}"
    "{cps=21}어...?{/cps}"
    "{cps=21}어어어어어?!{/cps}"
    "{cps=21}코코네의 머리가 내 어깨 위에 살포시 내려앉았다.{/cps}"
    M "{cps=10}코... 코코네...?{/cps}"
    show kokone summer happy at kokone_left
    A "{cps=10}으음...{/cps}"
    "{cps=21}완전히 잠들어 버렸다.{/cps}"
    "{cps=21}깨우기도 그렇고...{/cps}"
    "{cps=21}그렇다고 움직일 수도 없고...{/cps}"
    "{cps=21}으아아아!! 어떡하지?!{/cps}"
    # 센토가 움직이지 않고 창밖을 바라봄
    "{cps=21}결국 코코네가 깨어날 때까지 가만히 있기로 했다.{/cps}"
    # 시간 경과
    # 버스 도착 안내 방송
    "선생님" "자~ 다들 일어나! 이제 거의 다 왔다!"
    show kokone summer happy at kokone_left
    A "{cps=24}으으음...{/cps}"
    show kokone summer happy at kokone_left
    A "{cps=24}...네?{/cps}"
    # 코코네가 자신이 기대고 있었다는 사실을 알아차림
    show kokone summer happy at kokone_left
    A "{cps=40}흐아앗!!{/cps}"
    M "{cps=27.5}잘 잤어?{/cps}"
    show kokone summer happy at kokone_left
    A "{cps=24}ㅈ... 제가...{/cps}"
    show kokone summer happy at kokone_left
    A "{cps=24}[player_given_name!q] 씨 어깨에 기대서 잔 건가요?!{/cps}"
    M "{cps=27.5}응. 엄청 잘 자던데?{/cps}"
    show kokone summer happy at kokone_left
    A "{cps=24}죄... 죄송해요!!{/cps}"
    M "{cps=27.5}괜찮아! 괜찮아!{/cps}"
    show kokone summer happy at kokone_left
    A "{cps=24}으으으... 부끄러워요...{/cps}"
    # 코코네가 얼굴을 가림
    "{cps=21}수학여행은 아직 시작도 하지 않았는데...{/cps}"
    "{cps=21}나는 이미 충분히 행복한 것 같다.{/cps}"
    # 화면 전환
    # 관광지 전경
    # 배경 전환: rural_tourism
    $ story_clear_fx()
    scene bg rural_tourism
    with dissolve
    # 학생들의 웅성거림
    "선생님" "지금부터 자유시간이니까 정해진 시간까지 돌아오도록 해!"
    hide A_smiling
    hide v2_a
    show kokone summer normal at kokone_left
    A "{cps=24}[player_given_name!q] 씨! 저쪽으로 가봐요!{/cps}"
    M "{cps=27.5}그래!{/cps}"
    # 관광지 풍경
    # 두 사람이 함께 구경하는 연출
    show kokone summer normal at kokone_left
    A "{cps=24}와아~ 정말 예쁘네요!{/cps}"
    M "{cps=27.5}그러게!{/cps}"
    show kokone summer normal at kokone_left
    A "{cps=24}[player_given_name!q] 씨! 여기서 사진 한 장 찍을까요?{/cps}"
    M "{cps=27.5}응? 나랑?{/cps}"
    show kokone summer normal at kokone_left
    A "{cps=24}그럼 누구랑 찍겠어요~{/cps}"
    M "{cps=27.5}아하하... 그러네.{/cps}"
    # 두 사람이 나란히 서서 사진을 찍음
    # 카메라 셔터 소리
    $ story_fx("camera")
    # 흰색 플래시 연출
    show kokone summer happy at kokone_left
    A "{cps=24}후훗~ 잘 나왔네요!{/cps}"
    show kokone summer happy at kokone_left
    A "{cps=24}나중에 보내드릴게요.{/cps}"
    M "{cps=27.5}고마워!{/cps}"
    # 기념품 가게 앞으로 이동
    call v2_a18
    # 관광지 외부, 늦은 오후
    # 배경 전환: rural_tourism
    $ story_clear_fx()
    scene bg rural_tourism
    with dissolve
    hide A_smiling
    hide v2_a
    show kokone summer normal at kokone_left
    A "{cps=24}벌써 시간이 이렇게 됐네요...{/cps}"
    M "{cps=27.5}그러게. 시간이 너무 빨리 간다.{/cps}"
    show kokone summer normal at kokone_left
    A "{cps=24}오늘 정말 즐거웠어요.{/cps}"
    M "{cps=27.5}나도!{/cps}"
    show kokone summer normal at kokone_left
    A "{cps=24}평소에는 해야 할 일이 많아서 이렇게 마음 편하게 놀 기회가 별로 없었거든요.{/cps}"
    show kokone summer normal at kokone_left
    A "{cps=24}오늘만큼은 아무 생각 없이 즐길 수 있었던 것 같아요.{/cps}"
    M "{cps=27.5}그럼 앞으로도 가끔 이렇게 놀러 다니자!{/cps}"
    show kokone summer normal at kokone_left
    A "{cps=24}...!{/cps}"
    show kokone summer happy at kokone_left
    A "{cps=24}후훗~ 좋아요!{/cps}"
    # 코코네가 환하게 미소 지음
    "{cps=21}학교에서 모두의 기대를 받는 가희, 마시로 코코네.{/cps}"
    "{cps=21}하지만 지금 내 앞에서 웃고 있는 사람은 그저 평범한 여행을 즐기는 코코네였다.{/cps}"
    "{cps=21}나는 그녀의 이런 모습이 좋다.{/cps}"
    call v2_trip_a_night
    $ story_clear_fx()
    return

label v2_a18:
    # [A18 종속 이벤트]
    # 배경: 관광지 기념품 가게
    # 배경 전환: souvenir_shop
    $ story_clear_fx()
    scene bg souvenir_shop
    with dissolve
    # 효과음: 가게 출입문 종소리
    hide A_smiling
    hide v2_a
    show kokone summer surprised at kokone_left
    A "{cps=24}어머! [player_given_name!q] 씨!{/cps}"
    show kokone summer surprised at kokone_left
    A "{cps=24}저기 기념품 가게가 있어요!{/cps}"
    M "{cps=27.5}한번 들어가 볼까?{/cps}"
    show kokone summer happy at kokone_left
    A "{cps=24}네! 좋아요!{/cps}"
    # 기념품 가게 내부
    "{cps=21}가게 안에는 형형색색의 기념품들이 빼곡하게 진열되어 있었다.{/cps}"
    show kokone summer happy at kokone_left
    A "{cps=24}와아...!{/cps}"
    show kokone summer happy at kokone_left
    A "{cps=24}귀여운 것들이 정말 많네요!{/cps}"
    # 코코네가 작은 열쇠고리를 바라봄
    show kokone summer happy at kokone_left
    A "{cps=24}후훗~ 귀여워라...{/cps}"
    M "{cps=27.5}마음에 들어?{/cps}"
    show kokone summer happy at kokone_left
    A "{cps=24}네! 그런데 그냥 구경만 하려구요.{/cps}"
    menu:
        "코코네에게 기념품을 선물한다.":
            $ renpy.block_rollback()
            $ v2_gain("A", 2)
            $ renpy.block_rollback()
            call v2_a18_success
        "함께 구경만 한다.":
            $ renpy.block_rollback()
            call v2_a18_normal
    $ story_clear_fx()
    return

label v2_a18_success:
    M "{cps=27.5}잠깐만 기다려봐!{/cps}"
    hide A_smiling
    hide v2_a
    show kokone summer normal at kokone_left
    A "{cps=24}네...?{/cps}"
    # 계산대에서 기념품 구매
    # 계산 효과음
    M "{cps=27.5}자! 짠~!!{/cps}"
    show kokone summer normal at kokone_left
    A "{cps=24}...!{/cps}"
    show kokone summer normal at kokone_left
    A "{cps=24}저한테 주시는 거예요?{/cps}"
    M "{cps=27.5}응! 오늘 같이 놀러 온 기념으로!{/cps}"
    show kokone summer happy at kokone_left
    A "{cps=24}와아... 정말 감사합니다!{/cps}"
    # 코코네가 기념품을 소중하게 바라봄
    show kokone summer happy at kokone_left
    A "{cps=24}그럼 저도 하나 사야겠네요.{/cps}"
    M "{cps=27.5}응?{/cps}"
    # 코코네가 같은 종류의 열쇠고리를 구매
    show kokone summer happy at kokone_left
    A "{cps=24}자! [player_given_name!q] 씨 것도요!{/cps}"
    M "{cps=27.5}엇?!{/cps}"
    show kokone summer happy at kokone_left
    A "{cps=24}후훗~ 이제 같은 기념품을 가지고 있네요.{/cps}"
    M "{cps=27.5}고마워... 코코네!{/cps}"
    show kokone summer happy at kokone_left
    A "{cps=24}잃어버리시면 안 된다구요~?{/cps}"
    M "{cps=27.5}당연하지!{/cps}"
    "{cps=21}손바닥 위에 놓인 작은 열쇠고리.{/cps}"
    "{cps=21}평범한 물건이지만 오늘의 추억을 담고 있다고 생각하니 조금 특별하게 느껴졌다.{/cps}"
    $ story_clear_fx()
    return

label v2_a18_normal:
    M "{cps=27.5}그러게. 귀엽네!{/cps}"
    hide A_smiling
    hide v2_a
    show kokone summer normal at kokone_left
    A "{cps=24}그렇죠~?{/cps}"
    # 두 사람이 다른 기념품을 구경함
    show kokone summer normal at kokone_left
    A "{cps=24}앗! 이제 슬슬 돌아가야겠어요.{/cps}"
    M "{cps=27.5}벌써?{/cps}"
    show kokone summer normal at kokone_left
    A "{cps=24}네! 구경하다 보니 시간이 금방 지나갔네요.{/cps}"
    M "{cps=27.5}그럼 가자!{/cps}"
    $ story_clear_fx()
    return

label v2_trip_b:
    $ story_bgm("date")
    # [수학여행-B]
    # 배경: 관광버스 내부
    show nozomi autumn happy at nozomi_center
    B "{cps=40}[aisuru_name_stretched(3)!q]~!!{/cps}"
    M "{cps=27.5}으악!!{/cps}"
    show nozomi autumn happy at nozomi_center
    B "{cps=30}히히~ 놀랐지?!{/cps}"
    M "{cps=27.5}아니 아침부터 왜 이렇게 시끄러워?!{/cps}"
    show nozomi autumn happy at nozomi_center
    B "{cps=30}수학여행인데 당연히 신나야지!!{/cps}"
    # 노조미가 센토 옆자리에 앉음
    M "{cps=27.5}뭐야? 여기 앉게?{/cps}"
    show nozomi autumn worried at nozomi_center
    B "{cps=30}응! 왜? 싫어?{/cps}"
    M "{cps=27.5}아니. 뭐...{/cps}"
    show nozomi autumn smile at nozomi_center
    B "{cps=30}그럼 됐네~!{/cps}"
    # 노조미가 가방에서 과자를 꺼냄
    show nozomi autumn smile at nozomi_center
    B "{cps=30}짜잔~!!{/cps}"
    M "{cps=27.5}뭐야?!{/cps}"
    # 각종 과자와 음료수
    M "{cps=27.5}너 수학여행 가는 거 맞아?{/cps}"
    M "{cps=27.5}무슨 편의점을 통째로 들고 왔어?!{/cps}"
    show nozomi autumn confident at nozomi_center
    B "{cps=30}히히~ 준비성이 철저하다고 해줄래?{/cps}"
    M "{cps=27.5}그건 준비성이 아니라 식탐인데...{/cps}"
    show nozomi autumn annoyed at nozomi_center
    B "{cps=40}야!!{/cps}"
    # 가벼운 화면 흔들림
    M "{cps=27.5}아하하하하!!{/cps}"
    # 버스 출발
    # 과자 봉지 뜯는 소리
    show nozomi autumn happy at nozomi_center
    B "{cps=30}자! 너도 먹어!{/cps}"
    M "{cps=27.5}오~ 고마워!{/cps}"
    # 시간 경과
    # 버스 안이 조용해짐
    show nozomi autumn annoyed at nozomi_center
    B "{cps=30}아아아~ 심심해...{/cps}"
    M "{cps=27.5}출발한 지 얼마나 됐다고 벌써 그래?{/cps}"
    show nozomi autumn happy at nozomi_center
    B "{cps=30}그럼 끝말잇기 하자!{/cps}"
    M "{cps=27.5}갑자기?{/cps}"
    show nozomi autumn happy at nozomi_center
    B "{cps=30}사과!{/cps}"
    M "{cps=27.5}과자.{/cps}"
    show nozomi autumn normal at nozomi_center
    B "{cps=30}자동차!{/cps}"
    M "{cps=27.5}차가버섯.{/cps}"
    show nozomi autumn surprised at nozomi_center
    B "{cps=30}...{/cps}"
    show nozomi autumn surprised at nozomi_center
    B "{cps=30}뭐야 그게?!{/cps}"
    M "{cps=27.5}버섯인데?{/cps}"
    show nozomi autumn annoyed at nozomi_center
    B "{cps=30}아니 시작하자마자 끝내면 어떡해!!{/cps}"
    M "{cps=27.5}푸하하하하!!{/cps}"
    show nozomi autumn annoyed at nozomi_center
    B "{cps=30}아 몰라! 안 해!{/cps}"
    # 노조미가 볼을 부풀림
    "{cps=21}덕분에 지루할 틈이 없었다.{/cps}"
    # 시간 경과
    # 관광지 도착
    # 배경 전환: rural_tourism
    $ story_clear_fx()
    scene bg rural_tourism
    with dissolve
    "선생님" "자~ 지금부터 자유시간이다! 정해진 시간까지 돌아와!"
    show nozomi autumn happy at nozomi_center
    B "{cps=30}와아아아!!{/cps}"
    show nozomi autumn happy at nozomi_center
    B "{cps=30}[player_given_name!q]! 빨리 가자!!{/cps}"
    M "{cps=27.5}야야! 천천히 가!!{/cps}"
    # 관광지 전경
    # 두 사람이 관광지를 돌아다님
    show nozomi autumn happy at nozomi_center
    B "{cps=30}우와! 저기 봐봐!{/cps}"
    show nozomi autumn happy at nozomi_center
    B "{cps=30}저기도 가보고 싶어!{/cps}"
    M "{cps=27.5}넌 체력이 무슨...{/cps}"
    show nozomi autumn happy at nozomi_center
    B "{cps=30}히히~ 빨리빨리!{/cps}"
    # 관광지 포토존
    show nozomi autumn happy at nozomi_center
    B "{cps=30}[player_given_name!q]! 사진 찍자!{/cps}"
    M "{cps=27.5}그래!{/cps}"
    show nozomi autumn smile at nozomi_center
    B "{cps=30}자~ 하나! 둘! 셋!{/cps}"
    # 카메라 셔터 소리
    $ story_fx("camera")
    # 흰색 플래시
    show nozomi autumn happy at nozomi_center
    B "{cps=30}푸흡!!{/cps}"
    M "{cps=27.5}왜?{/cps}"
    show nozomi autumn happy at nozomi_center
    B "{cps=30}너 표정 진짜 웃겨!!{/cps}"
    M "{cps=27.5}야! 지워!{/cps}"
    show nozomi autumn smile at nozomi_center
    B "{cps=30}싫은데~?{/cps}"
    show nozomi autumn happy at nozomi_center
    B "{cps=30}평생 간직할 거야! 아하하하!!{/cps}"
    M "{cps=27.5}으아아아!!{/cps}"
    # 관광지 풍경으로 전환
    # 늦은 오후
    "{cps=21}이곳저곳을 돌아다니다 보니 어느덧 해가 기울기 시작했다.{/cps}"
    show nozomi autumn smile at nozomi_center
    B "{cps=30}으으으~ 많이 걸었다!{/cps}"
    M "{cps=27.5}이제야 힘들어?{/cps}"
    show nozomi autumn annoyed at nozomi_center
    B "{cps=30}나도 사람이거든?!{/cps}"
    M "{cps=27.5}아하하하!!{/cps}"
    # 두 사람이 벤치에 앉음
    show nozomi autumn happy at nozomi_center
    B "{cps=30}오늘 진짜 재밌었다.{/cps}"
    M "{cps=27.5}응. 나도.{/cps}"
    show nozomi autumn happy at nozomi_center
    B "{cps=30}내일도 같이 놀 거지?{/cps}"
    M "{cps=27.5}당연하지!{/cps}"
    show nozomi autumn happy at nozomi_center
    B "{cps=30}히히~{/cps}"
    # 노조미가 밝게 웃음
    # 노을이 지는 관광지
    "{cps=21}주황빛으로 물든 하늘 아래, 노조미는 여전히 밝게 웃고 있었다.{/cps}"
    "{cps=21}어릴 적부터 수없이 보아왔던 미소.{/cps}"
    "{cps=21}그런데 오늘따라 그 미소에서 눈을 떼기가 어려웠다.{/cps}"
    M "{cps=27.5}노조미.{/cps}"
    show nozomi autumn surprised at nozomi_center
    B "{cps=30}응?{/cps}"
    M "{cps=27.5}앞으로도 같이 많이 놀러 다니자.{/cps}"
    show nozomi autumn flustered at nozomi_center
    B "{cps=30}...!{/cps}"
    show nozomi autumn smile at nozomi_center
    B "{cps=30}뭐야~ 당연한 소리를 하고 그래!{/cps}"
    show nozomi autumn confident at nozomi_center
    B "{cps=30}내가 너 귀찮게 할 때까지 놀러 다닐 거거든?!{/cps}"
    M "{cps=27.5}이미 충분히 귀찮은데...{/cps}"
    show nozomi autumn annoyed at nozomi_center
    B "{cps=40}야아아아!!{/cps}"
    M "{cps=27.5}푸하하하하!!{/cps}"
    # 두 사람의 웃음소리
    # 노을 풍경
    # 천천히 암전
    "{cps=21}그렇게 수학여행의 첫날이 저물어갔다.{/cps}"
    call v2_trip_b_night
    $ story_clear_fx()
    return

label v2_trip_a_night:
    $ story_bgm("warm")
    # 숙소 공용 휴게실, 카드놀이, 일상 BGM
    # 배경 전환: lodging_night
    $ story_clear_fx()
    scene bg lodging_night
    with dissolve
    "{cps=21}저녁 식사와 인원 확인을 마치고 숙소에 도착했다.{/cps}"
    # 배경 전환: lodging_lounge
    $ story_clear_fx()
    scene bg lodging_lounge
    with dissolve
    "{cps=21}선생님이 허락한 자유시간. 친구들과 공용 휴게실에서 카드놀이를 하고 있었다.{/cps}"
    hide A_smiling
    hide v2_a
    show kokone summer normal at kokone_left
    A "{cps=24}[player_given_name!q] 씨~ 저도 같이 해도 될까요?{/cps}"
    M "{cps=27.5}당연하지! 여기 앉아.{/cps}"
    show kokone summer happy at kokone_left
    A "{cps=24}후훗~ 저 이런 게임은 자신 있거든요.{/cps}"
    "{cps=21}그렇게 시작한 도둑잡기. 코코네는 카드를 뽑을 때마다 표정이 달라졌다.{/cps}"
    M "{cps=27.5}코코네. 그 카드 조커지?{/cps}"
    show kokone summer happy at kokone_left
    A "{cps=24}...아닌데요?{/cps}"
    M "{cps=27.5}왜 눈을 피하는데ㅋㅋㅋ{/cps}"
    show kokone summer happy at kokone_left
    A "{cps=24}으으... [player_given_name!q] 씨 너무해요!{/cps}"
    "{cps=21}결국 코코네가 마지막까지 조커를 들고 있었다.{/cps}"
    show kokone summer happy at kokone_left
    A "{cps=24}한 판만 더요! 이번엔 진짜 이길 수 있어요!{/cps}"
    M "{cps=27.5}오오~ 승부욕 장난 아닌데?{/cps}"
    "{cps=21}친구들과 몇 판을 더 놀고 나니 자유시간이 끝나갈 무렵이었다.{/cps}"
    show kokone summer happy at kokone_left
    A "{cps=24}오늘은 정말 많이 웃었네요.{/cps}"
    M "{cps=27.5}학교에서도 이렇게 놀면 좋잖아.{/cps}"
    show kokone summer happy at kokone_left
    A "{cps=24}그러게요. 괜히 잘해야 한다는 생각부터 들 때가 많아서요.{/cps}"
    M "{cps=27.5}카드 한 판 지는다고 누가 뭐라 하겠어? 그냥 재밌으면 됐지.{/cps}"
    show kokone summer happy at kokone_left
    A "{cps=24}...후훗. 그러네요.{/cps}"
    show kokone summer happy at kokone_left
    A "{cps=24}[player_given_name!q] 씨. 내일도 잘 부탁드려요.{/cps}"
    M "{cps=27.5}응! 잘 자.{/cps}"
    "{cps=21}각자 방으로 돌아왔다. 오늘 본 코코네의 웃음은 평소보다 훨씬 편안해 보였다.{/cps}"
    # 배경 전환: lodging_room
    $ story_clear_fx()
    scene bg lodging_room
    with dissolve
    $ story_clear_fx()
    return

label v2_trip_b_night:
    $ story_bgm("night")
    # 숙소 다다미방, 문자 알림, 밤 복도
    # 배경 전환: lodging_room
    $ story_clear_fx()
    scene bg lodging_room
    with dissolve
    "{cps=21}저녁 식사와 인원 확인을 마친 뒤 숙소 방에서 친구들과 이야기를 나누고 있었다.{/cps}"
    "{cps=21}소등 시간이 가까워질 무렵 휴대전화가 울렸다.{/cps}"
    $ story_fx("message")
    B "{cps=30}[player_given_name!q]... 아직 안 자지?{/cps}"
    M "{cps=27.5}응. 왜?{/cps}"
    B "{cps=30}나 화장실 가야 되는데 복도가 너무 어두워... 입구 근처까지만 같이 가주면 안 돼?{/cps}"
    M "{cps=27.5}그래. 복도에서 만나자.{/cps}"
    # 숙소 야간 복도: lodging_night2.webp
    # 배경 전환: lodging_night2
    $ story_bgm("horror")
    $ story_clear_fx()
    scene bg lodging_night2
    with dissolve
    "{cps=21}선생님께 말씀드리고 방 밖으로 나왔다. 복도 끝에서 노조미가 손을 흔들었다.{/cps}"
    show nozomi autumn worried at nozomi_center
    B "{cps=30}야아... 여기 진짜 무섭지 않아?{/cps}"
    M "{cps=27.5}낮에 그렇게 씩씩하던 애가 어디 갔냐?{/cps}"
    show nozomi autumn shy at nozomi_center
    B "{cps=30}아 몰라! 빨리 같이 가!{/cps}"
    "{cps=21}복도를 따라 공동 화장실 입구까지 걸었다.{/cps}"
    M "{cps=27.5}여기서 기다릴게.{/cps}"
    show nozomi autumn question at nozomi_center
    B "{cps=30}응... 아! 잠깐!{/cps}"
    M "{cps=27.5}왜?{/cps}"
    show nozomi autumn flustered at nozomi_center
    B "{cps=30}저쪽에서 기다려! 소리 같은 거 듣지 말고!!{/cps}"
    M "{cps=27.5}아니 누가 듣는다고 그래?!{/cps}"
    show nozomi autumn annoyed at nozomi_center
    B "{cps=30}아 몰라! 저쪽에 있어!!{/cps}"
    "{cps=21}나는 복도 반대편 공용 휴게 공간으로 물러났다.{/cps}"
    # 배경 전환: lodging_lounge
    $ story_clear_fx()
    scene bg lodging_lounge
    with dissolve
    # 화장실 내부는 인물 없이 장소 확인용으로만 사용 가능: lodging_night1.webp
    # 암전 또는 복도 유지. 화장실 관련 효과음 없음.
    # 배경 전환: lodging_night2
    $ story_clear_fx()
    scene bg lodging_night2
    with dissolve
    $ story_bgm("warm")
    "{cps=21}잠시 후 노조미가 복도 쪽으로 돌아왔다.{/cps}"
    show nozomi autumn happy at nozomi_center
    B "{cps=30}[player_given_name!q]~!{/cps}"
    M "{cps=27.5}다 왔어?{/cps}"
    show nozomi autumn smile at nozomi_center
    B "{cps=30}응! 고마워...{/cps}"
    M "{cps=27.5}뭐 이런 걸로. 다음엔 친구랑 같이 가면 되잖아.{/cps}"
    show nozomi autumn shy at nozomi_center
    B "{cps=30}그러게... 그냥 네가 생각났어.{/cps}"
    M "{cps=27.5}...응?{/cps}"
    show nozomi autumn flustered at nozomi_center
    B "{cps=30}아 아무것도 아니야! 내일 봐!!{/cps}"
    "{cps=21}노조미는 제 방으로 돌아갔다. 나도 방으로 돌아와 이불을 덮었다.{/cps}"
    # 배경 전환: lodging_room
    $ story_clear_fx()
    scene bg lodging_room
    with dissolve
    "{cps=21}낯선 곳에서 가장 먼저 나를 떠올렸다는 말이 이상하게 오래 남았다.{/cps}"
    $ story_clear_fx()
    return
