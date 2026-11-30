extends SceneTree
## 첫 1분 시험 (테스트 아님): 처음 하는 사람처럼 버튼을 눌러 가며 첫 판을 한다.
##   godot --path . --script res://tests/first_minute.gd -- <저장 폴더>
## 사람 속도: 글을 읽는 안내는 3.5초, 버튼 사이 0.9초, 가마 두드리기 0.45초
## 5초마다 화면을 찍고, 무엇이 언제 일어났는지 timeline.txt 에 적는다.

var out_dir := ""
var k
var f := 0
var wait := 0
var log_lines: Array = []
var last_state := ""
var battle_start := -1
var heat_n := 0
var shots := 0
var seen_first := {}


func _initialize() -> void:
	out_dir = OS.get_cmdline_user_args()[0] if OS.get_cmdline_user_args().size() > 0 else "user://fm"
	DirAccess.make_dir_recursive_absolute(out_dir)
	k = load("res://src/game/kiln_scene.tscn").instantiate()
	root.add_child(k)
	await process_frame
	# 처음 하는 사람: 저장·이름·안내 모두 없는 상태
	k.save_enabled = false
	k.meta.lord_name = ""
	k.meta.lord_exp = 0
	k.meta.prologue_done = false
	k.tut_seen = {}
	k.tutorial_enabled = true
	k.state = "title"
	_run()


func note(s: String) -> void:
	var line := "%5.1f초  %s" % [f / 60.0, s]
	log_lines.append(line)
	print(line)


func click_id(id: String) -> bool:
	for b in k.buttons:
		if b["id"] == id:
			click_at(b["rect"].get_center())
			return true
	return false


func click_at(p: Vector2) -> void:
	var wp: Vector2 = p * 2.0
	Input.warp_mouse(wp)
	await process_frame
	await process_frame
	var e := InputEventMouseButton.new()
	e.button_index = MOUSE_BUTTON_LEFT
	e.pressed = true
	e.position = wp
	Input.parse_input_event(e)
	await physics_frame
	await physics_frame
	var r := InputEventMouseButton.new()
	r.button_index = MOUSE_BUTTON_LEFT
	r.pressed = false
	r.position = wp
	Input.parse_input_event(r)


func snap(name: String) -> void:
	await RenderingServer.frame_post_draw
	var img: Image = root.get_viewport().get_texture().get_image()
	img.save_png(out_dir.path_join("%02d_%s.png" % [shots, name]))
	shots += 1


func _run() -> void:
	while f < 60 * 150:
		await physics_frame
		f += 1
		var st: String = k.state
		if st != last_state:
			note("화면: %s" % st)
			last_state = st
			if not seen_first.has(st):
				seen_first[st] = f
				await snap("first_" + st)
		if f % 300 == 0:
			await snap("t%03d" % (f / 60))
		if k.state in ["battle", "prologue"] and k.battle != null and not seen_first.has("hit_" + k.state):
			for e in k.battle.events:
				if e["kind"] == "hit":
					seen_first["hit_" + k.state] = f
					note("첫 맞붙음 (%s)" % k.state)
					break
		if battle_start > 0 and f - battle_start > 60 * 30:
			break
		if wait > 0:
			wait -= 1
			continue
		match st:
			"title":
				if click_id("start"):
					note("누름: 게임 시작")
					wait = 54
			"naming":
				k.name_edit.text = "첫손님"
				if click_id("nm_ok"):
					note("이름 짓기 (타자 6초 걸린다고 침)")
					f += 360   # 이름을 치는 시간
					wait = 30
			"prep":
				if k.tut_now != "":
					note("안내 읽기: %s" % k.TUT[k.tut_now][0])
					wait = 210
					await _wait_then_click("tut_ok")
				elif k.run.army.is_empty() and k.run.queue.is_empty():
					if click_id("go_gacha"):
						note("누름: 가마 뽑기")
						wait = 54
				elif not k.run.queue.is_empty():
					if click_id("fire_go"):
						note("누름: 가마에 불 지피기")
						wait = 54
				elif k.run.can_start_night():
					if click_id("night_go"):
						note("누름: 밤 시작 (배치로)")
						wait = 54
			"gacha":
				if k.run.queue.is_empty() and k.run.army.is_empty():
					if click_id("drawall"):
						note("누름: 전부 뽑기 (흙 %d개)" % k.run.queue.size())
						wait = 90
				elif not k.run.queue.is_empty():
					if click_id("fire_go"):
						note("누름: 가마에 넣고 불 지피기 (%d개)" % k.run.queue.size())
						wait = 54
				else:
					if click_id("lobby"):
						note("누름: 로비로")
						wait = 54
			"fire":
				if heat_n < 3:
					if click_id("heat"):
						heat_n += 1
						note("누름: 불 세게 (%d)" % k.kiln.heat)
						wait = 40
				elif click_id("open"):
					note("누름: 가마 열기")
					wait = 30
			"reveal":
				if not k.gfx.is_empty():
					click_at(Vector2(320, 200))
					wait = 27
				elif k.reveal_shown >= k.kiln.results.size():
					if click_id("fight"):
						note("공개 끝 → 누름 (병사 %d명)" % k.run.army.size())
						wait = 54
			"deploy":
				if click_id("go"):
					note("누름: 전투 시작")
					battle_start = f
					wait = 30
			"battle":
				if k.battle != null and k.battle.pending != "":
					k._pending_input()
				elif k.battle != null and k.battle.ember_ready() and not seen_first.has("ember"):
					seen_first["ember"] = f
					note("가마 불씨 가득 → 도깨비가 몰린 곳을 누름")
					click_at(k.battle.ember_best_spot() + k.FIELD_OFFSET)
					wait = 30
			"prologue":
				if k.battle != null and k.battle.stats["synergies"] > 0 and not seen_first.has("pro_combo"):
					seen_first["pro_combo"] = f
					note("맛보기 전투: 합동 기술 터짐 (처치 %d)" % k.battle.stats["kills"])
	note("끝 — 전투 %.1f초 지켜봄, 처치 %d" % [(f - battle_start) / 60.0 if battle_start > 0 else 0.0, k.battle.stats["kills"] if k.battle != null else 0])
	var fa := FileAccess.open(out_dir.path_join("timeline.txt"), FileAccess.WRITE)
	fa.store_string("\n".join(log_lines))
	quit()


func _wait_then_click(id: String) -> void:
	for i in 210:
		await physics_frame
		f += 1
	click_id(id)
	note("누름: %s" % id)
	wait = 30
