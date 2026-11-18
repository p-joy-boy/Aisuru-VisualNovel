define AI = Character('AI비서', color="#c8ffc8")
label scene_5:
    
    scene bg M_house_night
    with dissolve

    "{cps=21}삐리릭{/cps}"

    show AI_normal:
        zoom 0.5

    AI "{cps=33.5}어서오세요 마세 센토님…{w=0.3} 평소보다 귀가 시간이 18분 늦었습니다.{/cps}"

    M "{cps=5}...{/cps}{w=0.3}{cps=27.5}그건 어떻게 알아?{/cps}"

    AI "{cps=33.5}감정 분석을 실시합니다.{/cps}"

    M "{cps=27.5}갑자기??{w=0.3} 아니아니 안해도 돼…!!{/cps}"

    AI "{cps=33.5}실시 완료{/cps}"
    AI "{cps=33.5}평소보다 심박수가 평균 19\% 증가했습니다.{/cps}"
    AI "{cps=33.5}행복 지수 또한 증가했네요. 오늘 뭔가 설레는 일이 있으셨나요?{/cps}"

    M "{cps=27.5}닥쳐…{/cps}"

    hide AI_normal
    show AI_happy:
        zoom 0.7
    AI "{cps=33.5}후훗. 알겠습니다.{/cps}"
    AI "{cps=33.5}목욕부터 하시겠습니까?{w=0.3} 아니면 저녁밥부터 드시겠습니까?{/cps}"

    M "{cps=27.5}밥 줘{/cps}"

    AI "{cps=33.5}네 알겠습니다. 오늘은 맛있는 된장국을 준비하겠습니다.{/cps}"
    AI "{cps=5}...{/cps}{w=0.3}{cps=33.5} 그리고 혹시 걱정거리가 있으시다면 저에게 물어봐주세요{/cps}"
    AI "{cps=33.5}상담 기능 또한 존재합니다.{/cps}"

    M "{cps=27.5}내가 알아서 할게요.{/cps}"
    
    jump scene_6