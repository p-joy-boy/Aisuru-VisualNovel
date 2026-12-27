# Story audio: original pitch and duration, per-track gain.
init python:
    renpy.music.register_channel("story_sfx", mixer="sfx", loop=False)
    renpy.music.register_channel("story_rain", mixer="sfx", loop=True)
    renpy.music.register_channel("story_phone", mixer="sfx", loop=False)
    story_audio_gain = {'daily': 0.759, 'comedy': 0.543, 'warm': 0.881, 'activity': 0.407, 'date': 0.412, 'night': 0.285, 'tension': 0.376, 'sad': 0.146, 'happy': 0.251, 'horror': 0.452, 'memory': 0.646, 'romance': 0.245, 'anxiety': 0.385, 'reflection': 1, 'dependency': 1, 'alarm': 1, 'school_bell': 1, 'message': 1, 'phone': 1, 'rain': 0.861, 'applause': 0.794, 'splash': 1, 'jumpscare': 0.822, 'camera': 0.891, 'door': 0.871, 'heartbeat': 0.412, 'fireworks': 0.794, 'bumpercar': 0.40}

    def story_bgm(key, fade=1.0):
        path = "audio/story/bgm/" + key + ".mp3"
        if renpy.music.get_playing(channel="music") != path:
            renpy.music.play(path, channel="music", loop=True, fadeout=fade, fadein=fade, relative_volume=story_audio_gain[key])

    def story_fx(key, channel="story_sfx", loop=False):
        renpy.music.play("audio/story/sfx/" + key + ".mp3", channel=channel, loop=loop, relative_volume=story_audio_gain[key])

    def story_stop(channel="music", fade=0.8):
        renpy.music.stop(channel=channel, fadeout=fade)

    def story_clear_fx(keep_rain=False):
        for channel in ("story_sfx", "story_phone", "story_rain"):
            if keep_rain and channel == "story_rain":
                continue
            renpy.music.stop(channel=channel, fadeout=0.0)
