label aisuru_v2_start:
    $ v2_use_house = True
    while v2_schedule_pos < len(aisuru_calendar()):
        if v2_next()[0] == 38 and v2_festival_prep != "A":
            $ v2_schedule_pos += 1
            $ renpy.block_rollback()
        $ v2_sync_next()
        if v2_schedule_pos > 0:
            $ renpy.block_rollback()
            if hasattr(renpy, "stop_skipping"):
                $ renpy.stop_skipping()
            else:
                $ config.skipping = None
            call screen house
            $ renpy.block_rollback()
        $ day = v2_next()[0]
        $ renpy.block_rollback()
        $ last_story_day = day
        $ v2_event_labels = v2_next()[3]
        $ v2_event_cursor = 0
        $ save_name = "DAY %d  " % day + v2_next()[1]
        while v2_event_cursor < len(v2_event_labels):
            $ v2_event_label = v2_event_labels[v2_event_cursor]
            if v2_event_label.startswith("prepare:"):
                call v2_ai_prepare(v2_event_label.split(":")[1])
            elif v2_event_label != "v2_a11_12" or v2_festival_prep == "A":
                call expression v2_event_label
                if v2_event_label not in ("v2_intro", "v2_ai_talk"):
                    $ v2_index += 1
            $ v2_event_cursor += 1
        $ face = max(0, face - 20)
        $ renpy.block_rollback()
        $ condition = max(0, condition - 50)
        $ renpy.block_rollback()
        $ story += 1
        $ renpy.block_rollback()
        $ v2_schedule_pos += 1
        $ renpy.block_rollback()
        $ story_clear_fx()
        $ story_stop()
    call aisuru_ending_credits
    return
