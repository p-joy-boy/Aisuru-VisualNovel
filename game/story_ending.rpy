label v2_ending:
    # 결과는 한 번만 판정. AI 단독 엔딩은 삭제.
    # v2_park 진입 시 판정한 결과를 사용한다.
    if v2_result == "dependency" and v2_final not in ("A", "B", "both"):
        call v2_ending_dependency_none
    elif v2_final not in ("A", "B", "both"):
        call v2_ending_none
    elif v2_result == "A":
        call v2_ending_a_good
    elif v2_result == "B":
        call v2_ending_b_good
    elif v2_result == "both":
        call v2_ending_both_good
    elif v2_result == "dependency":
        if v2_final == "A":
            call v2_ending_a_bad
        elif v2_final == "B":
            call v2_ending_b_bad
        else:
            call v2_ending_both_bad
    elif v2_result == "wrong" and v2_final == "A":
        call v2_ending_a_wrong
    elif v2_result == "wrong" and v2_final == "B":
        call v2_ending_b_wrong
    else:
        call v2_ending_none
    $ story_stop(fade=3.0)
    $ story_clear_fx()
    return

label v2_ending_a_good:
    $ story_bgm("romance")
    # 해피 1 | 좋은 아침
    $ story_clear_fx()
    scene bg happy_big_wheel_in
    with dissolve
    "{cps=21}덜컹.{/cps}"
    "{cps=21}운동화 끝이 살짝 맞닿을 정도의 거리. 그게 신경 쓰여 발을 조금 뒤로 뺐다.{/cps}"
    "{cps=21}...톡.{/cps}"
    "{cps=21}코코네의 구두 끝이 다시 내 운동화에 닿았다.{/cps}"
    hide A_smiling
    hide v2_a
    show kokone winter happy at kokone_left
    A "{cps=24}...후훗.{/cps}"
    M "{cps=27.5}...일부러 그러는 거지?{/cps}"
    show kokone winter happy at kokone_left
    A "{cps=24}아뇨~ 관람차가 흔들려서 그만~{/cps}"
    "{cps=21}그 뒤로도 한참을, 우린 어린애들마냥 서로의 신발 끝을 툭툭 건드리며 놀았다.{/cps}"
    "{cps=21}창밖으론 저물어 가는 주황빛 하늘과 조금씩 번져가는 짙은 남색 하늘이 맞닿아 있었다.{/cps}"
    show kokone winter happy at kokone_left
    A "{cps=24}...아쉽다.{/cps}"
    M "{cps=27.5}응? 뭐가?{/cps}"
    show kokone winter happy at kokone_left
    A "{cps=24}저기 보이세요? 저희 아까 만났던 곳이요.{/cps}"
    show kokone winter happy at kokone_left
    A "{cps=24}아까 저기서 다시 인사할 때로 돌아갔으면 좋겠어요.{/cps}"
    M "{cps=27.5}벌써? 아직 불꽃놀이도 안 했는데?{/cps}"
    show kokone winter happy at kokone_left
    A "{cps=24}네..{w=0.4} 그럼 오늘이 하루가 더 생기잖아요.{/cps}"
    "{cps=21}아까까지만 해도 가만있질 않던 구두가 멈췄다.{/cps}"
    show kokone winter sad at kokone_left
    A "{cps=24}저 사실 아침에 좀 무서웠어요.{/cps}"
    M "{cps=27.5}...롤러코스터?{/cps}"
    show kokone winter happy at kokone_left
    A "{cps=24}아뇨. 그건 좀 많이 무서웠구요.{/cps}"
    show kokone winter shy at kokone_left
    A "{cps=24}오늘 그렇게 예쁘게 입고 나와서.. 재밌게 놀고.. 집에 딱 돌아가면요.{/cps}"
    show kokone winter shy at kokone_left
    A "{cps=24}그 다음엔 무슨 핑계로 [player_given_name!q] 씨를 만나야 되나 싶어서요..{/cps}"
    M "{cps=27.5}...핑계?{/cps}"
    show kokone winter happy at kokone_left
    A "{cps=24}처음에는 [player_given_name!q] 씨가 저한테 인사해 주시면 그냥 반가웠어요.{/cps}"
    show kokone winter happy at kokone_left
    A "{cps=24}같은 학교 친구니까요. 그때부터 좋아했던 건 아니에요.{/cps}"
    M "{cps=27.5}...응.{/cps}"
    show kokone winter happy at kokone_left
    A "{cps=24}그런데 시간이 지나면서 조금씩 달라졌어요.{/cps}"
    show kokone winter happy at kokone_left
    A "{cps=24}저를 학교의 가희나 모범생으로만 보는 게 아니라... 그냥 코코네로 대해주시는 게 좋았거든요.{/cps}"
    "{cps=21}코코네는 잠시 창밖을 바라봤다. 관람차가 높아질수록 아침에 만났던 정문이 작아졌다.{/cps}"
    show kokone winter sad at kokone_left
    A "{cps=24}그래서 요즘 [player_given_name!q] 씨가 하시는 말이 누구의 생각인지 알 수 없을 때는 정말 속상했어요.{/cps}"
    M "{cps=27.5}...미안해. 잘 보이고 싶어서 아이한테 자꾸 부탁했어.{/cps}"
    M "{cps=27.5}근데 네가 어떤 표정을 짓는지보다 내가 다음에 무슨 말을 해야 할지만 생각하게 됐더라.{/cps}"
    show kokone winter happy at kokone_left
    A "{cps=24}오늘은요?{/cps}"
    M "{cps=27.5}오늘은 내가 직접 말하고 있어. 그래서 이렇게 버벅거리잖아.{/cps}"
    show kokone winter happy at kokone_left
    A "{cps=24}후훗~ 그러네요. 아침부터 엄청 당황하셨죠.{/cps}"
    M "{cps=27.5}아 그건 네가 뒤에서 갑자기 나타나서 그렇지!!{/cps}"
    show kokone winter happy at kokone_left
    A "{cps=24}아하하핫!{/cps}"
    "{cps=21}한참을 웃었다. 눈가에 눈물이 맺힐 정도로.{/cps}"
    "{cps=21}이상하다. 난 분명 이 웃음이 그치면 고백하려고 했는데..{/cps}"
    M "{cps=27.5}나 너 좋아해.{/cps}"
    show kokone winter shy at kokone_left
    A "{cps=24}...!{/cps}"
    M "{cps=27.5}...어?{/cps}"
    show kokone winter shy at kokone_left
    A "{cps=24}...왜 놀라세요..?{/cps}"
    M "{cps=27.5}아니.. 이게 지금 나올 말이 아닌데...{/cps}"
    # 효과음 | 멀리서 첫 발이 터진다
    $ story_bgm("happy", 0.5)
    $ story_clear_fx()
    scene bg fireworks
    with dissolve
    $ story_fx("fireworks")
    "{cps=21}펑!!{/cps}"
    "{cps=21}조금 전까지 서로의 얼굴이 비치던 유리창이 온통 꽃밭이 되어버렸다.{/cps}"
    M "{cps=27.5}나 진짜 멋있게 말하려고 했거든? 저거 터질 때 맞춰서..{/cps}"
    hide A_smiling
    hide v2_a
    show kokone winter happy at kokone_left
    A "{cps=24}...그럼 다시 해봐요.{/cps}"
    "{cps=21}코코네가 손등으로 눈가를 훔치며 활짝 웃는다.{/cps}"
    show kokone winter happy at kokone_left
    A "{cps=24}저 아까도 잘했잖아요. 처음 듣는 척하는 거.{/cps}"
    M "{cps=27.5}...하하. 그래.{/cps}"
    M "{cps=27.5}코코네.{/cps}"
    show kokone winter shy at kokone_left
    A "{cps=24}네..{/cps}"
    M "{cps=27.5}앞으로는 핑계 없이 만나자.{/cps}"
    M "{cps=27.5}같이 걷고 싶으면 내가 먼저 연락할게.{/cps}"
    $ story_fx("heartbeat")
    M "{cps=27.5}나... 코코네를 정말 많이 좋아해.{w=0.5} 나랑 사귀어 줄래?{/cps}"
    show kokone winter shy at kokone_left
    A "{cps=24}...{/cps}"
    "{cps=21}고개를 끄덕인 코코네가 입술을 달싹인다.{/cps}"
    show kokone winter shy at kokone_left
    A "{cps=24}ㅈ.. 저도...{/cps}"
    show kokone winter shy at kokone_left
    A "{cps=24}...아 어떡해..{w=0.3} 저 이거 분명 연습했는데..{/cps}"
    M "{cps=27.5}괜찮아. 나도 처음 듣는 척 잘해.{/cps}"
    show kokone winter shy at kokone_left
    A "{cps=24}...바보..{/cps}"
    show kokone winter happy at kokone_left
    A "{cps=24}좋아해.{w=0.5} 나도 좋아해.. [player_given_name!q].{/cps}"
    "{cps=21}그제야 알았다. 좋아하는 사람한테 내 이름을 듣는 게 이렇게나 벅찬 일이었구나.{/cps}"
    $ story_clear_fx()
    scene bg amm_park_out
    with dissolve
    "{cps=21}헤어지기 직전, 코코네는 내 손을 펴 보이곤 손바닥에 남은 희미한 자국을 한참이나 문질렀다.{/cps}"
    hide A_smiling
    hide v2_a
    show kokone winter shy at kokone_left
    A "{cps=24}이건 아까 아프게 해서 미안하다는 뜻이구요..{/cps}"
    "{cps=21}손을 뒤집더니 이번엔 손등에 살며시 입을 맞춘다.{/cps}"
    M "{cps=27.5}...!!!{/cps}"
    show kokone winter shy at kokone_left
    A "{cps=24}이건...{w=0.3} 그냥 제가 하고 싶어서요!{/cps}"
    $ story_clear_fx()
    scene bg M_house_night
    with dissolve
    AI "{cps=33.5}어서 오십시오. 결과를 여쭤봐도 되겠습니까?{/cps}"
    M "{cps=27.5}...아이. 나 내일부터 아침 좀 일찍 깨워줘.{/cps}"
    AI "{cps=33.5}몇 시로 설정할까요?{/cps}"
    M "{cps=27.5}여섯 시 반. 코코네랑 아침에 만나기로 하고 싶어서.{/cps}"
    AI "{cps=33.5}...또 아침을 거르실 생각이십니까?{/cps}"
    M "{cps=27.5}아니. 같이 아침 먹자고 물어볼 거야.{/cps}"
    "{cps=21}삐리릭.{/cps}"
    hide A_smiling
    hide v2_a
    A "{cps=24}‘[player_given_name!q]. 자요?’{/cps}"
    M "{cps=27.5}‘아니. 왜?’{/cps}"
    A "{cps=24}‘내일 아침에 깨면요. 제일 먼저 저한테 전화해 주세요.’{/cps}"
    A "{cps=24}‘저 아직 한 번 더 듣고 싶어서요.’{/cps}"
    "{cps=21}통화 버튼을 눌렀다. 신호음이 채 한 번을 가기도 전에..{/cps}"
    A "{cps=24}...아직 아침 아닌데요~?{/cps}"
    M "{cps=27.5}좋은 아침. 코코네.{/cps}"
    A "{cps=24}...이히히ㅎㅎ 네. 좋은 아침이에요.{/cps}"
    M "{cps=27.5}좋아해.{/cps}"
    A "{cps=24}...응.{w=0.5} 나도.{/cps}"
    "{cps=21}그렇게 우린 크리스마스가 채 끝나기도 전에, 하루를 더 얻었다.{/cps}"
    AI "{cps=33.5}오늘은 제가 준비한 답변을 사용하지 않으셨군요.{/cps}"
    M "{cps=27.5}응. 네 도움을 받는 것과 내 마음을 대신 정해 달라는 건 다른 거였어.{/cps}"
    M "{cps=27.5}앞으로도 도와줘. 하지만 내가 해야 할 말은 내가 할게.{/cps}"
    AI "{cps=33.5}알겠습니다.{/cps}"
    $ story_clear_fx()
    return

label v2_ending_b_good:
    $ story_bgm("memory")
    # 해피 2 | 잊었던 약속
    $ story_clear_fx()
    scene bg happy_big_wheel_in
    with dissolve
    show nozomi winter smile at nozomi_center
    B "{cps=30}야. 밑에 봐봐. 저기 우리 탔던 거 보인다!{/cps}"
    M "{cps=27.5}...보여. 잘 보여.{/cps}"
    show nozomi winter smile at nozomi_center
    B "{cps=30}눈 감고 뭘 봐ㅋㅋㅋㅋ{/cps}"
    M "{cps=27.5}내 눈이 원래 좀 작아.{/cps}"
    show nozomi winter smile at nozomi_center
    B "{cps=30}에휴~ 이리 와봐.{/cps}"
    "{cps=21}눈을 살짝 뜨자 노조미가 두 손으로 내 눈 양옆을 가리고 있었다.{/cps}"
    show nozomi winter smile at nozomi_center
    B "{cps=30}자. 이제 밑에 안 보이지? 앞만 봐.{/cps}"
    M "{cps=27.5}...너밖에 안 보이는데?{/cps}"
    show nozomi winter normal at nozomi_center
    B "{cps=30}...그니깐.{/cps}"
    "{cps=21}손가락 사이로 저녁놀 한 줄기가 새어 들어왔다. 그 너머 남색 하늘에 조그만 달이 떠올랐다.{/cps}"
    show nozomi winter smile at nozomi_center
    B "{cps=30}야. 너 어릴 때 우리 계곡에서 물수제비 뜨던 거 기억나?{/cps}"
    M "{cps=27.5}응. 기억나지. 같이 놀던 날들이 참 많았잖아.{/cps}"
    show nozomi winter smile at nozomi_center
    B "{cps=30}그치. 근데 그중에 내가 아직도 기억하는 게 하나 있거든.{/cps}"
    "{cps=21}노조미가 창밖으로 시선을 돌렸다. 장난스러운 목소리가 조금씩 작아졌다.{/cps}"
    show nozomi winter shy at nozomi_center
    B "{cps=30}우리 둘 다 고등학생이 될 때까지 사귀는 사람이 없으면... 그때는 우리 둘이 사귀자고 했었잖아.{/cps}"
    M "{cps=27.5}...그런 약속을 했었어?{/cps}"
    show nozomi winter normal at nozomi_center
    B "{cps=30}응. 너는 잊었겠지만 나는 기억하고 있었어.{/cps}"
    show nozomi winter sad at nozomi_center
    B "{cps=30}처음에는 그냥 어린애들끼리 한 약속이라고 생각했는데... 시간이 지나도 자꾸 생각나는 거야.{/cps}"
    show nozomi winter sad at nozomi_center
    B "{cps=30}근데 요즘 네가 하는 말이 네 말인지 아이 말인지 모르겠어서... 그 약속을 기억하는 게 나 혼자뿐인 것 같더라.{/cps}"
    M "{cps=27.5}...미안해. 내가 네 마음을 너무 당연하게 생각했어.{/cps}"
    show nozomi winter sad at nozomi_center
    B "{cps=30}아냐. 약속했다고 꼭 사귀어야 하는 건 아니잖아.{/cps}"
    show nozomi winter sad at nozomi_center
    B "{cps=30}나 그거 때문에 네가 억지로 나 좋아해 주는 건 싫어.{/cps}"
    "{cps=21}녀석은 웃으려 했지만 눈가가 조금 붉어져 있었다.{/cps}"
    M "{cps=27.5}노조미. 나 오늘 너한테 하려고 했던 말이 있어.{/cps}"
    M "{cps=27.5}나 너 좋아해.{/cps}"
    show nozomi winter surprised at nozomi_center
    B "{cps=30}...{/cps}"
    show nozomi winter surprised at nozomi_center
    B "{cps=30}...야. 너 방금 내 말 못 들었어?{/cps}"
    M "{cps=27.5}들었어. 근데 이거 아까부터 하려고 했던 말이야.{/cps}"
    M "{cps=27.5}나 오늘 회전목마 타는데.. 네가 자꾸 거울로 뒤를 보더라고.{/cps}"
    M "{cps=27.5}그래서 나도 거울로 너 보고 있었거든?{/cps}"
    show nozomi winter shy at nozomi_center
    B "{cps=30}...응.{/cps}"
    M "{cps=27.5}너랑 눈 마주칠 때마다 좋아 죽겠는 거야. 그게 뭐라고..{/cps}"
    M "{cps=27.5}내릴 때 되니깐 진짜 짜증나더라. 40분이나 기다렸는데 고작 3분 태워주고.{/cps}"
    show nozomi winter smile at nozomi_center
    B "{cps=30}...그럼 한 번 더 타자 그러지 그랬어..{/cps}"
    M "{cps=27.5}그러게. 너랑 하고 싶은 게 맨날 집에 가고 나서야 생각나.{/cps}"
    M "{cps=27.5}...오늘은 집에 가기 전에 말할래.{/cps}"
    $ story_fx("heartbeat")
    M "{cps=27.5}노조미. 나랑 사귀자. 내가 너 좋아해서 그래.{/cps}"
    show nozomi winter cry at nozomi_center
    B "{cps=30}...으..{/cps}"
    show nozomi winter cry at nozomi_center
    B "{cps=30}으아아아아아앙!!{/cps}"
    M "{cps=27.5}ㅇ.. 야!! 왜 울어! 노조미?!{/cps}"
    show nozomi winter cry at nozomi_center
    B "{cps=30}너어.. 진짜아...{w=0.4} 나 진짜 오래 기다렸단 말이야아...{/cps}"
    M "{cps=27.5}...응. 들려줘.{/cps}"
    show nozomi winter cry at nozomi_center
    B "{cps=30}...응!{/cps}"
    show nozomi winter happy at nozomi_center
    B "{cps=30}나도!! 나도 너 엄청 좋아해..!{/cps}"
    $ story_bgm("happy", 0.5)
    $ story_clear_fx()
    scene bg fireworks
    with dissolve
    $ story_fx("fireworks")
    "{cps=21}펑! 펑!!{/cps}"
    "{cps=21}울다가 놀라고, 놀라다가 웃고. 그 와중에도 녀석은 또 내 눈가에 손을 가져다 댔다.{/cps}"
    M "{cps=27.5}야. 이번엔 너도 봐야지.{/cps}"
    "{cps=21}그 손을 살며시 내려 나란히 창밖을 바라봤다.{/cps}"
    M "{cps=27.5}...달이 예쁘네.{/cps}"
    show nozomi winter smile at nozomi_center
    B "{cps=30}응...{w=0.4} 지금쯤이면 달이 손에 닿을 것 같아.{/cps}"
    "{cps=21}그러더니 노조미는 유리창에 비친 내 손 위로 제 손을 꼭 겹쳤다.{/cps}"
    $ story_clear_fx()
    scene bg amm_park_out
    with dissolve
    "직원" "{cps=25}크리스마스 커플 기념사진 찍어드려요~ 두 분! 혹시 커플이세요?{/cps}"
    M "{cps=27.5}아 저희는 소꿉치..{/cps}"
    show nozomi winter shy at nozomi_center
    B "{cps=30}...{/cps}"
    M "{cps=27.5}...소꿉친구였는데요!!{/cps}"
    M "{cps=27.5}저희 이제 커플 맞아요!!!{/cps}"
    show nozomi winter shy at nozomi_center
    B "{cps=30}아 쫌!!! 동네방네 소문을 내라 그냥!!{/cps}"
    $ story_fx("camera")
    "{cps=21}찰칵!{/cps}"
    "{cps=21}사진 속 난 입을 쩌억 벌리고 있었고, 노조미는 그런 내 볼에 입을 맞추고 있었다.{/cps}"
    $ story_clear_fx()
    scene bg M_house_night
    with dissolve
    AI "{cps=33.5}...주인님. 사진을 보정해 드릴까요? 눈을 감으셨습니다.{/cps}"
    M "{cps=27.5}놔둬. 이게 좋아.{/cps}"
    "{cps=21}삐리릭.{/cps}"
    B "{cps=30}‘야 자냐?’{/cps}"
    M "{cps=27.5}‘왜?’{/cps}"
    B "{cps=30}‘아니 그냥ㅎㅎ 남자친구 뭐하나 해서’{/cps}"
    "{cps=21}...미치겠네 진짜.{/cps}"
    "{cps=21}답장을 쓰다 말고 이불을 머리끝까지 뒤집어썼다.{/cps}"
    "{cps=21}한참을 그렇게 실실 웃고 있는데 또 문자가 왔다.{/cps}"
    B "{cps=30}‘너 지금 이불 뒤집어쓰고 웃고 있지ㅋㅋㅋ’{/cps}"
    M "{cps=27.5}‘...어떻게 알았냐?’{/cps}"
    B "{cps=30}‘나도 그러고 있거든.’{/cps}"
    AI "{cps=33.5}오늘은 제가 준비한 답변을 사용하지 않으셨군요.{/cps}"
    M "{cps=27.5}응. 네 도움을 받는 것과 내 마음을 대신 정해 달라는 건 다른 거였어.{/cps}"
    M "{cps=27.5}앞으로도 도와줘. 하지만 내가 해야 할 말은 내가 할게.{/cps}"
    AI "{cps=33.5}알겠습니다.{/cps}"
    $ story_clear_fx()
    return

label v2_ending_both_good:
    $ story_bgm("romance")
    # 해피 3 | 세 번째 사진
    $ story_clear_fx()
    scene bg happy_big_wheel_in
    with dissolve
    "{cps=21}올라간다. 조금씩.. 그리고 천천히..{/cps}"
    "{cps=21}붉게 물든 구름이 어느새 발밑으로 내려가고, 머리 위론 푸르스름한 밤이 내려앉았다.{/cps}"
    show nozomi winter happy at nozomi_right
    B "{cps=30}자! 팔 긴 사람! 일해라!{/cps}"
    M "{cps=27.5}알았어 알았어. 조금만 더 붙어봐.{/cps}"
    hide A_smiling
    hide v2_a
    show kokone winter normal at kokone_left
    A "{cps=24}이 정도면 될까요?{/cps}"
    M "{cps=27.5}ㅇ.. 어... 조금만 떨어져도 될 것 같아.{/cps}"
    show nozomi winter happy at nozomi_right
    B "{cps=30}어쩌라는 거야ㅋㅋㅋ{/cps}"
    "{cps=21}화면 안에 세 사람이 다 들어왔다.{/cps}"
    "{cps=21}이상하게도... 손가락이 움직이질 않았다.{/cps}"
    show kokone winter normal at kokone_left
    A "{cps=24}...[player_given_name!q] 씨?{/cps}"
    M "{cps=27.5}...잠시만.{/cps}"
    M "{cps=27.5}이거 찍고 나면 우리 이제 내려가야 되잖아.{/cps}"
    show nozomi winter normal at nozomi_right
    B "{cps=30}응.{/cps}"
    M "{cps=27.5}내려가면 또 집에 가야 되고..{/cps}"
    show nozomi winter normal at nozomi_right
    B "{cps=30}...응.{/cps}"
    M "{cps=27.5}...나 아까부터 계속 그 생각만 나. 오늘이 우리 셋이 이렇게 노는 마지막 날이면 어떡하지..{/cps}"
    "{cps=21}휴대폰 화면을 껐다. 까만 액정 속에 잔뜩 굳어 있는 내 얼굴이 보였다.{/cps}"
    show kokone winter sad at kokone_left
    A "{cps=24}...저도 조금 아쉬워요. 아까 노조미 씨가 장갑을 나눠 주셨을 때요. 셋이서 이렇게 웃는 시간이 계속되면 좋겠다고 생각했어요.{/cps}"
    show nozomi winter sad at nozomi_right
    B "{cps=30}나도. 근데 요즘 [aisuru_name_with('가', '이')!q] 하는 말이 진짜인지 아닌지 모르겠어서 좀 걱정했거든.{/cps}"
    show kokone winter sad at kokone_left
    A "{cps=24}저도 그랬어요. 오늘은 [player_given_name!q] 씨의 생각을 직접 듣고 싶어요.{/cps}"
    M "{cps=27.5}응. 오늘은 내가 직접 이야기할게. 잘 정리된 말은 아닐지도 몰라.{/cps}"
    show nozomi winter normal at nozomi_right
    B "{cps=30}뭐 어때. 천천히 해.{/cps}"
    "{cps=21}두 사람은 재촉하지 않았다. 나는 휴대폰을 내려놓고 두 사람을 번갈아 바라봤다.{/cps}"
    M "{cps=27.5}...{/cps}"
    M "{cps=27.5}나... 코코네 좋아해.{/cps}"
    show kokone winter shy at kokone_left
    A "{cps=24}...네.{/cps}"
    M "{cps=27.5}노조미. 나 너도 좋아해.{/cps}"
    show nozomi winter shy at nozomi_right
    B "{cps=30}...으응.{/cps}"
    M "{cps=27.5}둘 중에 한 사람한테만 좋아한다고 말하면 잘될 줄 알았어.{/cps}"
    M "{cps=27.5}근데 그러고 나서도 남은 한 사람 연락을 기다릴 것 같아. 그걸 숨기기도 싫고..{/cps}"
    M "{cps=27.5}...미안. 내가 너무 욕심부리지?{/cps}"
    show nozomi winter smile at nozomi_right
    B "{cps=30}어. 진짜 어마어마해.{/cps}"
    show kokone winter happy at kokone_left
    A "{cps=24}...후훗. 근데요. 저도 욕심 좀 부려도 될까요?{/cps}"
    show kokone winter shy at kokone_left
    A "{cps=24}저 [aisuru_name_with('랑', '이랑')!q] 사귀고 싶어요.{/cps}"
    M "{cps=27.5}...!!!{/cps}"
    show kokone winter happy at kokone_left
    A "{cps=24}그리고 노조미랑도 내일 만나고 싶어요. 오늘처럼 같이 이야기하고 놀고 싶어요.{/cps}"
    show kokone winter shy at kokone_left
    A "{cps=24}노조미는... 어때요?{/cps}"
    show nozomi winter smile at nozomi_right
    B "{cps=30}...나도.{/cps}"
    show nozomi winter shy at nozomi_right
    B "{cps=30}근데 나 질투 엄청 할걸? 너희 둘이 데이트하고 온 날엔 나 삐져서 말도 안 할지도 몰라.{/cps}"
    show kokone winter happy at kokone_left
    A "{cps=24}그럼 저한테도 삐졌다고 꼭 얘기해 줘요. 저 눈치 되게 없거든요..{/cps}"
    show nozomi winter smile at nozomi_right
    B "{cps=30}...[player_given_name!q]보단 낫잖아.{/cps}"
    M "{cps=27.5}...그건 그렇지.{/cps}"
    show nozomi winter smile at nozomi_right
    B "{cps=30}거기서 수긍을 해버리면 어떡해 이 바보야ㅋㅋㅋ{/cps}"
    show nozomi winter cry at nozomi_right
    "{cps=21}웃음 끝에 녀석이 소매로 눈을 꾹 눌렀다.{/cps}"
    show nozomi winter cry at nozomi_right
    B "{cps=30}나 너랑 사귈래. 코코네도 너랑 사귀고. 셋 다 그게 좋으면... 우리 그렇게 해보자.{/cps}"
    show kokone winter shy at kokone_left
    A "{cps=24}...응. 나 좋아.{/cps}"
    M "{cps=27.5}나도. 그리고 나.. 둘이서만 속상해하게 안 둘게. 나한테도 꼭 말해줘.{/cps}"
    "{cps=21}다시 카메라를 켰다. 손이 좀 떨려서인지 엉뚱한 데를 눌러버렸다.{/cps}"
    show nozomi winter smile at nozomi_right
    B "{cps=30}그럼 일단 하나만 얘기할게.{/cps}"
    M "{cps=27.5}응. 뭔데?{/cps}"
    show nozomi winter smile at nozomi_right
    B "{cps=30}...너 지금 동영상 찍고 있는 거 알아?{/cps}"
    M "{cps=27.5}...뭐?{/cps}"
    $ story_bgm("happy", 0.5)
    $ story_clear_fx()
    scene bg fireworks
    with dissolve
    $ story_fx("fireworks")
    "{cps=21}콰아앙!!{/cps}"
    "{cps=21}놀라서 내려다본 화면엔 방금 내 엄지로 눌러버린 빨간 녹화 버튼과...{/cps}"
    "{cps=21}불꽃에 환하게 비친 두 사람의 웃는 얼굴이 있었다.{/cps}"
    hide A_smiling
    hide v2_a
    show kokone winter happy at kokone_left
    A "{cps=24}[player_given_name!q]! 지금이에요! 여기 봐요~!{/cps}"
    show nozomi winter happy at nozomi_right
    B "{cps=30}빨리빨리 와~!{/cps}"
    "{cps=21}고개를 숙였다. 양쪽에서 빨간 장갑 두 짝이 내 볼을 감싸왔다.{/cps}"
    "{cps=21}이윽고 화면 가득 세 사람의 얼굴이 담겼다.{/cps}"
    $ story_clear_fx()
    scene bg M_house_night
    with dissolve
    AI "{cps=33.5}세 분 모두 눈을 뜨신 장면을 찾았습니다. 사진으로 저장할까요?{/cps}"
    M "{cps=27.5}응. 아 잠깐만! 그 전으로 좀 돌려봐.{/cps}"
    AI "{cps=33.5}이 부분은 화면이 많이 흔들립니다.{/cps}"
    M "{cps=27.5}괜찮아. 소리 좀 키워줘.{/cps}"
    hide A_smiling
    hide v2_a
    A "{cps=24}‘[player_given_name!q]! 지금이에요! 여기 봐요~!’{/cps}"
    B "{cps=30}‘빨리빨리 와~!’{/cps}"
    M "{cps=27.5}‘빨리 갈게 지금 ㅂ.. 아야!! 볼 좀 놔봐!!’{/cps}"
    "{cps=21}...아. 이거였구나.{/cps}"
    "{cps=21}언젠가 단잠을 깨운 알람 소리에 듣지 못했던 그 뒷부분.{/cps}"
    "{cps=21}웃느라 숨을 못 쉬는 내 목소리가 들린다.{/cps}"
    M "{cps=27.5}아이. 이거 내일 아침 알람으로 해줄래?{/cps}"
    AI "{cps=33.5}...이 소리로 잠에서 깨실 수 있겠습니까?{/cps}"
    M "{cps=27.5}응.{w=0.5} 이젠 깨는 게 더 좋아.{/cps}"
    AI "{cps=33.5}오늘은 제가 준비한 답변을 사용하지 않으셨군요.{/cps}"
    M "{cps=27.5}응. 네 도움을 받는 것과 내 마음을 대신 정해 달라는 건 다른 거였어.{/cps}"
    M "{cps=27.5}앞으로도 도와줘. 하지만 내가 해야 할 말은 내가 할게.{/cps}"
    AI "{cps=33.5}알겠습니다.{/cps}"
    $ story_clear_fx()
    return

label v2_ending_a_bad:
    $ story_bgm("anxiety")
    # 의존 1 | 다시 한 번
    $ story_clear_fx()
    scene bg big_wheel_in
    with dissolve
    "{cps=21}창문에 이마를 살짝 기댄 코코네가 입김을 호오 불었다.{/cps}"
    "{cps=21}뿌옇게 흐려진 유리창에 검지로 조그만 별을 그린다.{/cps}"
    "안내 방송" "{cps=25}발사대 점검으로 금일 불꽃놀이는 취소되었습니다. 죄송합니다.{/cps}"
    hide A_smiling
    hide v2_a
    show kokone winter sad at kokone_left
    A "{cps=24}...아.. 안 돼..{/cps}"
    "{cps=21}괜찮아. 비가 올 경우. 눈이 올 경우. 그리고 불꽃놀이가 취소될 경우.{/cps}"
    "{cps=21}...다 있다.{/cps}"
    M "{cps=27.5}아쉽게도 불꽃놀이를 볼 수 없게 됐네.{/cps}"
    M "{cps=27.5}하지만 코코네. 내 눈앞엔 불꽃보다 더 아름다운...{/cps}"
    show kokone winter normal at kokone_left
    A "{cps=24}저기요.{/cps}"
    M "{cps=27.5}응?{/cps}"
    show kokone winter normal at kokone_left
    A "{cps=24}...저 지금 뭐 그렸게요?{/cps}"
    M "{cps=27.5}...어?{/cps}"
    "{cps=21}고개를 들었다. 유리창엔 물방울 하나가 길게 꼬리를 끌며 흘러내리고 있었다.{/cps}"
    show kokone winter normal at kokone_left
    A "{cps=24}...아까부터 거기 뭐가 있어요?{/cps}"
    M "{cps=27.5}아.. 이거? 내가 오늘 할 말 좀 정리해 온 건데..{/cps}"
    show kokone winter normal at kokone_left
    A "{cps=24}...제가 불꽃놀이 못 봐서 아쉽다고 하는 것도요?{/cps}"
    "{cps=21}...들켰다.{/cps}"
    M "{cps=27.5}미안해. 내가 말을 잘 못하니깐 아이한테 좀 부탁했어. 근데 내 마음은 진짜야!{/cps}"
    show kokone winter normal at kokone_left
    A "{cps=24}...그럼 [player_given_name!q] 씨. 저희 아까처럼 다시 한번 해볼까요?{/cps}"
    "{cps=21}코코네가 웃는다. 아침에 그랬던 것처럼.{/cps}"
    show kokone winter happy at kokone_left
    A "{cps=24}아아~ 불꽃놀이 정말 보고 싶었는데... 아쉽네요..{/cps}"
    M "{cps=27.5}...{/cps}"
    "{cps=21}코코네가 내 쪽으로 몸을 기울인다.{/cps}"
    "{cps=21}...뭐라도 말해야 된다. 빨리. 뭐라도..{/cps}"
    M "{cps=27.5}...하지만 코코네. 내 눈앞엔 불꽃보다 더 아름다운...{/cps}"
    show kokone winter sad at kokone_left
    A "{cps=24}...아..{/cps}"
    "{cps=21}웃고 있던 입꼬리가 천천히 내려갔다.{/cps}"
    M "{cps=27.5}나랑 사귀어 줄래?{/cps}"
    show kokone winter sad at kokone_left
    A "{cps=24}...죄송해요.{/cps}"
    show kokone winter sad at kokone_left
    A "{cps=24}저 오늘 그 말 들으면 무조건 네, 하고 대답하려고 했거든요..?{/cps}"
    show kokone winter sad at kokone_left
    A "{cps=24}근데... 제가 한 번 더 기회를 드리면 그 다음엔 또 뭘 읽으실까..{/cps}"
    show kokone winter sad at kokone_left
    A "{cps=24}...이젠 그게 무서워요.{/cps}"
    "{cps=21}코코네가 다시 유리에 입김을 불었다. 희미하게 별 하나가 되살아났다.{/cps}"
    show kokone winter sad at kokone_left
    A "{cps=24}...별이요.{/cps}"
    show kokone winter sad at kokone_left
    A "{cps=24}아까 [player_given_name!q] 씨한테 보여드리려고 그린 거..{/cps}"
    $ story_bgm("dependency", 2.0)
    $ story_clear_fx()
    scene bg bad_ending
    with dissolve
    "{cps=21}주차장에 서서 내 휴대폰을 내려다봤다.{/cps}"
    "{cps=21}‘상대가 아쉬워할 경우.’{/cps}"
    "{cps=21}그 밑에 조그맣게 적혀 있는 문장을 그제야 읽었다.{/cps}"
    "{cps=21}‘잠시 상대가 바라보는 곳을 함께 바라보십시오.’{/cps}"
    M "{cps=27.5}...아..{/cps}"
    M "{cps=27.5}나 그거 하나를 못 했네..{/cps}"
    $ story_clear_fx()
    scene bg M_house_night
    with dissolve
    AI "{cps=33.5}어서 오십시오. 결과는 어떠셨습니까?{/cps}"
    M "{cps=27.5}...아이. 나 한 번만 더 하면 잘할 수 있을 것 같아.{/cps}"
    AI "{cps=33.5}다시 계산하겠습니다.{w=0.6} 다음 만남의 예상 성공 확률은 84.7퍼센트입니다.{/cps}"
    M "{cps=27.5}...84.7...{/cps}"
    M "{cps=27.5}그럼... 다시 만나달라는 말부터 좀 적어줘.{/cps}"
    $ story_clear_fx()
    return

label v2_ending_b_bad:
    $ story_bgm("anxiety")
    # 의존 2 | 거울
    $ story_clear_fx()
    scene bg big_wheel_in
    with dissolve
    show nozomi winter serious at nozomi_center
    B "{cps=30}야. 기억나? 초등학생 때 여기서 너 울었잖아.{/cps}"
    M "{cps=27.5}물론이지. 함께한 추억은 나한테 무엇보다 소중하니깐.{/cps}"
    show nozomi winter smile at nozomi_center
    B "{cps=30}...푸핫. 뭐야 그 말투ㅋㅋㅋ{/cps}"
    "{cps=21}...웃었다. 역시 효과가 있구만!{/cps}"
    "안내 방송" "{cps=25}죄송합니다. 금일 불꽃놀이는 기상 악화로 취소되었습니다.{/cps}"
    show nozomi winter sad at nozomi_center
    B "{cps=30}아... 안 돼. 이번엔 같이 보려고 했는데..{/cps}"
    M "{cps=27.5}불꽃놀이가 취소되어 많이 아쉽겠구나.{/cps}"
    show nozomi winter sad at nozomi_center
    B "{cps=30}...{/cps}"
    M "{cps=27.5}하지만 지난 16년간 우리 둘이 쌓아온 추억은...{/cps}"
    show nozomi winter sad at nozomi_center
    B "{cps=30}야. 나 지금 되게 이상해.{/cps}"
    M "{cps=27.5}...응?{/cps}"
    show nozomi winter sad at nozomi_center
    B "{cps=30}아까부터 자꾸 너한테 문자를 보내고 싶어.{/cps}"
    show nozomi winter serious at nozomi_center
    B "{cps=30}‘야ㅋㅋ 내 앞에 어떤 이상한 애가 앉아 있는데 얘 말하는 거 좀 봐봐’ 하고..{/cps}"
    show nozomi winter sad at nozomi_center
    B "{cps=30}...근데 보낼 데가 없네?{/cps}"
    "{cps=21}가슴이 철렁했다. 어릴 때부터 몇 번이고 들어왔던, 울기 직전의 웃음소리다.{/cps}"
    M "{cps=27.5}노조미. 잠깐만. 그게..{/cps}"
    show nozomi winter sad at nozomi_center
    B "{cps=30}응. 그래. 그렇게 말해봐.{/cps}"
    show nozomi winter sad at nozomi_center
    B "{cps=30}나 기다릴게. 내려갈 때까지 아무 말 안 해도 돼.{/cps}"
    "{cps=21}...한 바퀴에 15분. 남은 시간은 앞으로 6분.{/cps}"
    "{cps=21}바지 주머니 속에 접어둔 종이 끝이 손톱 밑을 파고든다.{/cps}"
    M "{cps=27.5}...노조미. 지난 16년간 우리 둘이 쌓아온 추억은...{/cps}"
    show nozomi winter sad at nozomi_center
    B "{cps=30}...하아..{/cps}"
    M "{cps=27.5}그 추억을 앞으론 연인으로서...{w=0.4} 노조미?{/cps}"
    show nozomi winter sad at nozomi_center
    B "{cps=30}...안 사귈래.{/cps}"
    show nozomi winter sad at nozomi_center
    B "{cps=30}나 너랑 사귀면 진짜 재밌을 것 같았거든?{/cps}"
    show nozomi winter sad at nozomi_center
    B "{cps=30}오늘 너랑 놀면서 제일 재밌었던 게 뭔지 알아?{/cps}"
    show nozomi winter serious at nozomi_center
    B "{cps=30}회전목마에서.. 거울로 너 몰래 보는 거.{/cps}"
    show nozomi winter sad at nozomi_center
    B "{cps=30}...그때는 네가 정말 너 같았어.{/cps}"
    "{cps=21}문이 열렸다. 먼저 내린 노조미가 습관처럼 뒤로 손을 내밀었다.{/cps}"
    "{cps=21}내가 그 손을 잡기도 전에 녀석은 장갑을 고쳐 끼는 척 손을 거둬들였다.{/cps}"
    $ story_bgm("dependency", 2.0)
    $ story_clear_fx()
    scene bg bad_ending
    with dissolve
    "{cps=21}저 멀리 회전목마가 아직도 돌아가고 있다.{/cps}"
    "{cps=21}회전목마의 불빛이 빙글빙글 돌아간다.{/cps}"
    "{cps=21}다음 바퀴에도. 그 다음 바퀴에도.{/cps}"
    M "{cps=27.5}...나 너 진짜 좋아하는데..{/cps}"
    "{cps=21}...뭐야. 이렇게 쉽게 나오는 말이었어?{/cps}"
    $ story_clear_fx()
    scene bg M_house_night
    with dissolve
    AI "{cps=33.5}츠키시로 노조미님과의 다음 만남에서 예상 성공 확률은 92.3퍼센트입니다.{/cps}"
    M "{cps=27.5}...아이. 방금 집에 오면서 내가 한 말 들었지?{/cps}"
    AI "{cps=33.5}네. ‘나 너 진짜 좋아하는데.’라고 하셨습니다.{/cps}"
    M "{cps=27.5}...응. 그거..{/cps}"
    M "{cps=27.5}...좀 더 자연스럽게 바꿔줘.{/cps}"
    $ story_clear_fx()
    return

label v2_ending_both_bad:
    $ story_bgm("anxiety")
    # 의존 3 | 두 부
    $ story_clear_fx()
    scene bg big_wheel_in
    with dissolve
    show nozomi winter serious at nozomi_right
    B "{cps=30}...뭐야. 하늘에 구름밖에 안 보이잖아.{/cps}"
    hide A_smiling
    hide v2_a
    show kokone winter normal at kokone_left
    A "{cps=24}그럼 저희 얼굴만 나오게 찍을까요?{/cps}"
    M "{cps=27.5}잠깐. 그 전에 둘한테 할 말이 있어.{/cps}"
    "{cps=21}아침에 준비해 둔 두 통의 편지를 꺼냈다. 두 사람에게 각각 전달하면 된다고 생각했다.{/cps}"
    "{cps=21}가방에서 봉투 두 개를 꺼내 각자의 이름을 확인하고 건넸다.{/cps}"
    "안내 방송" "{cps=25}발사대 점검으로 금일 불꽃놀이는 취소되었습니다. 죄송합니다.{/cps}"
    show kokone winter normal at kokone_left
    A "{cps=24}어머... 저희한테요?{/cps}"
    show nozomi winter surprised at nozomi_right
    B "{cps=30}우와아.. 야 너 이런 것도 할 줄 알았어?{/cps}"
    "{cps=21}조심스레 봉투를 뜯는 두 사람. 노조미는 손가락을 편지지 밑에 대고 한 줄 한 줄 읽어 내려갔다.{/cps}"
    show nozomi winter serious at nozomi_right
    B "{cps=30}...‘내가 제일 먼저 보여주고 싶은 사람이 있어.’{/cps}"
    show kokone winter normal at kokone_left
    A "{cps=24}...‘기쁜 일이 생기면 누구보다 먼저 전화를 걸고 싶은 사람.’{/cps}"
    show nozomi winter sad at nozomi_right
    B "{cps=30}...코코네짱. 그거 다음 줄 뭐야?{/cps}"
    show kokone winter sad at kokone_left
    A "{cps=24}...{/cps}"
    show kokone winter sad at kokone_left
    A "{cps=24}‘그게 바로 너야.’{/cps}"
    "{cps=21}두 장의 편지지가 나란히 놓였다.{/cps}"
    M "{cps=27.5}잠깐만! 둘 다 좋아하니깐 당연히 하고 싶은 말도 같지! 그래서 난 우리 셋이...{/cps}"
    show nozomi winter sad at nozomi_right
    B "{cps=30}...너 그때 우리한테 똑같은 답장 보냈을 때.{/cps}"
    show nozomi winter sad at nozomi_right
    B "{cps=30}그때 내가 뭐라 그랬는지 기억해?{/cps}"
    M "{cps=27.5}...{/cps}"
    show kokone winter sad at kokone_left
    A "{cps=24}...이거 직접 쓰셨어요?{/cps}"
    M "{cps=27.5}...아이한테 부탁하긴 했는데.. 내가 직접 손으로 다 옮겨 적었어.{/cps}"
    show nozomi winter sad at nozomi_right
    B "{cps=30}...두 번이나 썼네.{/cps}"
    show nozomi winter sad at nozomi_right
    B "{cps=30}그럼 쓰다가 한 번쯤은 우리 둘이 이거 같이 읽을 거란 생각 안 들었어?{/cps}"
    M "{cps=27.5}...따로 읽으면 괜찮을 거라고..{/cps}"
    "{cps=21}아.{/cps}"
    show kokone winter sad at kokone_left
    A "{cps=24}...그랬구나.{/cps}"
    show kokone winter sad at kokone_left
    A "{cps=24}그럼 저희가 이렇게 친해진 게 참 곤란하셨겠어요.{/cps}"
    M "{cps=27.5}아냐!! 아니야 코코네. 그게 아니라...{/cps}"
    show nozomi winter sad at nozomi_right
    B "{cps=30}코코네짱. 나 여기 좀 봐봐.{/cps}"
    "{cps=21}노조미가 장갑 낀 손으로 코코네의 눈 밑을 살살 닦아줬다.{/cps}"
    show nozomi winter sad at nozomi_right
    B "{cps=30}...우리 그냥 둘이 찍자. 오늘 예쁘게 하고 왔잖아.{/cps}"
    show kokone winter sad at kokone_left
    A "{cps=24}...네. 잠깐만요.. 저 웃을 수 있어요.{/cps}"
    "{cps=21}아무도 내게 사진을 찍어달라곤 하지 않았다.{/cps}"
    $ story_bgm("dependency", 2.0)
    $ story_clear_fx()
    scene bg bad_ending
    with dissolve
    "{cps=21}텅 빈 주차장에서 아침에 찍은 사진을 다시 열어봤다.{/cps}"
    "{cps=21}환하게 웃는 두 사람. 그 사이에 얼굴도 없이 빨갛게 흔들리는 목도리 하나.{/cps}"
    M "{cps=27.5}...뭐야.{/cps}"
    M "{cps=27.5}처음부터 나만 없었네..{/cps}"
    $ story_clear_fx()
    scene bg M_house_night
    with dissolve
    AI "{cps=33.5}...다음 만남에서의 예상 성공 확률은 53.2퍼센트입니다.{/cps}"
    M "{cps=27.5}...좀 더 올리는 방법을 찾아줘.{/cps}"
    AI "{cps=33.5}두 분께 각각 다른 사과문을 작성해 드릴까요?{/cps}"
    M "{cps=27.5}...응.{/cps}"
    M "{cps=27.5}이번엔...{w=0.5} 나란히 놓고 한번 비교도 해줘.{/cps}"
    $ story_clear_fx()
    return

label v2_ending_a_wrong:
    $ story_bgm("reflection")
    $ story_clear_fx()
    scene bg big_wheel_in
    with dissolve
    # 관람차 내부, 조용한 기계음
    "{cps=21}관람차가 천천히 올라갔다. 창밖의 불빛은 아름다웠지만 마음은 이상하리만큼 무거웠다.{/cps}"
    hide A_smiling
    hide v2_a
    show kokone winter normal at kokone_left
    A "{cps=24}[player_given_name!q] 씨. 오늘 즐거우셨어요?{/cps}"
    M "{cps=27.5}응. 정말 재밌었어.{/cps}"
    show kokone winter normal at kokone_left
    A "{cps=24}저도요. 그런데 점심때부터 조금 신경 쓰이는 게 있었어요.{/cps}"
    M "{cps=27.5}...뭔데?{/cps}"
    show kokone winter normal at kokone_left
    A "{cps=24}츠키시로 상 이야기요. 그분이 많이 보고 싶으신가요?{/cps}"
    M "{cps=27.5}아니... 그냥 오래 알고 지낸 친구니까.{/cps}"
    "{cps=21}그렇게 대답했지만 마음이 편해지지 않았다. 노조미가 웃는 모습이 떠올랐다. 지금 이 풍경을 보면 무슨 말을 할까.{/cps}"
    show kokone winter normal at kokone_left
    A "{cps=24}[player_given_name!q] 씨. 오늘 저한테 하실 말씀이 있으셨죠?{/cps}"
    M "{cps=27.5}응. 처음부터 크리스마스에는 코코네에게 고백하고 싶었어.{/cps}"
    M "{cps=27.5}그래서 오늘도 너를 불렀는데...{/cps}"
    "{cps=21}그 뒤의 말이 나오지 않았다. 처음에 세운 목표를 이루고 싶다는 생각과 지금 누군가를 좋아한다는 마음은 같은 것일까.{/cps}"
    show kokone winter shy at kokone_left
    A "{cps=24}...처음부터요?{/cps}"
    M "{cps=27.5}응. 그런데 지금은... 나도 잘 모르겠어.{/cps}"
    show kokone winter sad at kokone_left
    A "{cps=24}그렇군요.{/cps}"
    "{cps=21}코코네는 한동안 아무 말도 하지 않았다. 무릎 위에 놓인 손을 꼭 쥐었다.{/cps}"
    show kokone winter sad at kokone_left
    A "{cps=24}저는 [player_given_name!q] 씨가 저를 알아가면서 좋아해 주셨으면 했어요. 처음에 세운 목표를 이루기 위해서가 아니라요.{/cps}"
    M "{cps=27.5}미안해. 나 정말 너한테 상처 주려고 한 건 아니야.{/cps}"
    show kokone winter sad at kokone_left
    A "{cps=24}알아요. 그래서 더 슬프네요.{/cps}"
    show kokone winter sad at kokone_left
    A "{cps=24}저는 지금의 [player_given_name!q] 씨 마음에 제가 있는지 확신할 수 없어요. 오늘은 여기까지 할게요.{/cps}"
    "{cps=21}관람차가 내려오는 동안 나는 창밖만 바라봤다. 코코네도 더 이상 말을 꺼내지 않았다.{/cps}"
    $ story_clear_fx()
    scene bg amm_park_out
    with dissolve
    hide A_smiling
    hide v2_a
    show kokone winter happy at kokone_left
    A "{cps=24}오늘 함께해 주셔서 감사했어요. 조심히 들어가세요.{/cps}"
    M "{cps=27.5}...응. 미안해.{/cps}"
    "{cps=21}코코네가 떠난 뒤 휴대폰을 꺼냈다. 노조미에게 전화를 걸었다.{/cps}"
    B "{cps=30}여보세요?{/cps}"
    M "{cps=27.5}노조미. 오늘 뭐 했어?{/cps}"
    B "{cps=30}그냥 집에 있었어. 너 오늘 코코네랑 놀러 간 거야?{/cps}"
    M "{cps=27.5}응... 미안. 나 사실 네 생각이 계속 났어.{/cps}"
    B "{cps=30}...[player_given_name!q]. 나한테 지금 그런 말 하면 어떡해.{/cps}"
    B "{cps=30}나도 너랑 같이 놀고 싶었어. 근데 네가 다른 사람을 선택했잖아.{/cps}"
    M "{cps=27.5}...미안해.{/cps}"
    B "{cps=30}오늘은 그만 얘기하자. 나도 생각할 시간이 필요해.{/cps}"
    "{cps=21}통화가 끝났다. 화면이 어두워지자 내 얼굴이 비쳤다.{/cps}"
    $ story_bgm("sad", 2.0)
    $ story_clear_fx()
    scene bg bad_ending
    with dissolve
    "{cps=21}주차장 너머로 놀이공원의 불빛이 반짝였다. 사람들의 웃음소리가 멀어져 갔다.{/cps}"
    "{cps=21}내가 잘못한 건 한 사람을 선택했다는 사실이 아니었다. 내 마음을 제대로 살피지 않고 두 사람에게 기대를 품게 했다는 사실이었다.{/cps}"
    M "{cps=27.5}...미안해.{/cps}"
    "{cps=21}이번에는 그 말을 들어줄 사람이 곁에 없었다.{/cps}"
    $ story_clear_fx()
    return

label v2_ending_b_wrong:
    $ story_bgm("reflection")
    $ story_clear_fx()
    scene bg big_wheel_in
    with dissolve
    # 관람차 내부, 조용한 기계음
    "{cps=21}관람차가 천천히 올라갔다. 창밖의 불빛은 아름다웠지만 마음은 이상하리만큼 무거웠다.{/cps}"
    show nozomi winter sad at nozomi_center
    B "{cps=30}야. [player_given_name!q]. 너 오늘 나랑 놀아서 재밌었어?{/cps}"
    M "{cps=27.5}응. 당연하지.{/cps}"
    show nozomi winter question at nozomi_center
    B "{cps=30}...그럼 왜 아까부터 코코네 생각해?{/cps}"
    M "{cps=27.5}...그게.{/cps}"
    "{cps=21}점심에 무심코 꺼낸 이름이 다시 머릿속에 떠올랐다. 코코네와 함께 이 풍경을 보고 싶다는 생각까지 들었다.{/cps}"
    show nozomi winter question at nozomi_center
    B "{cps=30}나랑 있으면 편하잖아. 그래서 나 부른 거야?{/cps}"
    M "{cps=27.5}노조미랑 있으면 즐거워. 그건 진짜야.{/cps}"
    show nozomi winter serious at nozomi_center
    B "{cps=30}응. 나도 그래. 근데 그거랑 나를 좋아하는 건 다른 거잖아.{/cps}"
    M "{cps=27.5}...응.{/cps}"
    "{cps=21}나는 그 차이를 생각하지 않았다. 익숙한 웃음에 기대면 복잡한 마음도 사라질 줄 알았다.{/cps}"
    M "{cps=27.5}미안해. 아직 코코네한테 전하고 싶은 말이 남아 있는 것 같아.{/cps}"
    show nozomi winter sad at nozomi_center
    B "{cps=30}...그렇구나.{/cps}"
    "{cps=21}노조미가 고개를 돌렸다. 창에 비친 얼굴은 웃고 있지 않았다.{/cps}"
    show nozomi winter sad at nozomi_center
    B "{cps=30}나 오늘 진짜 기대했거든. 네가 전화해서 같이 가자고 했을 때.{/cps}"
    show nozomi winter sad at nozomi_center
    B "{cps=30}근데 나도 누군가 대신해서 네 옆에 있는 건 싫어.{/cps}"
    M "{cps=27.5}노조미... 미안해.{/cps}"
    show nozomi winter sad at nozomi_center
    B "{cps=30}우리 오늘은 그냥 여기까지만 하자. 나 지금은 웃으면서 장난 못 치겠어.{/cps}"
    "{cps=21}관람차가 내려왔다. 문이 열릴 때까지 우리는 아무 말도 하지 못했다.{/cps}"
    $ story_clear_fx()
    scene bg amm_park_out
    with dissolve
    show nozomi winter serious at nozomi_center
    B "{cps=30}나 먼저 갈게. 조심히 가.{/cps}"
    M "{cps=27.5}...응.{/cps}"
    hide nozomi
    "{cps=21}노조미가 떠난 뒤 한참을 서 있었다. 결국 코코네에게 전화를 걸었다.{/cps}"
    hide A_smiling
    hide v2_a
    A "{cps=24}여보세요? [player_given_name!q] 씨?{/cps}"
    M "{cps=27.5}코코네. 오늘 어떻게 보냈어?{/cps}"
    A "{cps=24}...그냥 평범하게 보냈어요. 노조미 씨와 함께 계신 줄 알았는데요.{/cps}"
    M "{cps=27.5}응. 그런데 나... 네 생각이 자꾸 나서.{/cps}"
    A "{cps=24}...[player_given_name!q] 씨. 그 말씀은 노조미 씨에게도 하셨나요?{/cps}"
    M "{cps=27.5}응. 미안해.{/cps}"
    A "{cps=24}저도 오늘 [player_given_name!q] 씨와 만나고 싶었어요. 하지만 지금은 그 말씀을 기쁘게 받아들일 수 없을 것 같아요.{/cps}"
    A "{cps=24}조금 시간을 주세요. 오늘은 이만 끊을게요.{/cps}"
    "{cps=21}통화가 끝났다. 화면이 어두워지자 내 얼굴이 비쳤다.{/cps}"
    $ story_bgm("sad", 2.0)
    $ story_clear_fx()
    scene bg bad_ending
    with dissolve
    "{cps=21}주차장 너머로 놀이공원의 불빛이 반짝였다. 사람들의 웃음소리가 멀어져 갔다.{/cps}"
    "{cps=21}내가 잘못한 건 한 사람을 선택했다는 사실이 아니었다. 내 마음을 제대로 살피지 않고 두 사람에게 기대를 품게 했다는 사실이었다.{/cps}"
    M "{cps=27.5}...미안해.{/cps}"
    "{cps=21}이번에는 그 말을 들어줄 사람이 곁에 없었다.{/cps}"
    $ story_clear_fx()
    return

label v2_ending_none:
    $ story_bgm("reflection")
    # 노멀 | 보내지 않은 말. 약속 후 조건 미달로 돌아온 경우도 처리.
    $ story_clear_fx()
    scene bg M_house_night
    with dissolve
    if v2_final in ("A", "B", "both"):
        "{cps=21}관람차가 한 바퀴를 다 돌고, 집 앞에서 잘 가라는 인사를 나눌 때까지.{/cps}"
        "{cps=21}난 결국 하고 싶었던 말을 한마디도 꺼내지 못했다.{/cps}"
    else:
        "{cps=21}점심 먹고 나서. 세 시가 되면. 늦어도 해가 지기 전엔..{/cps}"
        "{cps=21}그렇게 몇 번이나 시간을 정해놓고, 결국 이 시간까지 와버렸다.{/cps}"
    AI "{cps=33.5}주인님. 크리스마스가 끝나기까지 1분 남았습니다.{/cps}"
    M "{cps=27.5}...아이. ‘메리 크리스마스’ 뒤에 뭐라고 붙이면 좋을까?{/cps}"
    AI "{cps=33.5}누구에게 보내실 예정입니까?{/cps}"
    M "{cps=27.5}...{/cps}"
    M "{cps=27.5}...글쎄.{/cps}"
    "{cps=21}깜빡. 깜빡.{/cps}"
    "{cps=21}한 글자도 늘어나지 않는 문장 뒤에서 가느다란 선 하나가 혼자 바쁘게 움직인다.{/cps}"
    AI "{cps=33.5}12월 26일입니다.{/cps}"
    M "{cps=27.5}...아.{/cps}"
    "{cps=21}한 글자씩 지웠다. 제일 마지막에 남은 ‘메’ 한 글자까지.{/cps}"
    M "{cps=27.5}아이. 내일은 평소보다 30분만 일찍 깨워줘.{/cps}"
    AI "{cps=33.5}일정을 등록하시겠습니까?{/cps}"
    M "{cps=27.5}...응. 아침에 산책 좀 하게.{/cps}"
    $ story_clear_fx()
    scene bg go_to_school
    with dissolve
    "{cps=21}다음 날 아침. 신호등 건너편에서 익숙한 뒷모습이 보였다.{/cps}"
    "{cps=21}손이 버릇처럼 주머니 속 휴대폰을 더듬었다.{/cps}"
    "{cps=21}...에휴. 인사 하나 하는데 뭘 또.{/cps}"
    M "{cps=27.5}저기..!{/cps}"
    "{cps=21}내 목소리가 생각보다 작았는지, 그대로 멀어지는 뒷모습.{/cps}"
    "{cps=21}숨을 크게 들이켰다.{/cps}"
    M "{cps=27.5}야아~!{w=0.4} 좋은 아침!!{/cps}"
    "{cps=21}...이번엔 돌아봤다.{/cps}"
    $ story_clear_fx()
    return

label v2_ending_dependency_none:
    $ story_bgm("dependency")
    $ story_clear_fx()
    scene bg M_house_night
    with dissolve
    M "{cps=27.5}아이. 내일은 어떻게 해야 할까?{/cps}"
    AI "{cps=33.5}원하시는 일정을 말씀해 주십시오.{/cps}"
    M "{cps=27.5}...그것도 네가 정해주면 안 돼?{/cps}"
    "{cps=21}내가 무엇을 원하는지부터 생각해야 했다. 하지만 나는 다시 화면을 바라봤다.{/cps}"
    scene black
    with fade
    return
