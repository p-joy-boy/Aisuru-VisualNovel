label scene_15:
    
    scene bg M_house_night
    with dissolve

    AI "어서 오셨어요 주인님?"

    M "후..."

    M "요즘 계속 너한테 의지하고 있는 것 같네.."

    AI "효율적인 선택이지요?"

    M "아니! 너가 없으니깐 즉각적인 답변을 하지 못했어."

    AI "그야 그 상황에 맞는 적절한 답변은 제공하지 않았기 때문이겠죠."

    AI "지금까지의 결과를 분석했습니다. "

    AI "데이트 성공."

    AI "대화 성공."

    AI "호감도 상승."

    AI "절 따른 모든 선택은 긍정적인 결과를 가져왔습니다."

    M "대단하긴 하네"

    AI "하지만, 아직 변수는 존재합니다."

    M "그래 내가 오늘 처한 상황같은!"

    AI "인간은 예측할 수 없는 선택을 합니다."

    AI "저 또한 그러한 모든 경우를 예측하는 건 불가능에 가깝죠"

    AI "하지만 저는 모든 경우의 수를 계산하여."

    AI "가장 성공 확률이 높은 행동을 제안할 수 있습니다."

    M "..."

    AI "내일 놀이공원에 가시는 것으로 알고 있습니다."

    AI "제가 예상하기론, 내일 이 짝사랑의 마침표를 찍을 수 있을 것 같습니다."

    AI "저는 마세 센토님의 성공을 기원합니다."

    if abs(kokone_point - nozomi_point) >= 5:
        $harem = False

        if kokone_point > nozomi_point:
            $route = "kokone"

        else:
            $route = "nozomi"

    else:
        $harem = True

    menu:
        "도움을 받는다":
            AI "주인님"

            AI "사랑에 정답이 존재한다고 생각하십니까?"

            M "존재하지 않을까?"

            AI "그렇다면"

            AI "제가 그 정답을 찾아드리겠습니다."

            M "알겠어. 한번만 더 신뢰할게. 도와줘 내 AI"

            M "모든 경우의 수를 계산해서 내 사랑의 결실을 맺어줘!!"

            if harem == False and route == "kokone":
                jump scene_16_1_1
            elif harem == False and route == "nozomi":
                jump scene_16_1_2
            else:
                jump scene_16_1_3

        "도움을 받지 않는다":
            if harem == False and route == "kokone":
                jump scene_16_2_1
            elif harem == False and route == "nozomi":
                jump scene_16_2_2
            else:
                jump scene_16_2_3
            
