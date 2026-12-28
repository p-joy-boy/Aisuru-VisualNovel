label v2_park:
    # C30의 마지막 선택을 이어받는다.
    $ booth_override = v2_short and aisuru_score() >= 47 and not v2_delegate
    if aisuru_score() >= 47:
        $ v2_result = "dependency"
        $ v2_delegate = True
    else:
        $ v2_result = v2_outcome()
    call v2_ch7_morning
    if v2_final == "A":
        call v2_park_a
    elif v2_final == "B":
        call v2_park_b
    elif v2_final == "both":
        call v2_park_both
    else:
        call v2_park_none
    call v2_ending
    $ story_clear_fx()
    return

label v2_park_a:
    $ story_bgm("date")
    # 코코네 | 정문 → 롤러코스터 → 범퍼카 → 관람차
    $ story_clear_fx()
    scene bg amm_park
    with dissolve
    # 효과음 | 인파, 멀리서 들리는 비명
    "{cps=21}꺄아아아아악!!{/cps}"
    M "{cps=27.5}...아침부터 참 힘도 좋구만.{/cps}"
    "{cps=21}크리스마스 당일. 약속 시간까지 앞으로 32분.{/cps}"
    "{cps=21}일찍 와서 다행이다. 오늘만큼은 코코네를 기다리게 할 순 없지!{/cps}"
    hide A_smiling
    hide v2_a
    show kokone winter normal at kokone_left
    A "{cps=24}그러게요. 저분들 아까부터 벌써 세 번째 타시네요~{/cps}"
    M "{cps=27.5}그러게 말이...{w=0.4} 으아악!!{/cps}"
    # 코코네 겨울 사복 | 뒤에서 빼꼼, 웃음
    show kokone winter happy at kokone_left
    A "{cps=24}아하하핫! 그렇게나 놀라셨어요?{/cps}"
    M "{cps=27.5}ㅋ.. 코코네? 언제부터 와 있었어??{/cps}"
    show kokone winter happy at kokone_left
    A "{cps=24}음~ 저분들이 처음 타실 때부터요?{/cps}"
    "{cps=21}...졌다.{/cps}"
    M "{cps=27.5}추운데 안에 들어가 있지 그랬어.{/cps}"
    show kokone winter happy at kokone_left
    A "{cps=24}그럼 제가 먼저 발견 못 하잖아요.{/cps}"
    M "{cps=27.5}뭘?{/cps}"
    show kokone winter happy at kokone_left
    A "{cps=24}저기서부터 혼자 입을 뻐끔뻐끔하시면서 걸어오시던데요?{/cps}"
    M "{cps=27.5}...어디서부터 봤다고?{/cps}"
    show kokone winter happy at kokone_left
    A "{cps=24}저~기 횡단보도 건너편이요.{/cps}"
    "{cps=21}으아아... 하필 그걸 봤냐고!! 얼굴이 뜨겁다.{/cps}"
    show kokone winter happy at kokone_left
    A "{cps=24}저기.. 무슨 말 하려고 했어요?{/cps}"
    M "{cps=27.5}그... 오늘 옷 되게 예쁘다고.{/cps}"
    show kokone winter happy at kokone_left
    A "{cps=24}...!{/cps}"
    M "{cps=27.5}만나면 바로 얘기해 주려고 했는데... 아씨 이게 뭐야..{/cps}"
    # 코코네 | 목도리에 얼굴을 묻는다
    show kokone winter happy at kokone_left
    A "{cps=24}...조금만 기다려 보세요.{/cps}"
    "{cps=21}웬일인지 코코네가 종종걸음으로 내 곁을 지나쳐 간다.{/cps}"
    "{cps=21}열 걸음쯤 갔을까. 고개를 돌리곤 다시 내 쪽을 향해 손을 흔든다.{/cps}"
    show kokone winter happy at kokone_left
    A "{cps=24}[player_given_name!q] 씨~!{w=0.3} 오래 기다리셨나요?{/cps}"
    M "{cps=27.5}...풉. 아니. 나도 방금 왔어.{/cps}"
    M "{cps=27.5}코코네. 오늘 옷 되게 예쁘네.{/cps}"
    show kokone winter happy at kokone_left
    A "{cps=24}후훗~ 고마워요. [player_given_name!q] 씨한테 잘 보이려고 입고 왔거든요.{/cps}"
    M "{cps=27.5}...에?{/cps}"
    show kokone winter happy at kokone_left
    A "{cps=24}자! 가요 가요~!{/cps}"
    $ story_clear_fx()
    scene bg roller_coaster
    with dissolve
    hide A_smiling
    hide v2_a
    show kokone winter normal at kokone_left
    A "{cps=24}저기... 저거 아까 분명히 저렇게까지 높진 않았거든요..?{/cps}"
    M "{cps=27.5}걱정 마. 출발 전까지 옆에 있을게.{/cps}"
    show kokone winter normal at kokone_left
    A "{cps=24}...출발하기 전까지만 손 잡아주실래요?{/cps}"
    "{cps=21}출발 안내가 나오자 손을 놓고 각자 안전 손잡이를 잡았다.{/cps}"
    # 효과음 | 체인이 감기다 뚝 멎는다
    "{cps=21}철컥. 철컥. 철컥.{w=0.5} ...{/cps}"
    M "{cps=27.5}...어라?{/cps}"
    with hpunch
    M "{cps=27.5}으아아아아아악!!!!{/cps}"
    $ story_clear_fx()
    scene bg bumpercar
    with dissolve
    hide A_smiling
    hide v2_a
    show kokone winter normal at kokone_left
    A "{cps=24}[player_given_name!q] 씨... 아직도 다리가 떨리네요.{/cps}"
    M "{cps=27.5}괜찮아. 난 내가 지른 비명 때문에 귀 안 들릴까 봐 걱정인데.{/cps}"
    show kokone winter normal at kokone_left
    A "{cps=24}네에~? 뭐라구요~?{/cps}"
    M "{cps=27.5}...야.{/cps}"
    show kokone winter normal at kokone_left
    A "{cps=24}이히히ㅎㅎ{/cps}"
    "{cps=21}그나저나 우리 학교 가희께선 범퍼카도 상당히 잘 모신다.{/cps}"
    "{cps=21}코너에 몰린 날 빼내 주시기까지 하고...{/cps}"
    show kokone winter normal at kokone_left
    A "{cps=24}거기 계시면 안 돼요~ 다쳐요~{/cps}"
    M "{cps=27.5}아 고마...{w=0.2} 야 잠깐만 방향이 이쪽인ㄷ{/cps}"
    $ story_fx("bumpercar")
    with hpunch
    "{cps=21}쾅!!{/cps}"
    show kokone winter normal at kokone_left
    A "{cps=24}한 번 더요~!{/cps}"
    $ story_fx("bumpercar")
    with hpunch
    M "{cps=27.5}살려주세요!!!{/cps}"
    # 점심 식사 및 오후 산책
    "{cps=21}범퍼카에서 내리자 배가 고파졌다. 따뜻한 음식을 사서 벤치에 앉았다.{/cps}"
    show kokone winter normal at kokone_left
    A "{cps=24}[player_given_name!q] 씨. 오늘은 제가 자꾸 웃게 되네요.{/cps}"
    M "{cps=27.5}나 놀리는 게 그렇게 재밌어?{/cps}"
    show kokone winter happy at kokone_left
    A "{cps=24}후훗~ 그것도 조금은요. 그런데 그냥 같이 있는 게 즐거워요.{/cps}"
    "{cps=21}코코네가 종이컵을 내려놓으며 웃었다. 나는 잠시 그 얼굴을 바라봤다.{/cps}"
    if v2_result == "wrong":
        # 노조미를 떠올리는 센토. 실제 공통 추억만 언급.
        M "{cps=27.5}노조미는 오늘 뭐 하고 있으려나...{/cps}"
        show kokone winter happy at kokone_left
        A "{cps=24}츠키시로 상이요?{/cps}"
        M "{cps=27.5}아... 그냥. 미안, 갑자기 생각나서.{/cps}"
        "{cps=21}휴대폰을 열었다가 다시 닫았다. 오늘은 코코네와 약속한 날이다. 그런데 왜 자꾸 다른 사람의 소식이 궁금한 걸까.{/cps}"
        show kokone winter happy at kokone_left
        A "{cps=24}...그렇군요.{/cps}"
    elif v2_delegate:
        "{cps=21}코코네가 음식을 고르는 동안에도 나는 아이가 준비해 준 대화 목록을 확인했다.{/cps}"
        show kokone winter happy at kokone_left
        A "{cps=24}[player_given_name!q] 씨? 음식 식겠어요.{/cps}"
        M "{cps=27.5}아! 미안. 이제 먹을게.{/cps}"
    # 오후에서 석양으로 시간 경과
    "{cps=21}식사를 마치고 기념품 가게와 크리스마스 장식을 구경했다. 어느새 햇빛이 낮아지고 있었다.{/cps}"
    $ story_clear_fx()
    scene bg big_wheel_out
    with dissolve
    "{cps=21}몇 번을 더 얻어맞고 나오니 가로수에 매달린 작은 전구들이 하나둘 눈을 뜨기 시작했다.{/cps}"
    hide A_smiling
    hide v2_a
    show kokone winter normal at kokone_left
    A "{cps=24}아! 관람차다!!{/cps}"
    show kokone winter normal at kokone_left
    A "{cps=24}[player_given_name!q] 씨. 우리 저거 타러 갈래요..?{/cps}"
    if v2_delegate:
        M "{cps=27.5}좋은 선택이야. 관람차는 연인 만족도가 가장 높은 놀이기...{/cps}"
        show kokone winter normal at kokone_left
        A "{cps=24}...[player_given_name!q] 씨?{/cps}"
        M "{cps=27.5}으응?{/cps}"
        show kokone winter normal at kokone_left
        A "{cps=24}아까 횡단보도에서요. 그 말도 연습하셨어요?{/cps}"
        M "{cps=27.5}...아니 그게..{/cps}"
        show kokone winter normal at kokone_left
        A "{cps=24}...일단 타요. 뒤에 사람들 기다리시네요.{/cps}"
    else:
        M "{cps=27.5}무섭지 않겠어?{/cps}"
        show kokone winter normal at kokone_left
        A "{cps=24}글쎄요~ 오늘은 제가 잡아드려야 될 것 같기도 하고..{/cps}"
        "{cps=21}대답할 틈도 없이 내 손바닥에 찍힌 네 개의 자국 위로 손가락이 하나씩 포개졌다.{/cps}"
    # 관람차 탑승. 직원의 안내에 따라 자리에 앉는다.
    "직원" "{cps=25}두 분이시죠? 이쪽으로 타세요~{/cps}"
    "{cps=21}문이 열리고 우리는 마주 보고 앉았다. 문이 닫히자 관람차가 천천히 움직이기 시작했다.{/cps}"
    $ story_clear_fx()
    return

label v2_park_b:
    $ story_bgm("date")
    # 노조미 | 정문 → 회전목마 → 롤러코스터 → 범퍼카 → 관람차
    $ story_clear_fx()
    scene bg amm_park
    with dissolve
    show nozomi winter happy at nozomi_center
    B "{cps=30}여기야 여기~!{w=0.3} 빨리빨리 와~!{/cps}"
    M "{cps=27.5}빨리 갈게 지금 ㅂ..{/cps}"
    "{cps=21}...응?{/cps}"
    "{cps=21}어디서 많이 들어본 것 같은데...{/cps}"
    show nozomi winter annoyed at nozomi_center
    B "{cps=30}야!! 거기서 뭐해! 빨리 와아아!!{/cps}"
    M "{cps=27.5}아니 니가 오면 되잖아!!{/cps}"
    show nozomi winter angry at nozomi_center
    B "{cps=30}나 지금 못 가거든?!{/cps}"
    # 노조미 겨울 사복 | 양손 가득 붕어빵과 음료
    "{cps=21}양손에 종이컵 하나씩. 팔 사이에 위태롭게 끼워져 있는 종이봉투 하나.{/cps}"
    "{cps=21}그리고 입에 물려있는...{w=0.3} 붕어 대가리.{/cps}"
    M "{cps=27.5}대체 얼마나 배가 고팠던 거냐.{/cps}"
    show nozomi winter annoyed at nozomi_center
    B "{cps=30}으으으음!!{/cps}"
    M "{cps=27.5}뭔 소리야.{/cps}"
    show nozomi winter angry at nozomi_center
    B "{cps=30}받으라고 쫌!!!{/cps}"
    "{cps=21}녀석이 내 손에 쥐여준 코코아는 아직도 뜨거웠다.{/cps}"
    M "{cps=27.5}고마워. 손이 꽁꽁 얼었는데 마침 잘됐다.{/cps}"
    show nozomi winter happy at nozomi_center
    B "{cps=30}그치? 내가 센스가 좀 있지~!{/cps}"
    "{cps=21}컵을 두 손으로 감싸니 손끝에 조금씩 온기가 돌아왔다.{/cps}"
    "{cps=21}그제야 노조미의 얼굴을 제대로 바라볼 여유가 생겼다.{/cps}"
    "{cps=21}귀밑에서 조그만 눈송이 하나가 반짝거렸다.{/cps}"
    M "{cps=27.5}...너 귀걸이도 하네?{/cps}"
    show nozomi winter happy at nozomi_center
    B "{cps=30}어..?{w=0.3} 어!! 보였어??{/cps}"
    show nozomi winter happy at nozomi_center
    B "{cps=30}아까부터 이쪽으로만 고개 돌리고 있었는데! 히힛{/cps}"
    M "{cps=27.5}그래서 빵을 옆으로 먹은 거야?{/cps}"
    show nozomi winter angry at nozomi_center
    B "{cps=30}...진짜 한 대만 때리면 안 돼?{/cps}"
    M "{cps=27.5}예쁘다고. 잘 어울려.{/cps}"
    show nozomi winter annoyed at nozomi_center
    B "{cps=30}...{/cps}"
    show nozomi winter annoyed at nozomi_center
    B "{cps=30}...그거 빵 두 개 다 너 먹어라.{/cps}"
    $ story_clear_fx()
    scene bg roundabout
    with dissolve
    M "{cps=27.5}크리스마스에. 이 많은 인파를 뚫고. 무려 40분을 기다려서 탄다는 게...{/cps}"
    M "{cps=27.5}회전목마?!?!{/cps}"
    show nozomi winter smile at nozomi_center
    B "{cps=30}뭐 어때! 나 이거 타고 싶다고~!{/cps}"
    M "{cps=27.5}하하. 알았어. 너 먼저 골라.{/cps}"
    "{cps=21}노조미는 백마를 골랐고 나는 그 옆에 앉았다. 음악이 시작되자 천천히 풍경이 움직인다.{/cps}"
    show nozomi winter happy at nozomi_center
    B "{cps=30}[player_given_name!q]! 저기 거울 봐봐! 우리 둘 다 나온다!{/cps}"
    M "{cps=27.5}뭐야. 너 표정 왜 그래ㅋㅋㅋ{/cps}"
    show nozomi winter angry at nozomi_center
    B "{cps=30}네 얼굴부터 봐라!!{/cps}"
    "{cps=21}작은 거울 속에서 눈이 마주칠 때마다 웃음이 터졌다. 음악이 멈추고 직원이 내리라고 할 때까지 그랬다.{/cps}"
    $ story_clear_fx()
    scene bg roller_coaster
    with dissolve
    M "{cps=27.5}자! 그럼 이번엔 내가 타고 싶은 거!{/cps}"
    show nozomi winter worried at nozomi_center
    B "{cps=30}...나 말 한 번만 더 타면 안 될까?{/cps}"
    M "{cps=27.5}안 돼.{/cps}"
    show nozomi winter shy at nozomi_center
    B "{cps=30}그럼 손...{/cps}"
    M "{cps=27.5}응?{/cps}"
    show nozomi winter shy at nozomi_center
    B "{cps=30}아 손 좀 달라고오!! 쪽팔리게 진짜..{/cps}"
    "{cps=21}출발 전 잠깐 손을 잡아주었다. 안내에 따라 손을 놓고 각자 손잡이를 잡자 열차가 천천히 올라갔다.{/cps}"
    show nozomi winter worried at nozomi_center
    B "{cps=30}야... 이거 생각보다 높잖아!!{/cps}"
    M "{cps=27.5}괜찮아! 금방 끝나!{/cps}"
    with hpunch
    show nozomi winter worried at nozomi_center
    B "{cps=30}으아아아아악!!{/cps}"
    M "{cps=27.5}으아아아악!!!{/cps}"
    show nozomi winter happy at nozomi_center
    "{cps=21}내리고 나서 한동안 둘 다 말이 없었다. 그러다 서로의 얼굴을 보고 동시에 웃었다.{/cps}"
    $ story_clear_fx()
    scene bg bumpercar
    with dissolve
    $ story_fx("bumpercar")
    # 효과음 | 범퍼카 충돌
    with hpunch
    show nozomi winter surprised at nozomi_center
    B "{cps=30}으악!! 야! 방금은 좀 셌거든?!{/cps}"
    M "{cps=27.5}아까 롤러코스터에서 내 귀에다 소리 지른 값이다!{/cps}"
    show nozomi winter annoyed at nozomi_center
    B "{cps=30}허... 그렇게 나오시겠다 이거지?{/cps}"
    "{cps=21}저 멀리까지 후진한 노조미가 야무지게 고개를 끄덕인다.{/cps}"
    M "{cps=27.5}...잠깐. 잠깐만 노조미. 우리 대화로 풀ㅈ..{/cps}"
    $ story_fx("bumpercar")
    with hpunch
    "{cps=21}쾅!!!{/cps}"
    show nozomi winter happy at nozomi_center
    B "{cps=30}아하하하하핫!! 얼굴 봐ㅋㅋㅋㅋ{/cps}"
    "{cps=21}웃느라 핸들을 놓쳐버린 녀석과 나란히 벽에 처박혔다.{/cps}"
    "{cps=21}...아 배 아파. 이 녀석이랑 있으면 가끔씩 숨 쉬는 법을 까먹는다니깐.{/cps}"
    # 점심 식사 및 오후 산책
    "{cps=21}실컷 웃고 나니 목이 말랐다. 노조미와 따뜻한 음료를 사서 잠시 쉬었다.{/cps}"
    show nozomi winter smile at nozomi_center
    B "{cps=30}야. 오늘 진짜 재밌다. 그치?{/cps}"
    M "{cps=27.5}응. 너랑 놀면 시간이 빨리 가는 것 같아.{/cps}"
    show nozomi winter happy at nozomi_center
    B "{cps=30}히히~ 그럼 다음엔 더 일찍 오자!{/cps}"
    if v2_result == "wrong":
        "{cps=21}다음이라는 말에 문득 코코네의 얼굴이 떠올랐다. 처음 등교하던 날의 인사. 그리고 크리스마스에 마음을 전하겠다는 내 다짐.{/cps}"
        M "{cps=27.5}코코네도 이런 곳 좋아하려나...{/cps}"
        show nozomi winter annoyed at nozomi_center
        B "{cps=30}...갑자기 코코네 얘기는 왜 해?{/cps}"
        M "{cps=27.5}아니. 그냥 생각났어. 미안.{/cps}"
        show nozomi winter sad at nozomi_center
        B "{cps=30}...그래.{/cps}"
    elif v2_delegate:
        "{cps=21}노조미가 웃는 사이 휴대폰에서 다음 대화 주제를 확인했다.{/cps}"
        show nozomi winter annoyed at nozomi_center
        B "{cps=30}야. 나 여기 있거든?{/cps}"
        M "{cps=27.5}아, 미안!{/cps}"
    "{cps=21}그 뒤로 상점들을 구경하고 산책했다. 해가 기울자 전구들이 하나둘 켜졌다.{/cps}"
    $ story_clear_fx()
    scene bg big_wheel_out
    with dissolve
    show nozomi winter happy at nozomi_center
    B "{cps=30}어! 관람차야!!{/cps}"
    show nozomi winter shy at nozomi_center
    B "{cps=30}...우리 저거 탈래?{/cps}"
    if v2_delegate:
        M "{cps=27.5}좋은 선택이야. 관람차는 연인 만족도가 가장 높은 놀이기구거든.{/cps}"
        show nozomi winter smile at nozomi_center
        B "{cps=30}...뭐야 그게ㅋㅋ 너 어디서 그런 것도 배워왔냐?{/cps}"
        M "{cps=27.5}그야 모든 상황에 대처하려면...{/cps}"
        show nozomi winter annoyed at nozomi_center
        B "{cps=30}...또 걔야?{/cps}"
        M "{cps=27.5}ㅇ.. 어?{/cps}"
        show nozomi winter sad at nozomi_center
        B "{cps=30}...줄이나 서자. 춥다.{/cps}"
    else:
        M "{cps=27.5}이번에도 내가 손 잡아줘야 돼?{/cps}"
        show nozomi winter smile at nozomi_center
        B "{cps=30}뭔 소리야. 아까 롤러코스터에서 더 크게 소리 지른 건 넌데?{/cps}"
        M "{cps=27.5}...기억력 한번 더럽게 좋네.{/cps}"
        show nozomi winter shy at nozomi_center
        B "{cps=30}그치?{w=0.4} ...오늘은 안 잊어버렸으면 좋겠다.{/cps}"
    # 관람차 탑승. 직원의 안내에 따라 자리에 앉는다.
    "직원" "{cps=25}두 분이시죠? 이쪽으로 타세요~{/cps}"
    "{cps=21}문이 열리고 우리는 마주 보고 앉았다. 문이 닫히자 관람차가 천천히 움직이기 시작했다.{/cps}"
    $ story_clear_fx()
    return

label v2_park_both:
    $ story_bgm("date")
    # 둘 다 | 세 사람의 기념사진
    $ story_clear_fx()
    scene bg amm_park
    with dissolve
    hide A_smiling
    hide v2_a
    show kokone winter normal at kokone_left
    A "{cps=24}[player_given_name!q] 씨~! 여기예요!{/cps}"
    show nozomi winter annoyed at nozomi_right
    B "{cps=30}야!! 뛰어 뛰어!! 5초 남았어!!{/cps}"
    M "{cps=27.5}ㅁ.. 뭐가?!{/cps}"
    show nozomi winter happy at nozomi_right
    B "{cps=30}3! 2! 하나!!{/cps}"
    # 효과음 | 셔터
    $ story_fx("camera")
    "{cps=21}찰칵!{/cps}"
    show kokone winter normal at kokone_left
    A "{cps=24}아...{/cps}"
    show nozomi winter sad at nozomi_right
    B "{cps=30}아...{/cps}"
    M "{cps=27.5}...뭐야. 왜 그래?{/cps}"
    show nozomi winter normal at nozomi_right
    B "{cps=30}코코네짱. 이거 봐봐.{/cps}"
    show kokone winter happy at kokone_left
    A "{cps=24}아하하하핫!! 아 죄송해요..! 죄송한데 이게...ㅎㅎㅎ{/cps}"
    "{cps=21}트리 앞에서 나란히 브이를 하고 있는 두 여자아이.{/cps}"
    "{cps=21}그리고 그 사이로 힘차게 뛰어들고 있는...{/cps}"
    M "{cps=27.5}야 내 얼굴은 어디 가고 목도리만 있냐?{/cps}"
    show nozomi winter happy at nozomi_right
    B "{cps=30}빨간 게 딱 리본 같고 좋네 뭐~!{/cps}"
    M "{cps=27.5}지워.{/cps}"
    show kokone winter happy at kokone_left
    A "{cps=24}싫어요.{/cps}"
    M "{cps=27.5}...코코네??{/cps}"
    show kokone winter happy at kokone_left
    A "{cps=24}저희 셋이서 찍은 첫 사진이잖아요.{/cps}"
    $ story_clear_fx()
    scene bg roundabout
    with dissolve
    "{cps=21}그리하여 두 번째 사진은 회전목마에 타서 찍기로 했다.{/cps}"
    show nozomi winter happy at nozomi_right
    B "{cps=30}코코네짱! 지금이야!{/cps}"
    hide A_smiling
    hide v2_a
    show kokone winter normal at kokone_left
    A "{cps=24}네! 하나 둘~!{/cps}"
    $ story_fx("camera")
    "{cps=21}찰칵!{/cps}"
    M "{cps=27.5}...이거 누구야?{/cps}"
    show nozomi winter normal at nozomi_right
    B "{cps=30}...앞에 말 타신 아저씨.{/cps}"
    $ story_clear_fx()
    scene bg bumpercar
    with dissolve
    hide A_smiling
    hide v2_a
    show kokone winter normal at kokone_left
    A "{cps=24}그럼 이번엔 제가 저쪽으로 몰 테니깐요!{/cps}"
    show nozomi winter happy at nozomi_right
    B "{cps=30}오케이! 나한테 맡겨!{/cps}"
    M "{cps=27.5}저기요? 사진 찍는 거 아니었나요??{/cps}"
    $ story_fx("bumpercar")
    with hpunch
    "{cps=21}쾅!!{/cps}"
    $ story_fx("bumpercar")
    with hpunch
    "{cps=21}콰앙!!{/cps}"
    M "{cps=27.5}으어억...!{/cps}"
    show nozomi winter happy at nozomi_right
    B "{cps=30}작전 성공~!!{/cps}"
    show kokone winter normal at kokone_left
    A "{cps=24}꺄아~! 해냈어요!!{/cps}"
    "{cps=21}머리 위에서 짝! 하는 경쾌한 소리가 들렸다.{/cps}"
    "{cps=21}...언제부터 둘이 저렇게 죽이 잘 맞았대?{/cps}"
    show nozomi winter surprised at nozomi_right
    B "{cps=30}야. 왜 그렇게 웃고 있어?{/cps}"
    M "{cps=27.5}응? 내가?{/cps}"
    "{cps=21}그러게. 얻어맞은 건 난데.{/cps}"
    "{cps=21}저 둘이 마주 보고 웃는 게 뭐가 그렇게 좋았을까.{/cps}"
    # 세 사람이 실제로 서로를 배려하는 장면
    "{cps=21}놀이기구에서 내린 우리는 따뜻한 음료를 사서 벤치에 앉았다.{/cps}"
    show nozomi winter worried at nozomi_right
    B "{cps=30}코코네짱! 손 엄청 차갑다! 장갑 안 가져왔어?{/cps}"
    show kokone winter normal at kokone_left
    A "{cps=24}네... 깜빡했지 뭐예요.{/cps}"
    show nozomi winter smile at nozomi_right
    B "{cps=30}그럼 이거 하나 써. 난 컵 들고 있으면 되니까!{/cps}"
    show kokone winter normal at kokone_left
    A "{cps=24}정말요? 고마워요, 노조미 씨.{/cps}"
    "{cps=21}노조미가 장갑 한 짝을 건넸다. 코코네는 장갑을 끼고 웃으며 컵을 두 사람 사이에 놓았다.{/cps}"
    show kokone winter normal at kokone_left
    A "{cps=24}그럼 이쪽 손은 같이 따뜻하게 해요~{/cps}"
    show nozomi winter happy at nozomi_right
    B "{cps=30}오오! 좋다!{/cps}"
    M "{cps=27.5}하하. 둘이 잘 맞네.{/cps}"
    if v2_delegate:
        "{cps=21}두 사람이 웃는 동안 나는 아이가 준비한 대화 내용을 확인했다. 저녁에 할 말을 잊으면 안 되니까.{/cps}"
        show kokone winter normal at kokone_left
        A "{cps=24}[player_given_name!q] 씨도 이쪽으로 오세요~{/cps}"
        M "{cps=27.5}응! 잠깐만.{/cps}"
    "{cps=21}세 사람의 이야기는 음료가 식을 때까지 이어졌다. 잠시 후, 우리는 관람차 쪽으로 걸어갔다.{/cps}"
    $ story_clear_fx()
    scene bg two_sky
    with dissolve
    "{cps=21}한쪽 하늘엔 아직 채 저물지 못한 저녁놀이, 반대편엔 벌써 달이 걸려 있었다.{/cps}"
    hide A_smiling
    hide v2_a
    show kokone winter normal at kokone_left
    A "{cps=24}아... 어떡하죠? 이쪽으로 찍으면 달이 안 나와요.{/cps}"
    show nozomi winter happy at nozomi_right
    B "{cps=30}그럼 저기서 찍으면 되잖아!{/cps}"
    $ story_clear_fx()
    scene bg big_wheel_out
    with dissolve
    M "{cps=27.5}...관람차?{/cps}"
    show nozomi winter happy at nozomi_right
    B "{cps=30}저 위에선 둘 다 보일 거 아냐. 가자!{/cps}"
    if v2_delegate:
        M "{cps=27.5}좋은 선택이야. 관람차는 연인 만족도가 가장 높은...{/cps}"
        hide A_smiling
        hide v2_a
        show kokone winter normal at kokone_left
        A "{cps=24}...연인이요?{/cps}"
        show nozomi winter normal at nozomi_right
        B "{cps=30}누구랑 누가?{/cps}"
        M "{cps=27.5}...어?{/cps}"
        "{cps=21}...잠깐. 분명 여기서 질문을 하는 건 내 쪽이었는데..?{/cps}"
    else:
        show kokone winter normal at kokone_left
        A "{cps=24}근데 또 한 명이 사진 찍어주면 두 명밖에 안 나오잖아요.{/cps}"
        M "{cps=27.5}이번엔 내가 찍을게. 팔 길잖아.{/cps}"
        show nozomi winter normal at nozomi_right
        B "{cps=30}아까 보니깐 목도리가 더 길던데?{/cps}"
        M "{cps=27.5}너 진짜 그거 지워라.{/cps}"
    "직원" "{cps=25}세 분이시죠? 이쪽으로 타세요~{/cps}"
    $ story_clear_fx()
    return

label v2_park_none:
    $ story_bgm("reflection")
    $ story_clear_fx()
    scene bg M_house_room
    with dissolve
    "{cps=21}약속을 잡지 않은 크리스마스. 창밖으로 사람들이 오가는 소리가 들렸다.{/cps}"
    M "{cps=27.5}...오늘은 어떻게 보내지.{/cps}"
    "{cps=21}두 사람의 대화창을 열었다. 무슨 말을 보내야 할지 고민하다가 화면을 닫았다.{/cps}"
    "{cps=21}아직 내 마음을 모르겠다고 했던 어젯밤의 결정은 틀린 것이 아니었다. 하지만 그 결정이 아무것도 하지 않아도 된다는 뜻은 아니었을 것이다.{/cps}"
    "{cps=21}잠시 밖을 걸어보고 집으로 돌아왔다. 해가 저물고 있었다.{/cps}"
    $ story_clear_fx()
    return

label v2_ch7_morning:
    $ story_bgm("night")
    $ story_clear_fx()
    scene bg M_house_room
    with dissolve
    $ story_fx("alarm")
    # 알람, 겨울 아침의 조용한 BGM
    "{cps=21}12월 25일. 크리스마스 아침이다.{/cps}"
    "{cps=21}처음 코코네에게 마음을 전하겠다고 다짐했던 날부터 참 많은 시간이 흘렀다.{/cps}"
    "{cps=21}하지만 지금 내 머릿속을 맴도는 건 놀이공원의 풍경이 아니라, 얼마 전 두 사람이 내게 했던 질문이었다.{/cps}"
    "{cps=21}내가 하는 말은 정말 내 생각일까?{/cps}"
    if v2_final == "none" or v2_final == "AI":
        "{cps=21}어젯밤 나는 아직 고백하지 않기로 했다. 오늘은 그 결정을 그대로 지키기로 했다.{/cps}"
        return
    if v2_delegate:
        if booth_override:
            M "{cps=27.5}...어제는 혼자 해 보겠다고 했는데. 아이, 역시 네가 좀 도와줘.{/cps}"
            "{cps=21}오늘만큼은 직접 말하자고 밤새 다짐했다. 그런데 눈을 뜨자마자 또 아이를 찾았다.{/cps}"
            AI "{cps=33.5}기존 상담 기록을 바탕으로 대화와 행동 지침을 준비했습니다.{/cps}"
        else:
            AI "{cps=33.5}어젯밤 요청하신 대화와 행동 지침을 준비했습니다.{/cps}"
        M "{cps=27.5}고마워. 예상하지 못한 일이 생기면 어떡하지?{/cps}"
        AI "{cps=33.5}상황에 따라 추가적인 조언을 제공하겠습니다.{/cps}"
        "{cps=21}휴대폰에 저장된 내용을 한 번 더 읽었다. 실수하지 않으면 분명 잘될 거야. 그렇게 생각했다.{/cps}"
        if v2_final == "both":
            "{cps=21}아이가 작성한 문장을 두 장의 편지지에 옮겨 적고 봉투에 넣었다.{/cps}"
    else:
        AI "{cps=33.5}오늘 일정에 대한 추가적인 도움이 필요하십니까?{/cps}"
        M "{cps=27.5}아니. 어제 말했잖아. 오늘은 내가 직접 해볼게.{/cps}"
        AI "{cps=33.5}알겠습니다. 즐거운 하루 보내십시오.{/cps}"
        "{cps=21}휴대폰을 주머니에 넣었다. 잘할 자신은 없었다. 하지만 이번에는 상대의 얼굴을 보면서 이야기하고 싶었다.{/cps}"
    if v2_result == "wrong":
        if v2_final == "A":
            "{cps=21}처음 세웠던 목표는 코코네에게 고백하는 것이었다. 그 목표를 이루면 지금의 복잡한 마음도 정리될 거라고 생각했다. 그런데 왜 노조미의 얼굴이 자꾸 떠오르는 걸까.{/cps}"
        else:
            "{cps=21}노조미와 함께라면 편하게 웃을 수 있다. 그 익숙함이 사랑이라고 믿고 싶었다. 그런데 코코네에게 전하고 싶었던 말은 아직도 마음 한구석에 남아 있었다.{/cps}"
    "{cps=21}외투를 챙겨 입고 현관문을 열었다. 차가운 공기가 얼굴에 닿는다.{/cps}"
    "{cps=21}오늘 하루가 끝날 때쯤에는 내 마음을 조금 더 잘 알 수 있겠지.{/cps}"
    $ story_clear_fx()
    return
