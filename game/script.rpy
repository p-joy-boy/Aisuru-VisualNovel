# 이 파일에 게임 스크립트를 입력합니다.

# image 문을 사용해 이미지를 정의합니다.
# image eileen happy = "eileen_happy.png"

# 게임에서 사용할 캐릭터를 정의합니다.

# 여기에서부터 게임이 시작합니다.
default kokone_point = 0
default nozomi_point = 0
default harem = False


label start:
    call screen aisuru_player_name
    $ player_surname, player_given_name = _return
    $ renpy.block_rollback()
    jump aisuru_v2_start

    return
    
    
