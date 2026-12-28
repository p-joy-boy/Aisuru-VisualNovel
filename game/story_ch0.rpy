label v2_intro:
    $ story_bgm("memory")
    $ story_clear_fx()
    scene black
    "???" "{cps=27}여기야 여기~!{/cps}"
    "???" "{cps=27}빨리빨리와~{/cps}"
    M "{cps=27.5}빨리 갈게 지금 ㅂ..{/cps}"
    $ story_stop(fade=0.0)
    $ story_fx("alarm")
    "{cps=21}삐리리리리릭!{/cps}"
    $ story_bgm("daily")
    $ story_clear_fx()
    scene bg M_house_room
    with hpunch
    M "{cps=27.5}꿈이었나...{/cps}"
    AI "{cps=33.5}[aisuru_player_full_name()!q]님. 좋은 아침입니다.{/cps}"
    M "{cps=27.5}그래... 지금 몇 시지?{/cps}"
    AI "{cps=33.5}오전 7시 30분입니다.{/cps}"
    AI "{cps=33.5}8시까지 등교인데... 뭘 꾸물거리세요? 지금 일어나야 됩니다.{/cps}"
    M "{cps=27.5}알았어 알았어! 일어나면 되지...{/cps}"
    M "{cps=27.5}오늘 아침은 뭐야?{/cps}"
    with hpunch
    AI "{cps=33.5}아침 먹을 시간이 어딨습니까?{/cps}"
    AI "{cps=33.5}빨리 씻고 등교를 준비하십시오.{/cps}"
    M "{cps=27.5}끙...{/cps}"
    "{cps=21}아이가 없었다면 오늘도 지각했겠지.{/cps}"
    $ story_clear_fx()
    return
