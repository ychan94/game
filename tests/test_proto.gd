extends "res://tests/suite.gd"
## 가마의 병사 기본 규칙 검사 (가마 확률·파편·전투·합동 기술·균형).

const PD = preload("res://src/proto/data.gd")
const Battle = preload("res://src/proto/battle.gd")
const Kiln = preload("res://src/proto/kiln.gd")


func _run(b) -> void:
	while not b.done and b.frame < 60 * 60:
		b.step()


func _army(battle, plan: Array) -> void:
	for a in plan:
		battle.add_ally(a[0], a[1], a[2], "test")


func test_kiln_safe_heat_never_cracks() -> bool:
	for h in range(0, PD.KILN_SAFE_HEAT + 1):
		check(PD.kiln_odds(h)["crack"] == 0.0, "불 %d 은 안 깨져야 한다" % h)
	for seed_value in 20:
		var k = Kiln.new(seed_value)
		for i in PD.KILN_SAFE_HEAT:
			k.heat_up()
		for r in k.open():
			check(not r["cracked"], "안전 구간에서 깨짐")
	return true


func test_kiln_odds_rise_with_heat() -> bool:
	var prev := PD.kiln_odds(0)
	for h in range(1, PD.KILN_MAX_HEAT + 1):
		var o := PD.kiln_odds(h)
		check(o["legend"] >= prev["legend"] and o["crack"] >= prev["crack"], "불을 올리면 요변·깨짐 둘 다 오른다")
		prev = o
	return true


func test_kiln_shards_guarantee_legend() -> bool:
	var k = Kiln.new(1)
	k.shards = PD.SHARDS_FOR_LEGEND
	var res: Array = k.open()
	check(res[0]["tier"] == "legend" and res[0]["lucky"], "파편 3개면 요변 확정")
	check(k.shards == 0, "파편을 쓴다")
	return true


func test_battle_same_seed_same_result() -> bool:
	var h: Array = []
	for k in 2:
		var b = Battle.new(7)
		_army(b, [["shield", "earth", "normal"], ["spear", "fire", "fine"], ["archer", "water", "normal"]])
		for i in 600:
			b.step()
		h.append(b.state_hash())
	check(h[0] == h[1], "같은 시드면 같은 결과")
	return true


## 합동 기술은 병사 조합으로: 고른 하나만, 필요한 병사가 모두 있을 때만 (2026-11-28)
func test_combo_needs_roles() -> bool:
	for case in [[["spear", "shield", "archer"], "tide", true], [["spear", "shield"], "tide", false], [["spear", "shield", "archer"], "", false],
			[["dragon", "jujak"], "guardians", true], [["dragon"], "guardians", false]]:
		var b = Battle.new(1)
		b.combo_id = case[1]
		for r in case[0]:
			b.add_ally(r, "fire", "normal", "t")
		var fired := ""
		b.cast_combo()
		for i in PD.SYNERGY_FIRST + 40:
			b.step()
			for e in b.events:
				if e["kind"] == "synergy":
					fired = e["combo"]
		check((fired == case[1]) == case[2] or (not case[2] and fired == ""), "%s + %s: 합동 기술 %s" % [str(case[0]), case[1], "나와야 함" if case[2] else "안 나와야 함"])
	check(PD.COMBOS.size() >= 8, "합동 기술 %d가지" % PD.COMBOS.size())
	return true


## 균형: 안전하게 구운 보통 군대도 대체로 지키고, 운 좋은 군대는 훨씬 시원하게 지킨다
func _avg(plan: Array, seeds := 6, night := 1) -> Dictionary:
	var wins := 0
	var hp := 0.0
	var t := 0.0
	for s in seeds:
		var b = Battle.new(100 + s, PD.wave_plan(night))
		_army(b, plan)
		_run(b)
		if b.result == "win":
			wins += 1
		hp += b.village_hp
		t += b.frame / 60.0
	return {"wins": wins, "hp": hp / seeds, "time": t / seeds}


## 2026-11-28 사용자 승인 ("테스트를 둘째 밤 기준으로"): 전투를 화면 가운데로 옮긴 뒤 첫 밤은 두 군대 모두 마을이 멀쩡해 차이가 안 난다.
## '안전한 군대도 지킨다'는 첫 밤, '운이 좋으면 확실히 낫다'는 둘째 밤(도깨비 +45%)에서 잰다
func test_balance_safe_vs_lucky_kiln() -> bool:
	var safe_army := [["shield", "earth", "normal"], ["spear", "fire", "normal"], ["spear", "water", "fine"],
		["archer", "fire", "normal"], ["archer", "water", "normal"]]
	var lucky_army := [["shield", "fire", "fine"], ["spear", "fire", "legend"], ["spear", "fire", "fine"],
		["archer", "fire", "legend"], ["archer", "water", "fine"]]
	var safe := _avg(safe_army)
	var safe2 := _avg(safe_army, 6, 2)
	var lucky2 := _avg(lucky_army, 6, 2)
	print("RESULT_JSON:" + JSON.stringify({"proto": "kiln", "safe": safe, "safe_n2": safe2, "lucky_n2": lucky2}))
	check(safe["wins"] >= 3, "안전한 군대도 첫 밤은 절반은 지켜야 (억울함 방지): %s" % [safe])
	check(lucky2["wins"] == 6 and lucky2["hp"] > safe2["hp"] + 20.0, "운 좋은 군대는 둘째 밤에 확실히 낫다: %s vs %s" % [lucky2, safe2])
	return true


## 2챕터부터 공략 요소: 적마다 약한 유약 ×1.5, 강한 유약 ×0.6 (2026-12-01)
func test_enemy_affinity() -> bool:
	for kind in PD.ENEMY_AFFINITY:
		var af: Dictionary = PD.ENEMY_AFFINITY[kind]
		var dmg := {}
		for el in ["water", "fire", "earth"]:
			var b = Battle.new(3)
			var e = b.add_enemy(kind, 100.0, {"hp": 100000.0, "armor": 0.0})
			b._hit_elem = el
			var before: float = e.hp
			b._hurt(e, 100.0, null, false)
			dmg[el] = before - e.hp
		var other: String = ["water", "fire", "earth"].filter(func(x): return x != af["weak"] and x != af["resist"])[0]
		check(dmg[af["weak"]] > dmg[other] * 1.4, "%s: 약한 유약이 더 아파야 한다" % kind)
		check(dmg[af["resist"]] < dmg[other] * 0.7, "%s: 강한 유약은 덜 아파야 한다" % kind)
	for c in range(2, PD.CHAPTERS.size() + 1):
		check(PD.chapter_affinity_text(c) != "", "챕터 %d 상성 안내" % c)
	return true


## 2026-12-01 "완전 다른 유닛이 나와야 해" · "원거리 … 체력을 올려주는 적 유닛 … 여러 유틸": 챕터마다 적이 겹치지 않고
## 원거리·돕는 적이 실제로 나오며, 중간 보스(정예)에도 원거리가 있다
func test_chapter_enemy_rosters() -> bool:
	var seen := {}
	for c in range(1, PD.CHAPTERS.size() + 1):
		var ks: Array = PD.chapter_enemies(c)
		for k in ks:
			check(PD.ENEMIES.has(k), "챕터 %d 적 %s 수치" % [c, k])
			check(not seen.has(k), "챕터 %d 의 %s 가 앞 챕터(%s)와 겹친다" % [c, k, seen.get(k, "")])
			seen[k] = c
			check(ResourceLoader.exists("res://assets/sprites/enemy/%s_sheet.png" % k), "%s 움직임 그림" % k)
		check(PD.ENEMIES[PD.CH_RANGED[c - 1]]["range"] >= 100.0, "챕터 %d 원거리 적" % c)
		var plan: Array = PD.wave_plan(4, true, c)
		for k2 in [PD.CH_BASE[c - 1], PD.CH_RANGED[c - 1], PD.CH_HEAVY[c - 1], PD.CH_SUPPORT[c - 1]]:
			check(plan.any(func(e): return e[1] == k2), "챕터 %d 넷째 밤에 %s 가 나온다" % [c, k2])
		if c >= 2:
			var boss: Array = PD.boss_plan(c, 0)
			var el: Array = boss.filter(func(e): return e[2].get("elite", false))
			check(el.any(func(e): return PD.ENEMIES[e[1]]["range"] >= 100.0), "챕터 %d 중간 보스에 원거리" % c)
			check(el.any(func(e): return e[1] == PD.CH_SUPPORT[c - 1]), "챕터 %d 중간 보스에 돕는 적" % c)
	return true


## 적 능력이 실제로 걸린다: 회복 · 보호막 · 북 · 느려짐 · 독 · 들이받기 기절 · 범위 · 자폭
func test_enemy_abilities() -> bool:
	var b = Battle.new(5)
	var hurt = b.add_enemy("wolf", 100.0, {"hp": 100.0})
	hurt.pos = Vector2(400, 100)
	hurt.hp = 30.0
	var h = b.add_enemy("tree_spirit", 100.0)
	h.pos = Vector2(430, 100)
	var t = b.add_enemy("turtle", 140.0)
	t.pos = Vector2(420, 120)
	var d = b.add_enemy("drum_goblin", 80.0)
	d.pos = Vector2(410, 80)
	for i in 120:
		for u in [hurt, h, t, d]:
			u.speed = 0.0
		b.step()
	check(hurt.hp > 30.0, "나무 정령이 다친 늑대를 고친다 (%.0f)" % hurt.hp)
	check(hurt.shield_hp > 0.0, "자라가 곁에 보호막")
	check(hurt.buff_t > 0 and hurt.aura_t > 0, "북 도깨비가 곁 도깨비 공격력·빠르기 ↑")
	# 맞은 병사에게 걸리는 것
	for pair in [["water_ghost", "slow"], ["toad", "poison"], ["fire_archer", "burn"], ["boar", "stun"], ["yeti", "splash"], ["bomber", "bomb"]]:
		var b2 = Battle.new(7)
		var a = b2.add_ally("spear", "water", "normal", "창", 3.0)
		var a2 = b2.add_ally("spear", "water", "normal", "창2", 3.0)
		a.pos = Vector2(300, 130)
		a2.pos = Vector2(300, 150)
		var e = b2.add_enemy(pair[0], 130.0)
		e.pos = Vector2(300.0 + e.range + a.radius + e.radius - 2.0, 130)
		var hp0: float = a2.hp
		b2._attack(e, a)
		match pair[1]:
			"slow":
				check(a.slow_t > 0, "물귀신: 병사 느려짐")
			"poison", "burn":
				check(a.dot_t > 0 and a.dot_dps > 0.0, "%s: 지속 피해" % pair[0])
			"stun":
				check(a.stun_t > 0 and not e.charge, "멧돼지 첫 들이받기: 기절")
			"splash":
				check(a2.hp < hp0, "설인: 곁 병사도 맞는다")
			"bomb":
				check(not e.alive and a2.hp < hp0, "불폭탄: 터지며 사라지고 곁 병사도 맞는다")
	return true


## 2026-12-01 "제자리에서 그냥 이펙트 모션만 나가고 아무 효과가 없는 것": 닿는 적이 없으면 스킬을 아껴 둔다
func test_skill_waits_for_target() -> bool:
	for role in ["spear", "axe", "twin", "slinger", "archer", "cheoyong", "cavalry"]:
		var b = Battle.new(9)
		var a = b.add_ally(role, "water", "normal", role, 2.0)
		a.pos = Vector2(120, 130)
		a.speed = 0.0
		if a.skills.is_empty():
			a.skills = [role]
			a.skill_t = [1]
		var e = b.add_enemy("goblin", 130.0, {"hp": 99999.0, "speed": 0.0})
		e.pos = Vector2(600, 20)   # 멀리 (화면 안)
		a.skill_t[0] = 1
		var cast := false
		for i in 30:
			b.step()
			cast = cast or b.events.any(func(ev): return ev["kind"] == "skill")
		check(not cast, "%s: 닿는 적이 없으면 스킬을 쓰지 않는다" % role)
		e.pos = a.pos + Vector2(30, 0)
		for i in 30:
			b.step()
			cast = cast or b.events.any(func(ev): return ev["kind"] == "skill" and not ev["targets"].is_empty())
		check(cast, "%s: 적이 닿으면 바로 쓰고 맞힌다" % role)
	return true
