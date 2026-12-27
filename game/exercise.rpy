# ======================================================================================================================================================
# ======================================================================================================================================================
# 운동 미니게임 설정
# ======================================================================================================================================================
# ======================================================================================================================================================

define exercise_min_speed = 4.0
define exercise_max_speed = 12.0

define exercise_initial_time = 13
define exercise_time_increase = 4
define exercise_max_time = 60

define exercise_base_cost = 30
define exercise_collision_cost = 20

define exercise_slow_ratio = 0.3
define exercise_hit_duration = 1.5

define exercise_loss_ratio = 0.35
define exercise_sprint_ratio = 1.5
define exercise_stamina_drain = 25.0
define exercise_stamina_recover = 18.0
define exercise_slide_height = 45
define exercise_slide_visual_height = 78
define exercise_air_clearance = 90
define exercise_air_height = 260
# 회차별 해금 및 장애물 간격 (최대 가속 속도 기준)
define exercise_sprint_unlock = 2
define exercise_slide_unlock = 3
define exercise_stamina_initial = 50
define exercise_stamina_growth = 10
define exercise_stamina_limit = 200
define exercise_obstacle_limit = 50
define exercise_fast_unlock = 7
define exercise_fast_ratio = 2.0

define exercise_pattern_gap_initial = 0.85
define exercise_pattern_gap_decrease = 0.035
define exercise_pattern_gap_min = 0.40
# 패턴 사이 여유 계수 및 고속 장애물 경고
define exercise_gap_multiplier = 1.3
define exercise_fast_warning_time = 1.5
define exercise_transition_min = 0.65

default exercise_session_number = 1

# 1m당 화면 이동 픽셀
define exercise_pixel_scale = 100.0

# 물리 설정
define exercise_gravity = 2400.0
define exercise_jump_power = 950.0
define exercise_tick = 0.016

# 화면 좌표
define exercise_ground_y = 850
define exercise_player_x = 300
define exercise_player_width = 80
define exercise_player_height = 120

default exercise_stamina = 50.0
default exercise_stamina_max = 50.0
default exercise_target_obstacles = 4
default exercise_passed_obstacles = 0
default exercise_sprinting = False
default exercise_sliding = False
default exercise_combo = 0
default exercise_best_combo = 0
default exercise_avoided = 0
default exercise_grade = "-"
default exercise_bonus = 0
default exercise_ready = False
default exercise_last_update = 0.0

# ======================================================================================================================================================
# ======================================================================================================================================================
# 운동 상태 변수
# ======================================================================================================================================================
# ======================================================================================================================================================

default exercise_count = 0
default last_exercise_day = 0

default exercise_speed = 0.0
default exercise_duration = 13
default exercise_elapsed = 0.0
default exercise_distance = 0.0

default exercise_collisions = 0
default exercise_hit_timer = 0.0

default exercise_jump_height = 0.0
default exercise_jump_velocity = 0.0

default exercise_obstacles = []
default exercise_spawn_distance = 0.0
default exercise_ground_offset = 0.0

default exercise_finished = False
default exercise_reward = 0
default exercise_cost = 0

# ======================================================================================================================================================
# ======================================================================================================================================================
# 운동 게임 로직
# ======================================================================================================================================================
# ======================================================================================================================================================

init python:
    import time
    import pygame
    renpy.music.register_channel("exercise_bgm", mixer="music", loop=True)
    for channel in ("jump", "slide", "sprint", "hit", "warning"):
        renpy.music.register_channel("exercise_" + channel, mixer="sfx", loop=False)

    def exercise_sound(name):
        clips = {
            "jump": ("audio/exercise/jump.wav", 0.65),
            "slide": ("audio/exercise/sliding.wav", 1.0),
            "sprint": ("audio/exercise/sprint.wav", 1.0),
            "hit": ("audio/exercise/hit.wav", 0.8),
            "warning": ("<to 1.15>audio/exercise/waring.mp3", 0.4),
        }
        filename, volume = clips[name]
        renpy.music.play(filename, channel="exercise_" + name, loop=False, relative_volume=volume, fadeout=0, fadein=0)

    def exercise_tutorial_kind():
        if exercise_session_number == 2:
            return "exercise_sprint"
        if exercise_session_number == 3:
            return "exercise_slide"
        return "exercise"

    def exercise_enter():
        start_exercise_audio()
        if exercise_session_number <= 3:
            check_tutorial(exercise_tutorial_kind())

    def start_exercise_audio():
        renpy.music.play("audio/exercise/Jet_Flight.mp3", channel="exercise_bgm", loop=True, fadein=0.3, relative_volume=0.30)

    def stop_exercise_audio():
        renpy.music.stop(channel="exercise_bgm", fadeout=0.35)
        for channel in ("jump", "slide", "sprint", "hit", "warning"):
            renpy.music.stop(channel="exercise_" + channel, fadeout=0.05)
    # 근육 성장 보너스
    def exercise_growth_bonus():
        return (exercise_count // 5) * 5

    # 운동하지 않았을 때 근육 감소량
    def calculate_exercise_loss():
        average_gain = 3.5 + exercise_growth_bonus()
        return round(average_gain * exercise_loss_ratio)

    def exercise_can_sprint():
        return exercise_session_number >= exercise_sprint_unlock

    def exercise_can_slide():
        return exercise_session_number >= exercise_slide_unlock

    def exercise_controls():
        controls = "SPACE : 점프"
        if exercise_can_sprint():
            controls += "    SHIFT : 가속"
        if exercise_can_slide():
            controls += "    ↓ : 슬라이딩"
        return controls

    def exercise_capacity():
        return min(exercise_stamina_limit, exercise_stamina_initial + max(0, exercise_session_number - exercise_sprint_unlock) * exercise_stamina_growth)

    def exercise_pattern_gap():
        return max(exercise_pattern_gap_min, exercise_pattern_gap_initial - (exercise_session_number - 1) * exercise_pattern_gap_decrease)

    def exercise_build_course():
        # 거리 기반 코스: 패턴 내부 간격 유지, 패턴 사이 간격은 회차별 감소.
        n = exercise_target_obstacles
        speed = exercise_speed * exercise_pixel_scale
        patterns = []
        remaining = n
        if exercise_session_number >= 6:
            chain = ("chain",) * renpy.random.randint(3, 4)
            patterns.append(chain)
            remaining -= len(chain)
        if exercise_session_number >= exercise_fast_unlock:
            patterns.append(("fast",))
            remaining -= 1
        while remaining:
            choices = [("ground",)] * 4
            if exercise_can_sprint():
                choices += [("long",)]
            if exercise_can_slide():
                choices += [("air",)] * 2
            if exercise_session_number >= 4:
                choices += [("long_air",)]
            if exercise_session_number >= 5 and remaining >= 2:
                choices += [("long_air", "ground")] * 2
            if exercise_session_number >= 6 and remaining >= 2:
                choices += [("chain",) * k for k in (3, 4) if remaining >= k] * 4
            if exercise_session_number >= exercise_fast_unlock:
                choices += [("fast",)] * 2
            if exercise_session_number >= 8 and remaining >= 3:
                choices += [("long", "air", "ground")]
            pattern = renpy.random.choice(choices)
            # 첫 가속/슬라이딩 회차에 새 기능을 반드시 경험.
            if not patterns and exercise_session_number == 2:
                pattern = ("long",)
            elif not patterns and exercise_session_number == 3:
                pattern = ("air",)
            patterns.append(pattern)
            remaining -= len(pattern)

        if exercise_session_number >= 6:
            renpy.random.shuffle(patterns)
        course = []
        x = exercise_player_x + exercise_player_width + speed * 1.65
        for pattern in patterns:
            for i, kind in enumerate(pattern):
                if kind == "long":
                    # 높이 50에서 점프의 유효 체공시간은 약 0.66초.
                    # 일반 속도에서는 불가능, 150% 가속에서는 여유 확보.
                    width, height = int(speed * 0.80 - exercise_player_width), 50
                elif kind == "long_air":
                    width, height = int(speed * 0.55), exercise_air_height
                elif kind == "air":
                    width, height = 95, exercise_air_height
                elif kind in ("chain", "fast"):
                    width, height = renpy.random.randint(45, 65), renpy.random.randint(65, 85)
                else:
                    width, height = renpy.random.randint(45, 85), renpy.random.randint(50, 85)
                bottom = exercise_ground_y - exercise_air_clearance if kind in ("air", "long_air") else exercise_ground_y
                course.append({"x": x, "width": width, "height": height,
                                "bottom": bottom, "kind": kind, "hit": False, "passed": False,
                                "speed_ratio": exercise_fast_ratio if kind == "fast" else 1.0})
                # 연속 점프는 일반 속도 기준 착지 여유, 가속 시 더 촉박.
                gap = 0.78 if i + 1 < len(pattern) else exercise_pattern_gap()
                if kind == "chain" and i + 1 < len(pattern):
                    gap = max(0.25, 0.92 - (width + exercise_player_width) / speed)
                if kind == "long":
                    gap = 0.95 if i + 1 < len(pattern) else max(0.65, exercise_pattern_gap())
                if kind == "long_air" and i + 1 < len(pattern):
                    gap = 0.30
                # 패턴 전환은 최대 가속 속도를 기준으로 확보.
                # 연속 점프 내부는 일반 속도에 맞춘 기존 의도 유지.
                if not (kind == "chain" and i + 1 < len(pattern)):
                    peak = speed * (exercise_sprint_ratio if exercise_can_sprint() else 1.0)
                    gap_distance = peak * max(exercise_transition_min, gap)
                else:
                    gap_distance = speed * gap
                if i + 1 == len(pattern):
                    gap_distance *= exercise_gap_multiplier
                x += width + exercise_player_width + gap_distance
        return course

    # 운동 시작
    def start_exercise():
        global exercise_session_number
        exercise_session_number = exercise_count + 1

        global exercise_speed
        global exercise_duration
        global exercise_elapsed
        global exercise_distance

        global exercise_collisions
        global exercise_hit_timer

        global exercise_jump_height
        global exercise_jump_velocity

        global exercise_obstacles
        global exercise_spawn_distance
        global exercise_ground_offset

        global exercise_finished
        global exercise_reward
        global exercise_cost

        global exercise_ready
        global exercise_last_update

        global exercise_stamina, exercise_sprinting, exercise_sliding
        global exercise_combo, exercise_best_combo, exercise_avoided
        global exercise_grade, exercise_bonus
        global exercise_stamina_max, exercise_target_obstacles, exercise_passed_obstacles
        exercise_passed_obstacles = 0
        exercise_stamina_max = exercise_capacity()
        exercise_stamina = float(exercise_stamina_max)
        exercise_target_obstacles = min(exercise_obstacle_limit, 4 + 2 * (exercise_session_number - 1))
        exercise_sprinting = exercise_sliding = False
        exercise_combo = exercise_best_combo = exercise_avoided = 0
        exercise_grade = "-"
        exercise_bonus = 0

        # 현재 근육량에 비례한 이동 속도
        exercise_speed = (exercise_min_speed + (exercise_max_speed - exercise_min_speed) * muscle / 100.0)
        # 코스 배치용 예상 시간 (종료 제한 아님)
        exercise_duration = min(exercise_max_time, exercise_initial_time + exercise_count * exercise_time_increase)

        exercise_elapsed = 0.0
        exercise_distance = 0.0

        exercise_collisions = 0
        exercise_hit_timer = 0.0

        exercise_jump_height = 0.0
        exercise_jump_velocity = 0.0

        exercise_obstacles = []
        exercise_spawn_distance = 0.0
        exercise_ground_offset = 0.0

        exercise_finished = False
        exercise_reward = 0
        exercise_cost = 0

        exercise_ready = False
        exercise_last_update = 0.0

        exercise_obstacles = exercise_build_course()
        
    # 점프
    def exercise_jump():
        global exercise_jump_velocity
        if exercise_finished or not exercise_ready:
            return
        if exercise_jump_height <= 0 and exercise_jump_velocity == 0 and not exercise_sliding:
            exercise_jump_velocity = exercise_jump_power
            exercise_sound("jump")

    # 충돌 판정
    def check_exercise_collision(obstacle):
        player_left = exercise_player_x
        player_right = player_left + exercise_player_width

        player_bottom = exercise_ground_y - exercise_jump_height
        player_top = player_bottom - (
            exercise_slide_height
            if exercise_sliding and exercise_jump_height <= 0
            else exercise_player_height
        )

        obstacle_left = obstacle["x"]
        obstacle_right = obstacle_left + obstacle["width"]
        obstacle_bottom = obstacle["bottom"]
        obstacle_top = obstacle_bottom - obstacle["height"]

        # 일반, 연속, 긴 장애물의 충돌 범위 보정
        if obstacle["kind"] in ("ground", "chain", "long"):
            player_left += 8
            player_right -= 8
            player_bottom -= 5
            obstacle_left += obstacle["width"] * 0.08
            obstacle_right -= obstacle["width"] * 0.08
            obstacle_top += obstacle["height"] * 0.12

        return (
            player_left < obstacle_right
            and player_right > obstacle_left
            and player_top < obstacle_bottom
            and player_bottom > obstacle_top
        )

    # 충돌 처리
    def exercise_collision():
        global exercise_collisions
        global exercise_hit_timer
        global exercise_combo
        exercise_combo = 0
        exercise_collisions += 1
        exercise_hit_timer = exercise_hit_duration
        exercise_sound("hit")

    # 매 프레임 게임 갱신
    def exercise_effective_cost():
        return max(0, exercise_base_cost - (15 if inventory_ion_day == day else 0)) + exercise_collisions * exercise_collision_cost

    def exercise_current_speed():
        if exercise_hit_timer > 0:
            return exercise_speed * exercise_slow_ratio
        return exercise_speed * (exercise_sprint_ratio if exercise_sprinting else 1.0)

    def update_exercise(dt, sprint=False, slide=False):
        global exercise_passed_obstacles
        global exercise_stamina, exercise_sprinting, exercise_sliding
        global exercise_combo, exercise_best_combo, exercise_avoided
        global exercise_elapsed
        global exercise_distance
        global exercise_hit_timer

        global exercise_jump_height
        global exercise_jump_velocity

        global exercise_obstacles
        global exercise_spawn_distance
        global exercise_ground_offset
        global exercise_last_update

        if exercise_finished or not exercise_ready:
            return
        if dt <= 0:
            return
        exercise_elapsed += dt

        # 충돌 후 회복 시간 감소
        exercise_hit_timer = max(0.0, exercise_hit_timer - dt)

        # 현재 이동 속도
        slide = slide and exercise_can_slide()
        sprint = sprint and exercise_can_sprint()
        was_sliding = exercise_sliding
        exercise_sliding = slide and exercise_jump_height <= 0 and exercise_jump_velocity == 0
        stamina_drain = exercise_stamina_drain * (0.75 if inventory_is_equipped("shoes") else 1.0)
        exercise_sprinting = sprint and not exercise_sliding and exercise_hit_timer <= 0 and exercise_stamina >= stamina_drain * dt
        if exercise_sliding and not was_sliding:
            exercise_sound("slide")
        if exercise_sprinting:
            exercise_stamina = max(0.0, exercise_stamina - stamina_drain * dt)
        elif not sprint:
            exercise_stamina = min(exercise_stamina_max, exercise_stamina + exercise_stamina_recover * dt)
        current_speed = exercise_current_speed()

        movement = (current_speed * exercise_pixel_scale * dt)
        exercise_distance += current_speed * dt
        # 점프 물리
        exercise_jump_velocity -= exercise_gravity * dt
        exercise_jump_height += (exercise_jump_velocity * dt)

        # 착지
        if exercise_jump_height <= 0:
            exercise_jump_height = 0.0
            exercise_jump_velocity = 0.0

        # 바닥 이동
        exercise_ground_offset = (exercise_ground_offset + movement) % 200

        # 장애물 이동
        previous = None
        for obstacle in exercise_obstacles:
            ratio = obstacle.get("speed_ratio", 1.0)
            next_x = obstacle["x"] - movement
            if ratio > 1.0 and obstacle["x"] < 1920 and not obstacle["passed"]:
                fast_x = obstacle["x"] - movement * ratio
                if previous is not None and not previous["passed"]:
                    # Do not overtake the preceding obstacle or erase its recovery window.
                    safe_x = previous["x"] + previous["width"] + exercise_player_width + exercise_speed * exercise_pixel_scale * exercise_sprint_ratio * 0.85
                    fast_x = max(fast_x, min(next_x, safe_x))
                next_x = fast_x
            obstacle["x"] = next_x
            if obstacle["kind"] == "fast" and not obstacle["passed"] and not obstacle.get("warned", False):
                peak = exercise_speed * exercise_pixel_scale * exercise_sprint_ratio * exercise_fast_ratio
                if next_x <= max(1920, exercise_player_x + exercise_player_width + peak * exercise_fast_warning_time) and next_x + obstacle["width"] > exercise_player_x:
                    obstacle["warned"] = True
                    exercise_sound("warning")
            previous = obstacle
            if not obstacle["hit"]:
                if check_exercise_collision(obstacle):
                    obstacle["hit"] = True
                    if exercise_hit_timer <= 0:
                        exercise_collision()
            if not obstacle["passed"] and obstacle["x"] + obstacle["width"] <= exercise_player_x:
                obstacle["passed"] = True
                exercise_passed_obstacles += 1
                if not obstacle["hit"]:
                    exercise_avoided += 1
                    exercise_combo += 1
                    exercise_best_combo = max(exercise_best_combo, exercise_combo)
        # 화면 밖 장애물 제거
        exercise_obstacles = [
            obstacle
            for obstacle in exercise_obstacles
            if obstacle["x"] + obstacle["width"] > 0
        ]
        # 운동 종료
        if exercise_passed_obstacles >= exercise_target_obstacles:
            return

    # 운동 종료 및 보상 지급
    def finish_exercise():
        global exercise_finished
        global exercise_count
        global last_exercise_day

        global exercise_reward
        global exercise_cost

        global muscle
        global condition
        global face

        global exercise_hit_timer

        if exercise_finished:
            return

        global exercise_grade, exercise_bonus, exercise_sprinting, exercise_sliding
        exercise_sprinting = exercise_sliding = False
        total = exercise_target_obstacles
        rate = exercise_avoided / float(max(1, total))
        exercise_grade = "S" if exercise_avoided == total and exercise_collisions == 0 else "A" if rate >= .8 else "B" if rate >= .5 else "C"
        exercise_bonus = {"S": 2, "A": 1, "B": 0, "C": 0}[exercise_grade]
        exercise_finished = True
        exercise_hit_timer = 0.0

        # 근육 증가량
        exercise_reward = (renpy.random.randint(3, 4) + exercise_growth_bonus() + exercise_bonus)
        # 피로도 소모량
        exercise_cost = exercise_effective_cost()
        if inventory_protein_day == day:
            exercise_reward *= 2

        exercise_reward = min(exercise_reward * (4 if v2_short else 1), max(0, 100 - muscle))
        muscle = min(100, muscle + exercise_reward)
        condition = max(0, condition - exercise_cost)
        face = max(0, face - (10 if v2_short else round(50 * 0.75) if inventory_is_equipped("sportswear") else 50))
        exercise_count += 1
        last_exercise_day = day
    
    def begin_exercise():
        global exercise_ready
        global exercise_last_update

        exercise_last_update = time.monotonic()
        exercise_ready = True

# ======================================================================================================================================================
# ======================================================================================================================================================
# 운동 미니게임 화면 로직
# ======================================================================================================================================================
# ======================================================================================================================================================

init python:
    class ExerciseDisplayable(renpy.Displayable):
        def __init__(self, **kwargs):
            super(ExerciseDisplayable, self).__init__(**kwargs)
            self.sprint_held = False
            self.sprint_sound_played = False
            self.slide_held = False
            self.last_st = None
            self.was_running = False
            self.accumulator = 0.0
            self.text_cache = {}
            self.rect_cache = {}
            self.image_cache = {}
            self.asset_sources = {}
            self.background_width = 3243

        def asset(self, name, w, h, flip=False):
            key = (name, int(w), int(h), flip)
            if key not in self.image_cache:
                if name not in self.asset_sources:
                    self.asset_sources[name] = Image("images/exercise/" + name + ".webp")
                source = self.asset_sources[name]
                if name.startswith("bg_"):
                    source = Transform(source, matrixcolor=SaturationMatrix(0.75) * BrightnessMatrix(-0.12), blur=2.0)
                self.image_cache[key] = Transform(source, xysize=(int(w), int(h)), xzoom=-1.0 if flip else 1.0)
            return self.image_cache[key]

        def picture(self, target, name, x, y, w, h, st, at, flip=False):
            d = self.asset(name, w, h, flip)
            target.blit(renpy.render(d, int(w), int(h), st, at), (int(x), int(y)))

        def arch(self, target, name, x, y, w, h, st, at):
            # Separate the upper panel and legs so the opening matches collision geometry.
            bounds = {"obstacle_air": (54, 42, 683, 694, 423), "obstacle_air_long": (68, 39, 1222, 690, 418)}
            l, t, rr, b, split = bounds[name]
            if name not in self.asset_sources:
                self.asset_sources[name] = Image("images/exercise/" + name + ".webp")
            for part, top, bottom, dy, dh in ((0, t, split, 0, h),
                    (1, split, b, h, exercise_air_clearance)):
                key = (name, part, int(w), int(dh), "arch")
                if key not in self.image_cache:
                    cropped = Transform(self.asset_sources[name], crop=(l, top, rr-l, bottom-top))
                    self.image_cache[key] = Transform(cropped, xysize=(int(w), int(dh)))
                d = self.image_cache[key]
                target.blit(renpy.render(d, int(w), int(dh), st, at), (int(x), int(y+dy)))

        def rect(self, target, color, x, y, w, h, st, at):
            w, h = int(w), int(h)
            if w <= 0 or h <= 0:
                return
            key = (color, w, h)
            # Only cache fixed-size elements; the time bar changes continuously.
            if color in ("#A8B5EF", "#E5B65B"):
                d = Solid(color, xysize=(w, h))
            else:
                d = self.rect_cache.get(key)
                if d is None:
                    d = Solid(color, xysize=(w, h))
                    self.rect_cache[key] = d
            target.blit(renpy.render(d, w, h, st, at), (int(x), int(y)))

        def text(self, target, slot, value, x, y, size, st, at, color="#F1F5FF", center=False):
            cached = self.text_cache.get(slot)
            key = (value, size, color)
            if cached is None or cached[0] != key:
                d = Text(value, size=size, color=color)
                self.text_cache[slot] = (key, d)
            else:
                d = cached[1]
            r = renpy.render(d, 1920, 1080, st, at)
            if center:
                x -= r.get_size()[0] / 2
            target.blit(r, (int(x), int(y)))

        def render(self, width, height, st, at):
            running = exercise_ready and not exercise_finished and not tutorial_active
            if running:
                if not self.was_running or self.last_st is None:
                    self.accumulator = 0.0
                else:
                    self.accumulator += max(0.0, min(st - self.last_st, 0.10))
                self.last_st = st
                # Small physics steps prevent missed collisions at high speeds.
                step = 1.0 / 120.0
                while self.accumulator >= step and exercise_passed_obstacles < exercise_target_obstacles:
                    update_exercise(step, self.sprint_held, self.slide_held)
                    if self.sprint_held and exercise_sprinting and not self.sprint_sound_played:
                        self.sprint_sound_played = True
                        exercise_sound("sprint")
                    self.accumulator -= step
                if exercise_passed_obstacles >= exercise_target_obstacles:
                    renpy.timeout(0)
                else:
                    renpy.redraw(self, 0)
            else:
                self.sprint_held = self.slide_held = False
                self.sprint_sound_played = False
                self.last_st = None
                self.accumulator = 0.0
            self.was_running = running

            r = renpy.Render(1920, 1080)
            def rect(color, x, y, w, h):
                self.rect(r, color, x, y, w, h, st, at)
            def txt(slot, value, x, y, size, color="#F1F5FF", center=False):
                self.text(r, slot, value, x, y, size, st, at, color, center)

            # Background: one location per workout, mirrored repeat avoids a hard seam.
            bg = ("bg_city", "bg_park", "bg_market")[(exercise_session_number - 1) % 3]
            bw = self.background_width
            scroll = exercise_distance * exercise_pixel_scale * 0.65
            tile = int(scroll // bw)
            offset = scroll % bw
            for j in range(2):
                self.picture(r, bg, j * bw - offset, 0, bw, 1080, st, at, (tile + j) % 2 == 1)

            # Obstacles are rendered before the runner, so arch posts stay behind him.
            for obstacle in exercise_obstacles:
                if obstacle["x"] > 1920:
                    continue
                kind = obstacle["kind"]
                name = {"ground":"obstacle_normal", "chain":"obstacle_normal", "long":"obstacle_long", "air":"obstacle_air", "long_air":"obstacle_air_long", "fast":"obstacle_fast"}[kind]
                h = obstacle["height"]
                ox = obstacle["x"]
                oy = obstacle["bottom"] - h
                ow = obstacle["width"]
                if kind in ("air", "long_air"):
                    self.arch(r, name, ox, oy, ow, h, st, at)
                else:
                    self.picture(r, name, ox, oy, ow, h, st, at)
                hint = {"fast": ("FAST", 100, "#12656F"),
                        "long": ("SHIFT + SPACE", 220, "#35415D"),
                        "air": ("↓ SLIDE", 140, "#35415D"),
                        "long_air": ("↓ SLIDE", 140, "#35415D")}.get(kind)
                if hint:
                    label, hw, color = hint
                    cx = ox + ow / 2
                    rect(color, cx-hw/2, oy-43, hw, 36)
                    txt("hint_"+kind, label, cx, oy-40, 23, "#FFFFFF", True)

            if exercise_finished or exercise_hit_timer <= 0 or int(exercise_hit_timer * 10) % 2 == 0:
                if not running:
                    pose = "player_idle"
                elif exercise_hit_timer > 0:
                    pose = "player_hit"
                elif exercise_sliding:
                    pose = "player_slide"
                elif exercise_jump_height > 0 or exercise_jump_velocity > 0:
                    pose = "player_jump"
                else:
                    pose = "player_run_%d" % (1 + int(exercise_distance * 1.5) % 6)
                ph = exercise_slide_visual_height if pose == "player_slide" else exercise_player_height
                if pose == "player_hit":
                    ph = exercise_player_height
                sizes = {'player_run_1': (165, 244), 'player_run_2': (155, 247), 'player_run_4': (164, 247), 'player_run_5': (156, 250), 'player_slide': (275, 160), 'player_hit': (190, 249), 'player_jump': (162, 242), 'player_run_3': (159, 246), 'player_run_6': (157, 248), 'player_idle': (155, 267)}
                sw, sh = sizes[pose]
                pw = max(1, int(ph * sw / float(sh)))
                px = exercise_player_x + (exercise_player_width - pw) / 2
                self.picture(r, pose, px, exercise_ground_y - exercise_jump_height - ph, pw, ph, st, at)

            # A brief, low-opacity hit flash, behind all HUD text.
            if running and exercise_hit_timer > exercise_hit_duration - 0.12:
                rect("#C8323230", 0, 0, 1920, 1080)
            rect("#232D43E8", 32, 30, 370, 174)
            txt("title", "러닝   %d회" % exercise_session_number, 52, 43, 32)
            txt("distance", "거리 %.1fm" % exercise_distance, 52, 89, 26)
            txt("speed", "속도 %.1fm/s" % exercise_current_speed(), 52, 125, 26)
            txt("hits", "충돌 %d회" % exercise_collisions, 52, 161, 24)
            remaining = max(0, exercise_target_obstacles - exercise_passed_obstacles)
            rect("#232D43E8", 1500, 30, 388, 146)
            txt("remaining", "남은 장애물  %d개" % remaining, 1520, 43, 29)
            rect("#121A2B", 1520, 87, 348, 14)
            rect("#A8B5EF", 1520, 87, 348 * remaining / max(1, exercise_target_obstacles), 14)
            txt("cost", "예상 피로도  -%d" % exercise_effective_cost(), 1520, 117, 25, "#F0B5CF")
            rect("#232D43E8", 32, 216, 370, 110 if exercise_can_sprint() else 46)
            if exercise_can_sprint():
                txt("stamina", "SPRINT  %d / %d" % (exercise_stamina, exercise_stamina_max), 52, 226, 24)
                rect("#121A2B", 52, 262, 330, 13)
                rect("#E5B65B", 52, 262, 330 * exercise_stamina / exercise_stamina_max, 13)
            txt("combo", "COMBO %d   BEST %d" % (exercise_combo, exercise_best_combo), 52, 286 if exercise_can_sprint() else 224, 24)
            if running:
                peak = exercise_speed * exercise_pixel_scale * exercise_sprint_ratio * exercise_fast_ratio
                if any(o["kind"] == "fast" and not o["passed"] and
                        1920 < o["x"] <= exercise_player_x + exercise_player_width + peak * exercise_fast_warning_time
                        for o in exercise_obstacles):
                    rect("#12656F", 1500, 190, 388, 56)
                    txt("fast_warning", "FAST 접근 주의!", 1694, 201, 28, "#FFFFFF", True)
                rect("#232D43E8", 510, 1008, 900, 52)
                txt("controls", exercise_controls(), 960, 1018, 28, "#FFFFFF", True)
                if exercise_hit_timer > 0:
                    rect("#A62D36F5", 700, 36, 520, 110)
                    txt("collision", "충돌!", 960, 43, 42, "#FFFFFF", True)
                    txt("collision_detail", "속도 감소  피로도 소모 +%d" % exercise_collision_cost, 960, 99, 25, "#FFFFFF", True)
            return r

        def event(self, ev, x, y, st):
            if exercise_ready and not exercise_finished and not tutorial_active:
                if ev.type == getattr(pygame, "WINDOWFOCUSLOST", -1) or (ev.type == getattr(pygame, "ACTIVEEVENT", -1) and not getattr(ev, "gain", 1)):
                    self.sprint_held = self.slide_held = False
                    self.sprint_sound_played = False
                if exercise_passed_obstacles >= exercise_target_obstacles:
                    finish_exercise()
                    renpy.restart_interaction()
                    raise renpy.IgnoreEvent()
                if ev.type in (pygame.KEYDOWN, pygame.KEYUP):
                    pressed = ev.type == pygame.KEYDOWN
                    if ev.key in (pygame.K_LSHIFT, pygame.K_RSHIFT):
                        self.sprint_held = pressed and exercise_can_sprint()
                        if not self.sprint_held:
                            self.sprint_sound_played = False
                        renpy.redraw(self, 0)
                        raise renpy.IgnoreEvent()
                    if ev.key == pygame.K_DOWN:
                        self.slide_held = pressed and exercise_can_slide()
                        renpy.redraw(self, 0)
                        raise renpy.IgnoreEvent()
                if ev.type == pygame.KEYDOWN and ev.key == pygame.K_SPACE:
                    exercise_jump()
                    renpy.redraw(self, 0)
                    raise renpy.IgnoreEvent()
            return None

        def per_interact(self):
            renpy.redraw(self, 0)

        def visit(self):
            return list(self.asset_sources.values())

# ======================================================================================================================================================
# ======================================================================================================================================================
# 운동 미니게임 화면
# ======================================================================================================================================================
# ======================================================================================================================================================

screen exercise():
    key "rollback" action NullAction()
    modal True
    zorder 50
    on "show" action Function(exercise_enter)
    on "hide" action Function(stop_exercise_audio)
    on "replaced" action Function(stop_exercise_audio)
    default runner = ExerciseDisplayable()
    add runner
    if not exercise_finished:
        textbutton "?":
            xpos 1810 ypos 260
            xysize (70,55)
            style "tutorial_button"
            action Function(open_tutorial, exercise_tutorial_kind())

    # 운동 시작 대기
    if not exercise_ready and not exercise_finished:
        add Solid("#00000055"):
            xysize (1920, 1080)
        frame:
            xalign 0.5
            yalign 0.5
            xysize (760, 470)
            background Solid("#35415DF5")
            padding (28, 25)
            vbox:
                spacing 25
                xfill True
                text "운동 준비":
                    xalign 0.5
                    size 48
                if exercise_session_number == exercise_sprint_unlock:
                    text "NEW SKILL — 가속 해금!":
                        xalign 0.5
                        size 34
                        color "#E5B65B"
                    text "SHIFT로 가속, 긴 바리케이드는 가속 점프!":
                        xalign 0.5
                        size 25
                elif exercise_session_number == exercise_slide_unlock:
                    text "NEW SKILL — 슬라이딩 해금!":
                        xalign 0.5
                        size 34
                        color "#E5B65B"
                    text "↓를 눌러 머리 위 바리케이드를 피하세요.":
                        xalign 0.5
                        size 25
                text exercise_controls():
                    xalign 0.5
                    size 28
                text "목표 장애물 : [exercise_target_obstacles]개":
                    xalign 0.5
                    size 28
                textbutton "운동 시작":
                    style "house_button"
                    xalign 0.5
                    action Function(begin_exercise)

    if exercise_finished:
        add Solid("#00000085"):
            xysize (1920, 1080)
        frame:
            xalign 0.5
            yalign 0.5
            xysize (700, 650)
            background Solid("#35415DF5")
            padding (40, 30)
            vbox:
                spacing 20
                xfill True
                text "운동 완료!":
                    xalign 0.5
                    size 48
                text "달린 거리 : [exercise_distance:.1f]m":
                    size 30
                text "충돌 횟수 : [exercise_collisions]회":
                    size 30
                text "등급 : [exercise_grade] / 최대 콤보 : [exercise_best_combo]":
                    size 30
                text "회피 성공 : [exercise_avoided]/[exercise_target_obstacles] / 성과 보너스 : +[exercise_bonus]":
                    size 26
                text "근육 증가 : +[exercise_reward]":
                    size 32
                    color "#A8E6B0"
                text "피로도 소모 : -[exercise_cost]":
                    size 32
                    color "#F0B5CF"
                text "현재 근육량 : [muscle] / 100":
                    size 28
                textbutton "집으로 돌아가기":
                    style "house_button"
                    xalign 0.5
                    action Hide("exercise")