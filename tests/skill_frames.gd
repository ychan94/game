extends SceneTree
## 스킬·합동 기술 움직임 확인용 프레임 띠 (테스트 아님). 도감 영상과 같은 전투를 돌려 프레임을 이어 붙인다.
##   godot --path . --script res://tests/skill_frames.gd -- <저장 폴더> [skill|combo|all] [역할 하나]
## 결과: <폴더>/skill_<역할>_<유약>.png, combo_<id>.png (한 줄에 프레임 여러 장)

const PD = preload("res://src/proto/data.gd")
var out_dir := ""


func _initialize() -> void:
	var args := OS.get_cmdline_user_args()
	out_dir = args[0] if args.size() > 0 else OS.get_user_data_dir()
	DirAccess.make_dir_recursive_absolute(out_dir)
	create_timer(900.0).timeout.connect(func(): print("시간 초과"); quit(1))
	_all.call_deferred(args[1] if args.size() > 1 else "all", args[2] if args.size() > 2 else "")


func _frames(n: int) -> void:
	for i in n:
		await physics_frame


func _grab() -> Image:
	await RenderingServer.frame_post_draw
	var img: Image = root.get_viewport().get_texture().get_image()
	# 전장 부분만 (1280×800 화면의 가운데 띠), 반으로 줄여 붙인다
	var r := Rect2i(0, 110, img.get_width(), 540) if img.get_width() >= 1280 else Rect2i(0, 55, img.get_width(), 270)
	var c := img.get_region(r)
	c.resize(c.get_width() / 2, c.get_height() / 2, Image.INTERPOLATE_BILINEAR)
	return c


func _strip(name: String, frames: Array) -> void:
	var w: int = frames[0].get_width()
	var h: int = frames[0].get_height()
	var cols := 4
	var rows: int = (frames.size() + cols - 1) / cols
	var sheet := Image.create(w * cols + (cols - 1) * 4, h * rows + (rows - 1) * 4, false, Image.FORMAT_RGBA8)
	sheet.fill(Color(0.1, 0.08, 0.12))
	for i in frames.size():
		sheet.blit_rect(frames[i], Rect2i(0, 0, w, h), Vector2i((i % cols) * (w + 4), (i / cols) * (h + 4)))
	sheet.save_png(out_dir.path_join(name + ".png"))
	print("saved ", name)


func _all(which: String, only: String) -> void:
	for c in root.get_children():
		c.queue_free()
	await _frames(1)
	var k: Node = load("res://src/game/kiln_scene.tscn").instantiate()
	root.add_child(k)
	await _frames(3)
	k.save_enabled = false
	k.state = "codex"
	k.codex_tab = "skill"
	if which in ["skill", "all"]:
		var i := 0
		for r in PD.SKILLS:
			if only != "" and r != only:
				continue
			var e: String = PD.ELEMENTS[i % 3]
			i += 1
			k.codex_role = r
			k._preview_start("skill", r, e, "")
			# 스킬은 preview t=20 에 쓴다 → 18 부터 3프레임마다 16장
			while k.preview["t"] < 18:
				await physics_frame
			var fr: Array = []
			for j in 16:
				fr.append(await _grab())
				await _frames(3)
			_strip("skill_%s_%s" % [r, e], fr)
			k.pv_close_now()
	if which == "battle":
		# 실제 밤 전투: 병사들이 걷고 때리는 모습 (몸 움직임 확인)
		var run = k.run
		for r in ["spear", "axe", "archer", "cavalry", "shield", "twin"]:
			run._add_soldier(r, PD.ELEMENTS[randi() % 3], "normal", 1, false)
		k.state = "battle"
		k.battle = run.start_night()
		while k.battle.frame < 330:
			await physics_frame
		var fr3: Array = []
		for j in 16:
			fr3.append(await _grab())
			await _frames(4)
		_strip("battle_motion", fr3)
	if which in ["combo", "all"]:
		k.codex_tab = "combo"
		for id in PD.COMBOS:
			if only != "" and id != only:
				continue
			k._preview_start("combo", "", "", id)
			while k.preview["t"] < 18:
				await physics_frame
			var fr2: Array = []
			for j in 24:
				fr2.append(await _grab())
				await _frames(6)
			_strip("combo_%s" % id, fr2)
			k.pv_close_now()
	quit()
