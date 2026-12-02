extends RefCounted
## 1분 시험판 공용 전투. 왼쪽 마을을 오른쪽에서 오는 도깨비 떼로부터 지킨다.
## 아군은 알아서 싸운다 (손놀림 없음). 화면과 무관하게 돌아간다.

const D = preload("res://src/proto/data.gd")

const FIELD := Rect2(0, 0, 640, 260)
const VILLAGE_X: float = D.VILLAGE_LINE


class U:
	var id := 0
	var team := "ally"
	var kind := ""        # 아군: 역할(spear/archer/shield), 적: 종류(goblin/imp/brute)
	var element := ""
	var tier := "normal"
	var name := ""
	var pos := Vector2.ZERO
	var home := Vector2.ZERO
	var hp := 10.0
	var max_hp := 10.0
	var atk := 1.0
	var range := 20.0
	var speed := 0.0
	var cd_max := 60
	var cd := 0
	var radius := 9.0
	var village_dmg := 0.0
	var slow_t := 0
	var elite := false               # 중간 보스(정예): 크게, 금빛 테
	var burn_t := 0
	var stun_t := 0
	var special_t := 0
	var heal := 0.0
	var regen := 0.0         # 장비(약 호리병): 초당 최대 체력의 몇 할을 회복
	var armor := 0.0         # 적: 한 대마다 이만큼 피해를 깎는다
	var sneak := false       # 적: 아군을 피해 마을로 파고든다
	var charger := false     # 적: 첫 밤 돌격 덩치 (병사는 쫓지 않고, 가마 불씨에 크게 맞는다)
	var boss_dmg := 0.0      # 아군: 대장에게 주는 피해 +
	var star := 1            # 아군: 별 (화면 표시)
	var heavy := false       # 적: 밀리지 않는다 (대장·거인·원귀)
	var summon_kind := ""    # 적 대장: 부하를 부른다
	var summon_every := 0
	var summon_t := 0
	var bskills: Array = []       # 최종 보스 스킬 (D.BOSS_SKILLS 이름)
	var bskill_t: Array = []
	var grow := 1.0
	var base_atk := 0.0
	var base_hp := 0.0
	# 스킬 (병사: 제 스킬 + 전직으로 흡수한 스킬)
	var skills: Array = []        # 역할 이름들
	var skill_t: Array = []
	var skill_lv := 0
	var skill_pow := 1.0          # 비급서 등
	var cdr := 0.0                # 스킬 재사용 단축
	# 잠깐 걸리는 효과
	var guard_t := 0              # 방패 벽: 받는 피해 -40%
	var buff_t := 0               # 진군의 북: 공격력 ↑
	var buff_val := 0.0
	var haste_t := 0              # 진군의 북 ★5: 공격 속도 ↑
	var taunt_t := 0              # 방패 벽 ★5: 적을 끌어당김
	var shield_hp := 0.0          # 보호막 (먼저 깎인다)
	# 목표 붙잡기 (앞뒤로 오가지 않게)
	var tgt = null
	var idle_t := 0
	var fixed_home := false       # 사용자가 직접 배치한 자리
	var move_t := 0               # 전투 중 이동 명령: 걷는 동안은 싸우지 않는다
	var hit_flash := 0
	var alive := true
	# 챕터 적 능력 (2026-12-01 D.ENEMIES 의 proj·on_hit·heal·shield·aura·splash·charge·bomb)
	var proj := ""                # 투사체 모양 (화면)
	var on_hit := ""              # 맞은 병사에게: slow / poison / burn
	var ab_heal: Dictionary = {}
	var ab_shield: Dictionary = {}
	var ab_aura: Dictionary = {}
	var heal_t := 0
	var shield_t := 0
	var splash := 0.0
	var charge := false           # 아직 첫 들이받기를 안 했다
	var bomb: Dictionary = {}
	var weak := ""                # 유약 상성
	var resist := ""
	var aura_t := 0               # 북·곡소리를 받는 중: 걸음 빠르게
	var aura_spd := 0.0
	var dot_t := 0                # 적이 건 지속 피해 (독·불화살) — 병사에게
	var dot_dps := 0.0


var rng := RandomNumberGenerator.new()
var frame := 0
var units: Array = []
var events: Array = []
var village_hp := D.VILLAGE_HP
var spawn_queue: Array = []
var synergy_t := {}             # 합동 기술 남은 시간 {combo_id: 프레임}
var combo_id := ""               # 고른 합동 기술 (D.COMBOS), 없으면 ""
var no_rout := false             # 시험용: 아군이 없어도 전투를 끝내지 않는다
var night_loss := 0.0             # 이번 밤 마을이 잃은 체력 (상한 ROUT_CAP)
var had_allies := false           # 아군이 한 번이라도 있었나 (아군 없는 시험 전투는 약탈로 끝내지 않는다)
## 전투를 멈추고 고르기를 기다린다: "reinforce" 원군 / "draft" 전술 뽑기 (화면·봇이 고른 뒤 resume)
var pending := ""
var reinforce_ok := false         # 이 밤 원군을 부를 수 있나 (챕터 3부터, 대기실에 병사가 있을 때)
var reinforced := false
var draft_every := 0              # 전술 뽑기: 처치 이만큼마다 (0 이면 없음)
var draft_next := 0
var boss_stage := false           # 최종 보스 밤: 전술 뽑기는 보스 체력 50% 에서 한 번
var boss_draft_done := false
var combo_pow_mul := 1.0          # 전술 강화: 합동 기술 피해 배율
var combo_heal := 0.0             # 전술 강화: 합동 기술 때 모든 아군 회복
var combo_cd_mul := 1.0          # (예전) 합동 기술 재사용 배율 — 2026-12-01 부터 쓰지 않음
var combo_first_cut := 0         # (예전) 첫 발동 앞당김 — 2026-12-01 부터 쓰지 않음
## 합동 기술 (2026-12-01 "1판에 2번만 사용 가능 … 플레이어가 원할 때 사용"): 한 밤에 combo_left 번, 쓰겠다고 할 때만
var combo_left: int = D.COMBO_USES
var combo_cast := false
var combo_auto := -1             # 이 프레임이 되면 저절로 쓴다 (맛보기 전투·도감 영상용, -1 이면 안 씀)
var done := false
var result := ""
var stats := {"kills": 0, "specials": 0, "synergies": 0, "damage": 0.0}
var _next_id := 1
var synergy_power: float = D.SYNERGY_POWER
var waves: Array = []           # 지나가는 합동 기술 파도 [{element, x, power}]
var village_guard := 0.0       # 전술 강화: 마을이 받는 피해 감소
var boss_casts: Array = []      # 최종 보스 스킬 예고 [{id, unit, t, warn, pos: [Vector2..], radius}] — 화면이 경고 원을 그린다
var _hit_tag := ""               # 화면용: 지금 피해가 스킬("skill")·합동 기술("combo")에서 왔나
var _hit_elem := ""
var _kb_pending := {}
## 가마 불씨 (2026-12-01 "D"): 도깨비를 잡을 때마다 차고, 가득 차면 누른 자리에 불덩이 (떨어지는 데 EMBER_FALL 프레임)
var ember := 0
var ember_need: int = D.EMBER_NEED
var ember_power: float = D.EMBER_BASE
var ember_drops: Array = []       # 떨어지는 중 [{pos, t}]             # 이번 스킬·합동 기술에 맞은 적 (끝난 뒤 한 번 밀어낸다)
var _summons: Array = []        # 이번 프레임에 대장이 부른 부하 [[종류, 자리, 능력치]]


func _init(seed_value: int, plan: Array = []) -> void:
	rng.seed = seed_value
	spawn_queue = (plan if not plan.is_empty() else D.wave_plan()).duplicate(true)


# ---------------- 만들기 ----------------
## mods: 장비·상점·진영·전직 배율 {atk, hp, haste, regen, shield, cdr, skill, skills(추가 스킬), star}
## home: 사용자가 배치한 자리 (없으면 대열에 맞춰 자동)
func add_ally(role: String, element: String, tier: String, name: String, stat_mul := 1.0, mods := {}, home := Vector2.INF) -> U:
	had_allies = true
	var s: Dictionary = D.ROLE_STATS[role]
	var u := U.new()
	u.id = _next_id
	_next_id += 1
	u.team = "ally"
	u.kind = role
	u.element = element
	u.tier = tier
	u.name = name
	var m: float = D.TIER_MUL[tier] * stat_mul
	u.max_hp = s["hp"] * m * (1.0 + mods.get("hp", 0.0))
	u.hp = u.max_hp
	u.atk = s["atk"] * m * (1.0 + mods.get("atk", 0.0))
	u.regen = mods.get("regen", 0.0)
	u.boss_dmg = mods.get("boss_dmg", 0.0)
	u.heal = D.HEAL_AMOUNT * (1.0 + (m - 1.0) * D.HEAL_SCALE) if role == "healer" else 0.0
	u.range = s["range"] * (1.0 + mods.get("range", 0.0))
	u.cd_max = maxi(6, roundi(s["cd"] / (1.0 + mods.get("haste", 0.0))))
	u.speed = s["speed"]
	u.radius = 9.0 + (3.0 if tier == "legend" else 0.0) 
	u.base_atk = u.atk
	u.base_hp = u.max_hp
	u.special_t = D.SPECIAL_EVERY / 2
	u.shield_hp = u.max_hp * mods.get("shield", 0.0)
	# 고유 스킬은 가마의 병사(챕터 한 판)에만: kiln_run 이 별(star)을 넘겨줄 때. 1분 시험판·둥지 괴수는 스킬 없음
	u.skills = ([role] + mods.get("skills", [])) if mods.has("star") and D.SKILLS.has(role) else []
	u.skill_lv = D.skill_level(mods.get("star", 1))
	u.star = mods.get("star", 1)
	u.skill_pow = 1.0 + mods.get("skill", 0.0)
	u.cdr = clampf(mods.get("cdr", 0.0), 0.0, 0.6)
	for r in u.skills:
		# 같은 병사끼리 첫 스킬이 겹치지 않게 id 로 어긋나게 (난수를 쓰지 않아 같은 시드 = 같은 결과)
		var spread: float = (float((u.id * 37 + u.skills.find(r) * 11) % 21) / 10.0 - 1.0) * D.SKILL_FIRST_SPREAD
		u.skill_t.append(maxi(1, roundi(D.SKILLS[r]["cd"] * (D.SKILL_FIRST + spread) * (1.0 - u.cdr))))
	units.append(u)
	if home != Vector2.INF:
		u.home = home
		u.pos = home
		u.fixed_home = true
	_arrange()
	return u


static func default_line() -> Dictionary:
	return {"shield": "front", "cavalry": "front", "haetae": "front", "hyeonmu": "front", "baekho": "front",
		"spear": "mid", "axe": "mid", "twin": "mid", "general": "mid", "cheoyong": "mid",
		"archer": "back", "slinger": "back", "sniper": "back",
		"healer": "rear", "cannon": "rear", "dragon": "rear", "jujak": "rear"}


## 병사를 둘 수 있는 곳: 마을 담장 앞부터 전장 끝까지 어디든 (사용자: "모든 맵에 자유롭게")
## 아군이 나갈 수 있는 오른쪽 끝: 적이 나오는 화면 끝까지 쫓아가 전투가 화면 밖으로 밀리지 않게
## 싸움터를 화면 가운데로 (2026-11-28 "거의 끝에서만 전투가 일어나니까 ... 적들이 조금 더 화면에 나올때부터 공격이 가능하도록")
## 아군은 화면 70% 선까지만 나가고, 적은 그 선 근처까지 걸어 들어와야 공격한다. 원거리 아군은 화면에 보이는 적만 쏜다
const ALLY_MAX_X: float = FIELD.size.x * 0.7
const ENEMY_ATTACK_X: float = ALLY_MAX_X + 24.0
const VISIBLE_X: float = FIELD.size.x - 24.0
const DEPLOY := Rect2(VILLAGE_X + 12.0, 12.0, ALLY_MAX_X - VILLAGE_X - 12.0, FIELD.size.y - 24.0)


## 아군 대열: 방패 앞, 창 가운데, 궁수 뒤 (직접 배치한 병사는 그대로)
func _arrange() -> void:
	var line_of := default_line()
	var col := {"front": VILLAGE_X + 160.0, "mid": VILLAGE_X + 118.0, "back": VILLAGE_X + 62.0, "rear": VILLAGE_X + 26.0}
	var by_line := {"front": [], "mid": [], "back": [], "rear": []}
	for u in units:
		if u.team == "ally" and not u.fixed_home:
			by_line[line_of.get(u.kind, "mid")].append(u)
	for line in by_line:
		var list: Array = by_line[line]
		for i in list.size():
			var y := FIELD.size.y * (i + 1) / (list.size() + 1)
			list[i].home = Vector2(col[line] + (8.0 if i % 2 == 1 else 0.0), y)
			list[i].pos = list[i].home


func add_enemy(kind: String, y: float, stat_override := {}) -> U:
	var s: Dictionary = D.ENEMIES.get(kind, {}).duplicate()
	s.merge(stat_override, true)
	var u := U.new()
	u.id = _next_id
	_next_id += 1
	u.team = "enemy"
	u.kind = kind
	u.name = s.get("name", kind)
	u.element = s.get("element", "")
	u.max_hp = s["hp"]
	u.hp = u.max_hp
	u.atk = s["atk"]
	u.range = s["range"]
	u.cd_max = s["cd"]
	u.speed = s["speed"]
	u.radius = s.get("radius", 9.0)
	u.village_dmg = s.get("village", 8.0)
	u.armor = s.get("armor", 0.0)
	u.heavy = s.get("heavy", false)
	u.sneak = s.get("sneak", false)
	u.charger = s.get("charger", false)
	u.elite = s.get("elite", false)
	u.proj = s.get("proj", "")
	u.on_hit = s.get("on_hit", "")
	u.ab_heal = s.get("heal", {})
	u.ab_shield = s.get("shield", {})
	u.ab_aura = s.get("aura", {})
	u.heal_t = u.ab_heal.get("every", 0) / 2
	u.shield_t = 60
	u.splash = s.get("splash", 0.0)
	u.charge = s.get("charge", false)
	u.bomb = s.get("bomb", {})
	var af: Dictionary = D.affinity(kind)
	u.weak = af.get("weak", "")
	u.resist = af.get("resist", "")
	if s.has("name"):
		u.name = s["name"]
	if u.elite:
		u.radius *= 1.25
	if s.get("final", false):
		u.name = "최종 보스 · " + u.name
	if u.sneak:
		u.speed *= D.SNEAK_SPEED
	for sk in s.get("boss_skills", []):
		u.bskills.append(sk)
		u.bskill_t.append(D.BOSS_SKILLS[sk]["first"])
	if s.has("summon"):
		u.summon_kind = s["summon"][0]
		u.summon_every = s["summon"][1]
		u.summon_t = u.summon_every
	u.pos = Vector2(FIELD.size.x + 10.0, y)
	units.append(u)
	return u


# ---------------- 한 프레임 ----------------
func step() -> void:
	if done or pending != "":
		return
	events.clear()
	while not spawn_queue.is_empty() and spawn_queue[0][0] <= frame:
		var e: Array = spawn_queue.pop_front()
		add_enemy(e[1], rng.randf_range(30.0, FIELD.size.y - 30.0), e[2] if e.size() > 2 else {})
	_synergy()
	_move_waves()
	_tick_boss_casts()
	_tick_embers()
	for u in units:
		if u.alive:
			_act(u)
	for e2 in _summons:
		var m = add_enemy(e2[0], clampf(e2[1].y + rng.randf_range(-40.0, 40.0), 20.0, FIELD.size.y - 20.0), e2[2])
		m.pos.x = e2[1].x + 20.0
		events.append({"kind": "summon", "pos": m.pos, "unit": m.id, "who": m.kind})
	_summons.clear()
	_spread_enemies()
	_spread_allies()
	var keep: Array = []
	for u in units:
		if u.alive:
			keep.append(u)
	units = keep
	if village_hp <= 0.0:
		village_hp = 0.0
		done = true
		result = "lose"
	elif spawn_queue.is_empty() and _count("enemy") == 0:
		done = true
		result = "win"
	elif had_allies and _count("ally") == 0 and not no_rout and reinforce_ok and not reinforced:
		# 원군: 전투를 멈추고 대기실 병사를 고르게 한다 (한 밤에 한 번)
		reinforced = true
		pending = "reinforce"
		events.append({"kind": "reinforce_call"})
	elif had_allies and _count("ally") == 0 and not no_rout:
		# 아군 전멸: 남은 도깨비(+ 아직 안 온 도깨비)가 약탈하고 물러간다. 한 밤 약탈은 상한까지
		var loot := 0.0
		for u in units:
			if u.alive and u.team == "enemy":
				loot += u.village_dmg
		for e in spawn_queue:
			loot += D.ENEMIES[e[1]].get("village", 8.0)
		var lost: float = minf(loot, maxf(0.0, D.VILLAGE_HP * D.ROUT_CAP - night_loss))
		night_loss += lost
		village_hp -= lost
		events.append({"kind": "rout", "amount": lost})
		done = true
		result = "lose" if village_hp <= 0.0 else "hold"
		village_hp = maxf(0.0, village_hp)
	# 전술 뽑기: 처치 50마다 (최종 보스 밤은 보스 체력 50% 에서 한 번)
	if not done and draft_every > 0:
		if boss_stage:
			if not boss_draft_done:
				for u in units:
					if u.alive and u.team == "enemy" and u.kind in D.BOSSES and u.hp <= u.max_hp * 0.5:
						boss_draft_done = true
						pending = "draft"
		elif stats["kills"] >= draft_next:
			draft_next += draft_every
			pending = "draft"
	frame += 1


## 최종 보스 스킬: 재사용이 차면 예고(경고 원)를 띄우고, warn 프레임 뒤에 터진다
func _tick_boss_skills(u: U) -> void:
	for i in u.bskills.size():
		u.bskill_t[i] -= 1
		if u.bskill_t[i] > 0:
			continue
		var id: String = u.bskills[i]
		var sk: Dictionary = D.BOSS_SKILLS[id]
		u.bskill_t[i] = sk["cd"]
		var spots: Array = []
		match id:
			"slam":
				spots = [u.pos]
			"rain":
				var allies: Array = units.filter(func(o): return o.alive and o.team == "ally")
				for k in mini(sk["count"], allies.size()):
					spots.append(allies[rng.randi() % allies.size()].pos)
				if spots.is_empty():
					u.bskill_t[i] = 30
					continue
			"roar":
				spots = [u.pos]
		boss_casts.append({"id": id, "unit": u, "t": sk["warn"], "warn": sk["warn"], "pos": spots, "radius": sk.get("radius", 40.0)})
		events.append({"kind": "boss_warn", "id": id, "name": sk["name"], "pos": u.pos, "unit": u.id})


func _tick_boss_casts() -> void:
	var keep: Array = []
	for c in boss_casts:
		var u: U = c["unit"]
		if not u.alive:
			continue
		if c["id"] == "slam":
			c["pos"] = [u.pos]   # 땅 울리기는 보스를 따라간다
		c["t"] -= 1
		if c["t"] > 0:
			keep.append(c)
			continue
		var sk: Dictionary = D.BOSS_SKILLS[c["id"]]
		var atk: float = u.atk * (1.0 + (u.buff_val if u.buff_t > 0 else 0.0))
		match c["id"]:
			"slam", "rain":
				for o in units:
					if not (o.alive and o.team == "ally"):
						continue
					for p in c["pos"]:
						if o.pos.distance_to(p) <= c["radius"] + o.radius:
							_hurt(o, atk * sk["dmg"], u, true)
							if sk.has("stun"):
								o.stun_t = maxi(o.stun_t, sk["stun"])
							break
			"roar":
				u.shield_hp += u.max_hp * sk["shield"]
				u.buff_t = sk["dur"]
				u.buff_val = sk["buff"]
		events.append({"kind": "boss_skill", "id": c["id"], "name": sk["name"], "pos": c["pos"], "radius": c["radius"], "unit": u.id})
	boss_casts = keep


## 가마 불씨 ------------------------------------------------------------
func ember_ready() -> bool:
	return D.EMBER_ON and ember >= ember_need and not done


## 누른 자리에 불씨를 떨어뜨린다 (가득 찼을 때만). 화면 밖·마을 뒤는 전장 안으로 당긴다
func cast_ember(pos: Vector2) -> bool:
	if not ember_ready():
		return false
	ember = 0
	var p := Vector2(clampf(pos.x, VILLAGE_X + 20.0, FIELD.size.x - 10.0), clampf(pos.y, 10.0, FIELD.size.y - 10.0))
	ember_drops.append({"pos": p, "t": D.EMBER_FALL})
	events.append({"kind": "ember_cast", "pos": p})
	return true


## 도깨비가 가장 많이 몰린 자리 (봇·F 키)
func ember_best_spot() -> Vector2:
	var best := Vector2(400, 130)
	var bn := -1
	for a in units:
		if not (a.alive and a.team == "enemy") or a.pos.x > FIELD.size.x - 10.0:
			continue
		var n := 0
		for b in units:
			if b.alive and b.team == "enemy" and a.pos.distance_to(b.pos) <= D.EMBER_RADIUS:
				n += 1
		if n > bn:
			bn = n
			best = a.pos
	return best


func _tick_embers() -> void:
	var keep: Array = []
	for d in ember_drops:
		d["t"] -= 1
		if d["t"] > 0:
			keep.append(d)
			continue
		_hit_tag = "skill"
		_hit_elem = "fire"
		for u in units:
			if u.alive and u.team == "enemy" and u.pos.distance_to(d["pos"]) <= D.EMBER_RADIUS + u.radius:
				_hurt(u, ember_power * (D.EMBER_CHARGER_MUL if u.charger else 1.0), null, true)
				u.burn_t = D.BURN_FRAMES
		_apply_knockback(D.COMBO_KNOCKBACK)
		_hit_tag = ""
		_hit_elem = ""
		events.append({"kind": "ember", "pos": d["pos"], "radius": D.EMBER_RADIUS})
	ember_drops = keep


## 고르기가 끝나면 다시 돌린다
func resume() -> void:
	pending = ""


func _count(team: String) -> int:
	var n := 0
	for u in units:
		if u.alive and u.team == team:
			n += 1
	return n


func _act(u: U) -> void:
	u.hit_flash = maxi(0, u.hit_flash - 1)
	u.cd = maxi(0, u.cd - 1)
	u.slow_t = maxi(0, u.slow_t - 1)
	u.guard_t = maxi(0, u.guard_t - 1)
	u.buff_t = maxi(0, u.buff_t - 1)
	u.haste_t = maxi(0, u.haste_t - 1)
	u.taunt_t = maxi(0, u.taunt_t - 1)
	u.aura_t = maxi(0, u.aura_t - 1)
	if u.dot_t > 0:
		u.dot_t -= 1
		_hurt(u, u.dot_dps / D.FPS, null, false)
		if not u.alive:
			return
	if u.burn_t > 0:
		u.burn_t -= 1
		_hurt(u, D.BURN_DPS / D.FPS, null, false)
		if not u.alive:
			return
	if u.stun_t > 0:
		u.stun_t -= 1
		return
	var spd := u.speed * (D.SLOW_MUL if u.slow_t > 0 else 1.0) * (1.0 + (u.aura_spd if u.aura_t > 0 else 0.0))
	if u.team == "enemy" and (not u.ab_heal.is_empty() or not u.ab_shield.is_empty() or not u.ab_aura.is_empty()):
		_enemy_support(u)
	if u.regen > 0.0 and u.hp < u.max_hp:
		u.hp = minf(u.max_hp, u.hp + u.max_hp * u.regen / D.FPS)
	if u.team == "enemy" and u.summon_every > 0:
		u.summon_t -= 1
		if u.summon_t <= 0:
			u.summon_t = u.summon_every
			var ms: Dictionary = D.ENEMIES[u.summon_kind]
			var hk: float = u.max_hp / D.ENEMIES[u.kind]["hp"]   # 대장 체력 배율만큼 부하도
			_summons.append([u.summon_kind, u.pos, {"hp": ms["hp"] * maxf(1.0, hk) * 1.5}])
	if u.team == "enemy" and not u.bskills.is_empty():
		_tick_boss_skills(u)
	if u.team == "ally" and u.kind == "cheoyong":
		for o in units:
			if o.alive and o.team == "enemy" and o.pos.distance_to(u.pos) < D.CHEOYONG_AURA:
				o.slow_t = maxi(o.slow_t, 2)
	if u.team == "ally" and u.tier == "legend" and D.LEGEND_SPECIAL:
		u.special_t -= 1
		if u.special_t <= 0:
			u.special_t = D.SPECIAL_EVERY
			_special(u)
	if u.team == "ally" and u.kind == "healer":
		_tick_skills(u)
		_heal(u)
		return
	var target = _pick_target(u)
	if u.team == "enemy" and u.sneak:
		target = null   # 몰래 파고드는 도깨비는 싸우지 않고 마을로
	if u.team == "enemy":
		if target != null and u.pos.x <= ENEMY_ATTACK_X and u.pos.distance_to(target.pos) <= u.range + target.radius + u.radius:
			u.tgt = target
			_attack(u, target)
		else:
			u.tgt = null
			# 화면 오른쪽 끝에서는 달려 들어온다 (2026-12-01 첫 1분: 밤 시작 3초 안에 첫 맞붙음)
			# (2026-12-01 "일정 거리를 오고 난 뒤부터 갑자기 슬로우") 화면 끝에서 달려오다 470 에서 갑자기 느려지던 것 없앰:
			# 화면 밖(오른쪽 끝 너머)에서만 빨리 들어오고, 화면 안에서는 처음부터 제 걸음
			u.pos.x -= maxf(spd, D.ENEMY_RUSH_SPEED) if u.pos.x > D.ENEMY_RUSH_X and spd > 0.0 else spd
			if target != null and absf(target.pos.y - u.pos.y) > 4.0 and u.pos.distance_to(target.pos) < 120.0:
				u.pos.y += signf(target.pos.y - u.pos.y) * spd * 0.6
			if u.pos.x <= VILLAGE_X:
				# 한 밤에 잃는 마을 체력은 상한까지 (그 뒤로 들어온 도깨비는 약탈하고 물러간다)
				var dmg: float = minf(u.village_dmg * (1.0 - village_guard), maxf(0.0, D.VILLAGE_HP * D.ROUT_CAP - night_loss))
				village_hp -= dmg
				night_loss += dmg
				u.alive = false
				events.append({"kind": "village_hit", "pos": u.pos, "amount": dmg, "unit": u.id})
		return
	# 아군: 목표를 붙잡고, 적이 정말 없을 때만 잠깐 기다렸다가 제자리로 (앞뒤로 오가지 않게)
	_tick_skills(u)
	if not u.alive:
		return
	if u.move_t > 0:
		u.move_t -= 1
		var d0: float = u.pos.distance_to(u.home)
		if d0 <= 2.0:
			u.move_t = 0
		else:
			u.pos += (u.home - u.pos).normalized() * minf(maxf(spd, 1.0) * 1.3, d0)
			return
	if target != null:
		var d: float = u.pos.distance_to(target.pos)
		if d <= u.range + target.radius + u.radius:
			u.idle_t = 0
			_attack(u, target)
		elif spd > 0.0 and (target.pos.distance_to(u.home) < D.ALLY_LEASH + D.ALLY_AGGRO or target.tgt == u):
			u.idle_t = 0
			# 적 정면 한 점으로 몰리지 않게: 왼쪽 위·가운데·아래로 나눠 붙는다. 제 줄에서 너무 멀리는 안 간다 (나를 때리는 적은 예외)
			var slot := Vector2(-(target.radius + u.radius) * 0.7, ((u.id % 3) - 1) * (target.radius + 4.0))
			var dest: Vector2 = target.pos + slot
			if target.tgt != u:
				dest.y = clampf(dest.y, u.home.y - D.ALLY_LANE_RANGE, u.home.y + D.ALLY_LANE_RANGE)
			u.pos += (dest - u.pos).normalized() * minf(spd, u.pos.distance_to(dest))
			u.pos.x = minf(u.pos.x, ALLY_MAX_X)
		else:
			u.idle_t += 1
	else:
		u.idle_t += 1
	if u.idle_t > D.ALLY_LINGER and spd > 0.0 and u.pos.distance_to(u.home) > 2.0:
		u.pos += (u.home - u.pos).normalized() * minf(spd * 0.8, u.pos.distance_to(u.home))


## 아군: 가장 가까운 적 (신궁은 사거리 안 가장 강한 적). 적: 근처 방패·해치 → 바로 옆 아군 → 없으면 null (마을로 행진)
func _pick_target(u: U):
	var best = null
	var bd := INF
	var shield = null
	var sd := INF
	var strong = null
	var sh := -1.0
	var crowd := {}
	if u.team == "ally" and u.range < 60.0:
		# 근접 병사는 이미 여럿이 붙은 적을 덜 고른다 (한 점에 몰려 겹치지 않게 — 2026-12-01 "병사들이 겹쳐 보이니까")
		for o in units:
			if o.alive and o.team == "ally" and o != u and o.tgt != null and o.range < 60.0:
				crowd[o.tgt.id] = crowd.get(o.tgt.id, 0) + 1
	for t in units:
		if not t.alive or t.team == u.team:
			continue
		if u.team == "ally" and t.pos.x > VISIBLE_X:
			continue   # 아직 화면 밖
		var d: float = u.pos.distance_to(t.pos)
		if u.team == "ally" and t.charger and d > t.radius + u.radius + 30.0:
			continue   # 돌격 덩치는 병사가 쫓거나 쏘지 않는다 (곁에 오면 때린다) — 가마 불씨로 막는 적
		var score: float = d + D.ALLY_CROWD_COST * maxi(0, crowd.get(t.id, 0) - (1 if t.radius > 12.0 else 0))
		if u.team == "ally" and u.range < 60.0:
			score += absf(t.pos.y - u.home.y) * D.ALLY_LANE_W   # 제 줄(배치한 높이)의 적을 먼저 (2026-12-01 "근접 유닛들이 몰려다니는")
		if score < bd:
			bd = score
			best = t
		if u.team == "ally" and u.kind == "sniper" and d <= u.range and t.hp > sh:
			sh = t.hp
			strong = t
		if u.team == "enemy":
			var taunt: float = D.SHIELD_TAUNT if t.kind == "shield" else (D.HAETAE_TAUNT if t.kind == "haetae" else (D.HYEONMU_TAUNT if t.kind == "hyeonmu" else 0.0))
			if t.taunt_t > 0:
				taunt = maxf(taunt, 150.0)
			if taunt > 0.0 and d <= taunt and d < sd:
				sd = d
				shield = t
	if u.team == "ally":
		# 나를 때리는 적이 있으면 그 적부터 (멀리서 쏘는 적에게 가만히 맞고 있지 않게). 지금 목표를 이미 때리고 있으면 그대로
		var busy: bool = u.tgt != null and u.tgt.alive and u.pos.distance_to(u.tgt.pos) <= u.range + u.tgt.radius + u.radius
		if not busy:
			var att = null
			var ad := INF
			for t2 in units:
				if t2.alive and t2.team != u.team and t2.tgt == u and u.pos.distance_to(t2.pos) < ad:
					ad = u.pos.distance_to(t2.pos)
					att = t2
			if att != null:
				u.tgt = att
				return att
		# 붙잡은 목표가 살아 있고 너무 멀어지지 않았으면 그대로 (신궁은 사거리 안 가장 강한 적)
		if u.kind != "sniper" and u.tgt != null and u.tgt.alive and u.pos.distance_to(u.tgt.pos) <= maxf(u.range + 40.0, D.ALLY_AGGRO * 1.3):
			return u.tgt
		u.tgt = strong if strong != null else (best if best != null and u.pos.distance_to(best.pos) <= maxf(u.range + 40.0, D.ALLY_AGGRO * 1.3) else null)
		return u.tgt
	if shield != null:
		return shield
	if u.range >= 100.0 and u.id % 2 == 0:
		# 원거리 적 (절반) (2026-12-01 "내 유닛이 1개라도 죽거나 해야 긴장감"): 사거리 안에서 체력이 가장 적은 병사를 노린다
		var weak = null
		var wh := INF
		for t2 in units:
			if t2.alive and t2.team == "ally" and u.pos.distance_to(t2.pos) <= u.range + t2.radius + u.radius and t2.hp < wh:
				wh = t2.hp
				weak = t2
		if weak != null:
			return weak
	if best != null and bd <= 40.0 + u.range:
		return best
	return null


func _attack(u: U, t: U) -> void:
	if u.cd > 0:
		return
	u.cd = roundi(u.cd_max * (0.7 if u.haste_t > 0 else 1.0) * (D.ENEMY_SLOW_CD if u.team == "ally" and u.slow_t > 0 else 1.0))
	var atk: float = u.atk * (_general_buff(u) * (1.0 + (u.buff_val if u.buff_t > 0 else 0.0)) if u.team == "ally" else (1.0 + (u.buff_val if u.buff_t > 0 else 0.0)))
	if u.team == "ally" and u.kind == "dragon":
		# 청룡: 앞쪽 한 줄을 모두 꿰뚫는다
		events.append({"kind": "beam", "from": u.pos, "to": Vector2(FIELD.size.x, t.pos.y), "element": u.element, "unit": u.id, "team": u.team})
		for o in units:
			if o.alive and o.team == "enemy" and o.pos.x > u.pos.x and absf(o.pos.y - t.pos.y) < D.DRAGON_LINE:
				_hurt(o, atk, u, true)
		return
	if u.team == "enemy" and not u.bomb.is_empty():
		_explode(u)
		return
	if u.range > 60.0:
		events.append({"kind": "shot", "from": u.pos, "to": t.pos, "team": u.team, "element": u.element, "unit": u.id, "target": t.id, "role": u.kind, "proj": u.proj})
	else:
		events.append({"kind": "swing", "pos": u.pos, "to": t.pos, "team": u.team, "element": u.element, "unit": u.id, "target": t.id, "role": u.kind})
	if u.team == "enemy":
		_enemy_hit(u, t, atk)
		return
	_hurt(t, atk, u, true)
	if u.team == "ally" and u.kind in ["axe", "cannon", "haetae", "jujak"]:
		var r := 34.0 if u.kind == "axe" else 44.0
		var k: float = {"axe": D.AXE_CLEAVE, "cannon": D.CANNON_SPLASH, "haetae": D.HAETAE_BREATH, "jujak": D.JUJAK_SPLASH}[u.kind]
		for o in units:
			if o.alive and o.team != u.team and o != t and o.pos.distance_to(t.pos) < r:
				_hurt(o, atk * k, u, true)
				if u.kind in ["haetae", "jujak"]:
					o.burn_t = D.BURN_FRAMES
	if u.team == "ally" and u.kind == "slinger":
		_push(t, D.SLING_PUSH)
	if u.team == "ally":
		match u.element:
			"fire":
				t.burn_t = D.BURN_FRAMES
				for o in units:
					if o.alive and o.team != u.team and o != t and o.pos.distance_to(t.pos) < 32.0:
						_hurt(o, u.atk * D.FIRE_SPLASH, u, true)
			"water":
				t.slow_t = maxi(t.slow_t, D.SLOW_FRAMES)
			"earth":
				_push(t, D.KNOCKBACK)


## 적이 병사를 때릴 때: 들이받기 · 범위 · 맞은 병사에게 걸리는 효과
func _enemy_hit(u: U, t: U, atk: float) -> void:
	var a := atk
	if u.charge:
		u.charge = false
		a *= D.ENEMY_CHARGE_MUL
		t.stun_t = maxi(t.stun_t, D.ENEMY_CHARGE_STUN)
		events.append({"kind": "enemy_fx", "fx": "charge", "pos": t.pos, "unit": u.id, "who": u.kind})
	_hurt(t, a, u, true)
	var hit: Array = [t]
	if u.splash > 0.0:
		for o in units:
			if o.alive and o.team == "ally" and o != t and o.pos.distance_to(t.pos) < u.splash:
				_hurt(o, a * D.ENEMY_SPLASH, u, true)
				hit.append(o)
		events.append({"kind": "enemy_fx", "fx": "splash", "pos": t.pos, "radius": u.splash, "unit": u.id, "who": u.kind})
	for o2 in hit:
		match u.on_hit:
			"slow":
				o2.slow_t = maxi(o2.slow_t, D.ENEMY_SLOW_FRAMES)
			"poison", "burn":
				o2.dot_dps = maxf(o2.dot_dps if o2.dot_t > 0 else 0.0, a * D.ENEMY_DOT)
				o2.dot_t = D.ENEMY_DOT_FRAMES
				if u.on_hit == "burn":
					o2.burn_t = maxi(o2.burn_t, 1)   # 머리 위 불꽃 표시만 (피해는 dot)


## 불폭탄: 둘레 병사에게 큰 피해를 주고 스스로 사라진다
func _explode(u: U) -> void:
	var r: float = u.bomb.get("r", 40.0)
	var a: float = u.atk * u.bomb.get("mul", 2.0)
	events.append({"kind": "enemy_fx", "fx": "bomb", "pos": u.pos, "radius": r, "unit": u.id, "who": u.kind})
	for o in units:
		if o.alive and o.team == "ally" and o.pos.distance_to(u.pos) < r:
			_hurt(o, a, u, true)
	u.alive = false
	events.append({"kind": "death", "pos": u.pos, "team": u.team, "big": false, "unit": u.id, "who": u.kind, "element": ""})


## 돕는 적: 회복 · 보호막 · 북(공격력·빠르기)
func _enemy_support(u: U) -> void:
	if not u.ab_heal.is_empty():
		u.heal_t -= 1
		if u.heal_t <= 0:
			var best = null
			var worst := 0.9
			for o in units:
				if o.alive and o.team == "enemy" and o != u and not (o.kind in D.BOSSES) and o.pos.distance_to(u.pos) <= u.ab_heal["r"]:
					var k: float = o.hp / o.max_hp
					if k < worst:
						worst = k
						best = o
			if best != null:
				u.heal_t = u.ab_heal["every"]
				var amt: float = minf(best.max_hp * u.ab_heal["pct"], best.max_hp - best.hp)
				best.hp += amt
				events.append({"kind": "heal", "pos": best.pos, "from": u.pos, "amount": amt, "unit": u.id, "target": best.id, "element": "", "team": "enemy", "who": u.kind})
			else:
				u.heal_t = 10
	if not u.ab_shield.is_empty():
		u.shield_t -= 1
		if u.shield_t <= 0:
			u.shield_t = u.ab_shield["every"]
			var near: Array = []
			for o in units:
				if o.alive and o.team == "enemy" and not (o.kind in D.BOSSES) and o.pos.distance_to(u.pos) <= u.ab_shield["r"]:
					near.append(o)
			near.sort_custom(func(x, y): return x.pos.distance_to(u.pos) < y.pos.distance_to(u.pos))
			for o in near.slice(0, u.ab_shield.get("n", 3)):
				o.shield_hp = maxf(o.shield_hp, o.max_hp * u.ab_shield["pct"])
			if not near.is_empty():
				events.append({"kind": "enemy_fx", "fx": "shield", "pos": u.pos, "radius": u.ab_shield["r"], "unit": u.id, "who": u.kind,
					"targets": near.slice(0, u.ab_shield.get("n", 3)).map(func(o): return o.id)})
	if not u.ab_aura.is_empty() and frame % 30 == u.id % 30:
		var any := false
		for o in units:
			if o.alive and o.team == "enemy" and o != u and o.pos.distance_to(u.pos) <= u.ab_aura["r"]:
				o.buff_val = maxf(o.buff_val if o.buff_t > 0 else 0.0, u.ab_aura["atk"])
				o.buff_t = maxi(o.buff_t, 40)
				o.aura_t = 40
				o.aura_spd = u.ab_aura["speed"]
				any = true
		if any and frame % 120 == u.id % 30:
			events.append({"kind": "enemy_fx", "fx": "aura", "pos": u.pos, "radius": u.ab_aura["r"], "unit": u.id, "who": u.kind})


## 적을 오른쪽으로 민다 (대장·거인·원귀처럼 무거운 적은 안 밀린다)
func _push(t: U, dx: float) -> void:
	if not t.heavy:
		t.pos.x = minf(t.pos.x + dx, FIELD.size.x)


## 장수 곁이면 공격력 +30% (여럿이어도 한 번)
func _general_buff(u: U) -> float:
	for o in units:
		if o.alive and o.team == "ally" and o.kind == "general" and o != u and o.pos.distance_to(u.pos) <= D.GENERAL_AURA:
			return 1.0 + D.GENERAL_BUFF
	return 1.0


## 무당: 사거리 안에서 가장 많이 다친 병사를 고친다
func _heal(u: U) -> void:
	if u.cd > 0:
		return
	var best = null
	var worst := 0.98
	for o in units:
		if o.alive and o.team == "ally" and o.pos.distance_to(u.pos) <= u.range:
			var k: float = o.hp / o.max_hp
			if k < worst:
				worst = k
				best = o
	if best == null:
		return
	u.cd = u.cd_max
	var amt: float = minf(u.heal, best.max_hp - best.hp)
	best.hp += amt
	events.append({"kind": "heal", "pos": best.pos, "from": u.pos, "amount": amt, "unit": u.id, "target": best.id, "element": u.element})


func _hurt(t: U, amount: float, src, show: bool) -> void:
	if not t.alive:
		return
	var a := amount
	# 유약 상성: 그 적이 약한 유약이면 ×1.5, 강한 유약이면 ×0.6
	if t.team == "enemy" and t.weak != "":
		var el: String = src.element if src != null else _hit_elem
		if el == t.weak:
			a *= D.AFFINITY_WEAK
		elif el == t.resist:
			a *= D.AFFINITY_RESIST
	if src != null and src.boss_dmg > 0.0 and t.kind in D.BOSSES:
		a *= 1.0 + src.boss_dmg   # 전술 강화 '봉화'
	if t.kind == "shield" and t.team == "ally":
		a *= 1.0 - D.SHIELD_REDUCE
	if t.armor > 0.0:
		a = maxf(a * 0.25, a - t.armor)   # 갑옷: 약한 공격은 덜 들어간다 (최소 25%)
	if t.team == "ally":
		if t.kind == "hyeonmu":
			a *= 1.0 - D.HYEONMU_REDUCE
		if t.guard_t > 0:
			a *= 0.6
	if t.shield_hp > 0.0:   # 보호막 (아군·최종 보스 포효)
		var ab: float = minf(t.shield_hp, a)
		t.shield_hp -= ab
		a -= ab
	t.hp -= a
	if t.team == "enemy":
		stats["damage"] += a
		# 스킬·합동 기술 타격감 (2026-12-01): 맞은 적이 살짝 밀려나고 잠깐 움찔한다 (대장·거인은 안 밀림)
		# (여러 번 베는 스킬이 첫 타에 밀어내 나머지가 빗나가지 않게, 밀기는 스킬이 끝난 뒤 한 번에)
		if _hit_tag != "" and not t.heavy:
			_kb_pending[t.id] = t
	if show:
		t.hit_flash = 5
		events.append({"kind": "hit", "pos": t.pos, "amount": a, "team": t.team, "unit": t.id, "from": src.pos if src != null else t.pos,
			"element": src.element if src != null else _hit_elem, "src_kind": src.kind if src != null else "", "tag": _hit_tag,
			"star": src.star if src != null else 1, "kill": t.hp - a <= 0.0})
	if t.hp <= 0.0:
		t.alive = false
		events.append({"kind": "death", "pos": t.pos, "team": t.team, "big": t.kind in ["brute", "giant"] or t.kind in D.BOSSES or t.tier == "legend", "unit": t.id, "who": t.kind, "element": t.element})
		if t.team == "enemy":
			stats["kills"] += 1
			ember = mini(ember_need, ember + 1)


## 요변·전설 하나가 혼자 쓰는 특수기 (주변 70px)
func _special(u: U) -> void:
	stats["specials"] += 1
	events.append({"kind": "special", "pos": u.pos, "element": u.element, "name": u.name, "unit": u.id})
	for t in units:
		if t.alive and t.team == "enemy" and t.pos.distance_to(u.pos) < 70.0:
			_element_burst(t, u.element, 30.0, u)


## 합동 기술을 지금 쓸 수 있나: 고른 것이 있고, 남은 횟수가 있고, 필요한 병사가 살아 있다
func combo_ready() -> bool:
	if combo_id == "" or combo_left <= 0 or done or pending != "" or combo_cast:
		return false
	var roles: Array = []
	for u in units:
		if u.alive and u.team == "ally" and not roles.has(u.kind):
			roles.append(u.kind)
	return D.combo_ok(combo_id, roles)


## 플레이어가 합동 기술을 쓴다 (다음 프레임에 나간다)
func cast_combo() -> bool:
	if not combo_ready():
		return false
	combo_cast = true
	return true


## 합동 기술 (병사 조합): 로비에서 고른 것(combo_id) 하나만. 플레이어가 쓸 때만, 한 밤에 combo_left 번
func _synergy() -> void:
	if combo_auto >= 0 and frame >= combo_auto:
		combo_auto = -1
		cast_combo()
	if combo_id == "" or not combo_cast:
		return
	combo_cast = false
	var roles: Array = []
	var n := 0
	var cr: Array = D.combo_roles(combo_id)
	for u in units:
		if u.alive and u.team == "ally":
			if not roles.has(u.kind):
				roles.append(u.kind)
			if cr.has(u.kind):
				n += 1
	if not D.combo_ok(combo_id, roles) or combo_left <= 0:
		return
	combo_left -= 1
	stats["synergies"] += 1
	var c: Dictionary = D.COMBOS[combo_id]
	# 피해: 조합에 드는 병사(살아 있는 그 종류 모두)의 공격력 합 × pct × 전술 강화
	var atk_sum := 0.0
	var star_sum := 0.0
	var star_n := 0
	for u in units:
		if u.alive and u.team == "ally" and cr.has(u.kind):
			atk_sum += u.atk
			star_sum += u.star
			star_n += 1
	# 참여 병사 별이 높을수록 더 세다 (2026-12-01 "합동 공격을 넣는 메리트")
	var star_mul: float = 1.0 + D.COMBO_STAR_BONUS * (star_sum / maxf(1.0, star_n) - 1.0)
	var dmg: float = atk_sum * c["pct"] * combo_pow_mul * star_mul
	events.append({"kind": "synergy", "element": c["element"], "count": n, "name": c["name"], "combo": combo_id, "dmg": dmg, "atk_sum": atk_sum})
	waves.append({"element": c["element"], "x": VILLAGE_X, "power": dmg, "bonus": c["bonus"], "combo": true, "id": combo_id})
	if combo_heal > 0.0:
		for u2 in _allies():
			u2.hp = minf(u2.max_hp, u2.hp + u2.max_hp * combo_heal)
	for u in _allies():
		match c["bonus"]:
			"atk":
				u.buff_t = maxi(u.buff_t, D.COMBO_ATK_FRAMES)
				u.buff_val = maxf(u.buff_val, D.COMBO_ATK)
			"shield":
				u.shield_hp += u.max_hp * D.COMBO_SHIELD
			"heal":
				u.hp = minf(u.max_hp, u.hp + u.max_hp * D.COMBO_HEAL)


## 합동 기술 파도: 마을 쪽에서 오른쪽으로 휩쓸며, 지나가는 자리의 적이 맞는다
func _move_waves() -> void:
	_hit_tag = "combo"
	_move_waves_inner()
	_apply_knockback(D.COMBO_KNOCKBACK)
	_hit_tag = ""
	_hit_elem = ""


func _move_waves_inner() -> void:
	for w in waves:
		_hit_elem = w.get("element", "")
		var x0: float = w["x"]
		w["x"] = x0 + D.SYNERGY_WAVE_SPEED
		var hit: Array = w.get("hit", [])
		for u in units:
			if u.alive and u.team == "enemy" and u.pos.x > x0 and u.pos.x <= w["x"] and not hit.has(u.id):
				hit.append(u.id)   # 한 파도는 한 적을 한 번만 (해일에 밀린 적을 또 맞혀 끝까지 끌고 가지 않게)
				if w.get("combo", false):
					_combo_hit(u, w["element"], w["power"])
				else:
					_element_burst(u, w["element"], w["power"], null)
				match w.get("bonus", ""):
					"stun":
						u.stun_t = maxi(u.stun_t, D.COMBO_STUN)
					"slow":
						u.slow_t = maxi(u.slow_t, D.SLOW_FRAMES * 2)
		w["hit"] = hit
	waves = waves.filter(func(w): return w["x"] < FIELD.size.x + 20.0)


## 도깨비끼리 겹치지 않게 살짝 밀어낸다
## 아군끼리도 겹치지 않게 살짝 밀어낸다 (마을 선 앞 · 화면 안에서)
func _spread_allies() -> void:
	var al: Array = []
	for u in units:
		if u.alive and u.team == "ally":
			al.append(u)
	for i in al.size():
		for j in range(i + 1, al.size()):
			var a = al[i]
			var c = al[j]
			var d: Vector2 = c.pos - a.pos
			var m: float = D.ALLY_SPREAD
			var l := d.length()
			if l < 0.01:
				d = Vector2(0, 1 if (a.id + c.id) % 2 == 0 else -1)
				l = 0.01
			if l < m:
				var push := d / l * (m - l) * 0.3
				a.pos -= push
				c.pos += push
	for u in al:
		u.pos.x = clampf(u.pos.x, VILLAGE_X + 6.0, ALLY_MAX_X)
		u.pos.y = clampf(u.pos.y, 10.0, FIELD.size.y - 10.0)


func _spread_enemies() -> void:
	var es: Array = []
	for u in units:
		if u.alive and u.team == "enemy" and u.stun_t == 0:
			es.append(u)
	for i in es.size():
		for j in range(i + 1, es.size()):
			var a = es[i]
			var c = es[j]
			var d: Vector2 = c.pos - a.pos
			var m: float = maxf(D.ENEMY_SPREAD, (a.radius + c.radius) * 0.8)
			var l := d.length()
			if l > 0.01 and l < m:
				var push := d / l * (m - l) * 0.25
				a.pos -= push
				c.pos += push


func _element_burst(t: U, element: String, power: float, src) -> void:
	match element:
		"fire":
			_hurt(t, power, src, true)
			t.burn_t = D.BURN_FRAMES
		"water":
			_hurt(t, power * 0.6, src, true)
			_push(t, 80.0)   # 대장은 밀리지 않는다 (밀기·느려짐이 걸음과 맞비겨 멈추지 않게)
			t.slow_t = maxi(t.slow_t, roundi(D.SLOW_FRAMES * 1.5))
		"earth":
			_hurt(t, power * 0.6, src, true)
			t.stun_t = 90


## 합동 기술 파도 한 대: 계산한 피해 그대로 + 유약 효과 (불 화상 · 물 밀기·느리게 · 흙 기절)
func _combo_hit(t: U, element: String, dmg: float) -> void:
	_hurt(t, dmg, null, true)
	match element:
		"fire":
			t.burn_t = D.BURN_FRAMES
		"water":
			_push(t, 80.0)
			t.slow_t = maxi(t.slow_t, roundi(D.SLOW_FRAMES * 1.5))
		"earth":
			t.stun_t = maxi(t.stun_t, 90)


func state_hash() -> String:
	var parts := PackedStringArray([str(frame), str(village_hp)])
	for u in units:
		parts.append("%s:%.2f,%.2f,%.2f" % [u.kind, u.pos.x, u.pos.y, u.hp])
	return ",".join(parts).md5_text().substr(0, 16)


# ---------------- 고유 스킬 ----------------
func _tick_skills(u: U) -> void:
	if _count("enemy") == 0:
		return
	for i in u.skills.size():
		u.skill_t[i] -= 1
		if u.skill_t[i] <= 0:
			var role: String = u.skills[i]
			if role == "healer" and not units.any(func(o): return o.alive and o.team == "ally" and o.hp < o.max_hp * 0.9):
				u.skill_t[i] = 30
				continue
			# 2026-12-01 "제자리에서 그냥 이펙트 모션만 나가고 아무 효과가 없는 것": 닿는 적이 없으면 아껴 두었다가 곧 다시 본다
			if not _skill_ready(u, role):
				u.skill_t[i] = D.SKILL_RETRY
				continue
			u.skill_t[i] = roundi(D.SKILLS[role]["cd"] * (1.0 - u.cdr))
			_skill(u, role)


## 스킬을 지금 쓰면 누군가 맞는가 (돕는 스킬은 적이 가까이 와서 싸움이 붙었는가)
func _skill_ready(u: U, role: String) -> bool:
	var lv: int = u.skill_lv
	match role:
		"spear":
			return not _nearest_enemies(u.pos, 1, 180.0).is_empty()
		"archer", "slinger":
			return not _nearest_enemies(u.pos, 1, u.range + 60.0).is_empty()
		"sniper":
			return not _nearest_enemies(u.pos, 1, u.range + 40.0).is_empty()
		"axe":
			return not _nearest_enemies(u.pos, 1, 45.0 + 8.0 * lv).is_empty()
		"twin":
			return not _nearest_enemies(u.pos, 1, 46.0).is_empty()
		"cheoyong":
			return not _nearest_enemies(u.pos, 1, 120.0 + 25.0 * lv).is_empty()
		"haetae":
			return _enemies().any(func(o): return o.pos.x > u.pos.x - 10.0 and o.pos.distance_to(u.pos) < 90.0 + 30.0 * lv)
		"cavalry":
			var x1: float = minf(FIELD.size.x - 10.0, u.pos.x + 110.0 + 30.0 * lv)
			return _enemies().any(func(o): return o.pos.x >= u.pos.x - 10.0 and o.pos.x <= x1 and absf(o.pos.y - u.pos.y) < 26.0)
		"shield", "general", "hyeonmu":
			# 돕는 스킬: 아군 곁(90 안)에 적이 와서 싸움이 붙었을 때
			return _enemies().any(func(o): return o.pos.x <= VISIBLE_X and _allies().any(func(a): return a.pos.distance_to(o.pos) < 90.0))
		_:
			return _enemies().any(func(o): return o.pos.x <= VISIBLE_X)


func _enemies() -> Array:
	return units.filter(func(o): return o.alive and o.team == "enemy")


func _allies() -> Array:
	return units.filter(func(o): return o.alive and o.team == "ally")


func _nearest_enemies(p: Vector2, n: int, max_d := INF) -> Array:
	var es: Array = _enemies().filter(func(o): return o.pos.distance_to(p) <= max_d and o.pos.x <= VISIBLE_X)
	es.sort_custom(func(a, b): return a.pos.distance_to(p) < b.pos.distance_to(p))
	return es.slice(0, n)


## 스킬 한 번. lv: ★3 = 1, ★4 = 2, ★5 = 3. 위력 = 1 + 0.5 × lv (비급서는 따로 곱한다)
func _skill(u: U, role: String) -> void:
	_hit_tag = "skill"
	var p0: Vector2 = u.pos
	_skill_inner(u, role)
	# 화면이 돌진(창병·기마) 궤적을 그리도록 쓰기 전 자리도 남긴다
	for i in range(events.size() - 1, -1, -1):
		if events[i]["kind"] == "skill" and events[i]["unit"] == u.id:
			events[i]["from"] = p0
			break
	_apply_knockback(D.SKILL_KNOCKBACK)
	_hit_tag = ""


## 스킬·합동 기술 타격감: 맞은 적을 살짝 밀고 잠깐 움찔하게 (2026-12-01 "스킬 타격감")
func _apply_knockback(dist: float) -> void:
	for id in _kb_pending:
		var t: U = _kb_pending[id]
		if t.alive:
			t.pos.x = minf(t.pos.x + dist, FIELD.size.x)
			t.stun_t = maxi(t.stun_t, D.HIT_STAGGER)
	_kb_pending.clear()


func _skill_inner(u: U, role: String) -> void:
	var lv: int = u.skill_lv
	var pw: float = (1.0 + 0.5 * lv) * u.skill_pow
	if u.element == "fire":
		pw *= D.SKILL_FIRE_POW   # 진사: 피해 +25%
	var atk: float = u.atk * _general_buff(u)
	var hits: Array = []
	var helped: Array = []   # 돕는 스킬을 받은 아군 (유약 효과를 준다)
	match role:
		"spear":
			var t = _nearest_enemies(u.pos, 1, 180.0)
			if not t.is_empty():
				u.pos = t[0].pos - Vector2(t[0].radius + u.radius, 0)
				u.pos.x = minf(u.pos.x, ALLY_MAX_X)
				_hurt(t[0], atk * D.SKILLS["spear"]["pct"] * pw, u, true)
				if lv >= 3:
					t[0].stun_t = maxi(t[0].stun_t, 60)
				hits = t
		"archer":
			hits = _nearest_enemies(u.pos, 3 + lv, u.range + 60.0)
			for t in hits:
				_hurt(t, atk * D.SKILLS["archer"]["pct"] * pw, u, true)
		"shield":
			for o in _allies():
				if o.pos.distance_to(u.pos) <= 70.0 + 30.0 * lv:
					o.guard_t = 240
					helped.append(o)
			if lv >= 3:
				u.taunt_t = 240
		"axe":
			hits = _nearest_enemies(u.pos, 99, 45.0 + 8.0 * lv)
			for t in hits:
				_hurt(t, atk * D.SKILLS["axe"]["pct"] * pw, u, true)
		"cavalry":
			var x0: float = u.pos.x
			var x1: float = minf(FIELD.size.x - 10.0, x0 + 110.0 + 30.0 * lv)
			for t in _enemies():
				if t.pos.x >= x0 - 10.0 and t.pos.x <= x1 and absf(t.pos.y - u.pos.y) < 26.0:
					_hurt(t, atk * D.SKILLS["cavalry"]["pct"] * pw, u, true)
					if lv >= 3:
						_push(t, 30.0)
					hits.append(t)
			u.pos.x = x1
		"slinger":
			var t2 = _nearest_enemies(u.pos, 1, u.range + 60.0)
			if not t2.is_empty():
				_hurt(t2[0], atk * D.SKILLS["slinger"]["pct"] * pw, u, true)
				t2[0].stun_t = maxi(t2[0].stun_t, 50 + 20 * lv)
				hits = t2
				if lv >= 2:
					for o in _nearest_enemies(t2[0].pos, 99, 36.0):
						if o != t2[0]:
							_hurt(o, atk * 1.2 * pw, u, true)
		"healer":
			for o in _allies():
				if o.pos.distance_to(u.pos) <= u.range + 30.0:
					var amt: float = minf(o.max_hp - o.hp, u.heal * 1.7 * (1.0 + 0.5 * lv) * u.skill_pow)
					o.hp += amt
					helped.append(o)
					if lv >= 3:
						o.shield_hp += o.max_hp * 0.1
					events.append({"kind": "heal", "pos": o.pos, "from": u.pos, "amount": amt, "unit": u.id, "target": o.id, "element": u.element})
		"cannon":
			var es: Array = _enemies()
			for i in (4 + lv):
				if es.is_empty():
					break
				var t3 = es[rng.randi() % es.size()]
				_hurt(t3, atk * D.SKILLS["cannon"]["pct"] * pw, u, true)
				for o in _nearest_enemies(t3.pos, 99, 30.0):
					if o != t3:
						_hurt(o, atk * D.SKILLS["cannon"]["pct"] * 0.5 * pw, u, true)
				hits.append(t3)
		"twin":
			for i in (6 + lv):
				var near: Array = _nearest_enemies(u.pos, 3, 46.0)
				if near.is_empty():
					break
				var t4 = near[i % near.size()]
				_hurt(t4, atk * D.SKILLS["twin"]["pct"] * pw, u, true)
				hits.append(t4)
		"general":
			for o in _allies():
				o.buff_t = 420
				o.buff_val = 0.35 + 0.1 * lv
				helped.append(o)
				if lv >= 3:
					o.haste_t = 420
		"sniper":
			var t5 = _nearest_enemies(u.pos, 1, u.range + 40.0)
			if not t5.is_empty():
				var dir: Vector2 = (t5[0].pos - u.pos).normalized()
				for o in _enemies():
					var rel: Vector2 = o.pos - u.pos
					if rel.dot(dir) > 0.0 and absf(rel.cross(dir)) < 16.0:
						_hurt(o, atk * D.SKILLS["sniper"]["pct"] * pw, u, true)
						hits.append(o)
		"haetae":
			for o in _enemies():
				if o.pos.x > u.pos.x - 10.0 and o.pos.distance_to(u.pos) < 90.0 + 30.0 * lv:
					_hurt(o, atk * D.SKILLS["haetae"]["pct"] * pw, u, true)
					o.burn_t = D.BURN_FRAMES * (2 if lv >= 3 else 1)
					hits.append(o)
		"cheoyong":
			for o in _nearest_enemies(u.pos, 99, 120.0 + 25.0 * lv):
				_hurt(o, atk * D.SKILLS["cheoyong"]["pct"] * pw, u, true)
				o.stun_t = maxi(o.stun_t, 60 + 20 * lv)
				hits.append(o)
		"dragon":
			for o in _enemies():
				_hurt(o, atk * D.SKILLS["dragon"]["pct"] * pw, u, true)
				o.slow_t = maxi(o.slow_t, D.SKILL_WATER_SLOW)
				hits.append(o)
		"baekho":
			var best = null
			for o in _enemies():
				if best == null or o.hp > best.hp:
					best = o
			if best != null:
				u.pos = best.pos - Vector2(best.radius + u.radius, 0)
				u.pos.x = minf(u.pos.x, ALLY_MAX_X)
				_hurt(best, atk * D.SKILLS["baekho"]["pct"] * pw, u, true)
				for o in _nearest_enemies(best.pos, 99, 50.0):
					o.stun_t = maxi(o.stun_t, 45 + (30 if lv >= 3 else 0))
				hits = [best]
		"jujak":
			var es2: Array = _enemies()
			for i in (8 + 2 * lv):
				if es2.is_empty():
					break
				var t6 = es2[rng.randi() % es2.size()]
				_hurt(t6, atk * D.SKILLS["jujak"]["pct"] * pw, u, true)
				t6.burn_t = D.BURN_FRAMES
				hits.append(t6)
		"hyeonmu":
			for o in _allies():
				o.shield_hp += o.max_hp * (0.3 + 0.07 * lv) * u.skill_pow
				helped.append(o)
	# 유약 효과 (청자 느리게 · 진사 화상 · 흑유 기절+보호막 / 돕는 스킬은 회복 · 공격력 · 보호막)
	match u.element:
		"water":
			for o in hits:
				if o.alive:
					o.slow_t = maxi(o.slow_t, D.SKILL_WATER_SLOW)
			for o in helped:
				o.hp = minf(o.max_hp, o.hp + o.max_hp * D.SKILL_SUP_HEAL)
		"fire":
			for o in hits:
				if o.alive:
					o.burn_t = maxi(o.burn_t, D.BURN_FRAMES)
			for o in helped:
				if o.buff_t <= 0 or o.buff_val < D.SKILL_SUP_ATK:
					o.buff_val = maxf(o.buff_val if o.buff_t > 0 else 0.0, D.SKILL_SUP_ATK)
				o.buff_t = maxi(o.buff_t, 240)
		"earth":
			for o in hits:
				if o.alive:
					o.stun_t = maxi(o.stun_t, D.SKILL_EARTH_STUN)
			if not hits.is_empty():
				u.shield_hp += u.max_hp * D.SKILL_EARTH_SHIELD
			for o in helped:
				o.shield_hp += o.max_hp * D.SKILL_SUP_SHIELD
	stats["skills"] = stats.get("skills", 0) + 1
	events.append({"kind": "skill", "role": role, "unit": u.id, "pos": u.pos, "lv": lv, "element": u.element, "star": u.star,
		"name": D.skill_name(role, u.element), "targets": hits.map(func(o): return o.pos), "helped": helped.map(func(o): return o.pos)})



## 전투 중 이동 명령: 병사를 pos 로 보낸다 (그 자리를 새 제자리로). 마을 담장 앞 ~ 전장 안
func order_move(id: int, pos: Vector2) -> bool:
	for u in units:
		if u.id == id and u.alive and u.team == "ally":
			u.home = Vector2(clampf(pos.x, VILLAGE_X + 12.0, ALLY_MAX_X), clampf(pos.y, 16.0, FIELD.size.y - 16.0))
			u.fixed_home = true
			u.move_t = 240
			u.tgt = null
			u.idle_t = 0
			return true
	return false
