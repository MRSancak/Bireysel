import json
import random
from pathlib import Path


ROOT = Path(__file__).resolve().parent
WORLD_FILE = ROOT / "data" / "world.json"
COUNTRIES_FILE = ROOT / "data" / "countries.json"
SAVE_FILE = ROOT / "career_save.json"
POSITIONS = ["KL", "KL", "STP", "STP", "STP", "STP", "SLB", "SĞB", "DOS", "OS", "OS", "OOS", "KY", "KY", "SNT", "SNT", "SF", "SF"]
FIRST_NAMES = ["Arda", "Mert", "Deniz", "Efe", "Kerem", "Emir", "Can", "Bora", "Yiğit", "Ali", "Umut", "Baran", "Kaan", "Eren", "Ozan", "Atlas", "Cem", "Doruk", "Tuna", "Batuhan"]
LAST_NAMES = ["Yılmaz", "Demir", "Kaya", "Şahin", "Çelik", "Aydın", "Öztürk", "Arslan", "Doğan", "Kurt", "Koç", "Polat", "Güneş", "Aksoy", "Yalçın", "Taş", "Erdoğan", "Keskin", "Avcı", "Bulut"]
TRAINING_AREAS = {"1": "Teknik", "2": "Fizik", "3": "Taktik"}


def load_world():
    with WORLD_FILE.open(encoding="utf-8") as file:
        world = json.load(file)
    with COUNTRIES_FILE.open(encoding="utf-8") as file:
        countries = json.load(file)["countries"]
    old_leagues = world["leagues"]
    world["countries"] = countries
    world["leagues"] = []
    tier_names = ["Premier Lig", "Ulusal Lig 2", "Ulusal Lig 3", "Ulusal Lig 4", "Bölgesel Lig 1", "Bölgesel Lig 2"]
    suffixes = ["", " II", " III", " IV", " V", " VI"]
    for country in countries:
        if country["uses_existing_leagues"]:
            for tier, league in enumerate(old_leagues, 1):
                league["country_id"] = country["id"]
                league["tier"] = tier
                for club in league["clubs"]:
                    club["country_id"] = country["id"]
                world["leagues"].append(league)
            continue
        for tier, tier_name in enumerate(tier_names, 1):
            clubs = []
            for index, name in enumerate(country["clubs"]):
                strength = max(20, country["strength"] - (tier - 1) * 8 + 3 - index)
                clubs.append({
                    "id": f"{country['id']}_{tier}_{index + 1}",
                    "name": f"{name}{suffixes[tier - 1]}",
                    "city": name.split()[0],
                    "strength": strength,
                    "budget": int(country["budget"] * (0.5 ** (tier - 1)) * (1 + (3 - index) * 0.04)),
                    "country_id": country["id"],
                })
            world["leagues"].append({
                "id": f"{country['id']}_tier_{tier}",
                "name": f"{country['name']} {tier_name}",
                "tier": tier,
                "country_id": country["id"],
                "clubs": clubs,
            })
    return world


def new_player(position, club_strength, youth=False):
    age = random.randint(16, 19) if youth else random.randint(18, 34)
    rating = max(15, min(85, int(random.gauss(club_strength, 7 if not youth else 8))))
    potential = min(90, max(rating, rating + random.randint(0, 7 if not youth else 22)))
    return {
        "id": f"p{random.randrange(10**9):09d}",
        "name": f"{random.choice(FIRST_NAMES)} {random.choice(LAST_NAMES)}",
        "position": position,
        "age": age,
        "rating": rating,
        "potential": potential,
        "fitness": random.randint(82, 100),
        "morale": random.randint(58, 88),
        "value": rating * rating * 850,
        "wage": rating * 170,
        "goals": 0,
        "assists": 0,
    }


def blank_table(club_ids):
    return {club_id: {"played": 0, "won": 0, "drawn": 0, "lost": 0, "gf": 0, "ga": 0, "points": 0} for club_id in club_ids}


def make_schedule(club_ids):
    teams = list(club_ids)
    random.shuffle(teams)
    rounds = []
    for round_index in range(len(teams) - 1):
        fixtures = []
        for index in range(len(teams) // 2):
            home, away = teams[index], teams[-index - 1]
            if round_index % 2:
                home, away = away, home
            fixtures.append([home, away])
        rounds.append(fixtures)
        teams = [teams[0], teams[-1]] + teams[1:-1]
    return rounds + [[[away, home] for home, away in fixtures] for fixtures in rounds]


def create_career(world, club_id):
    clubs = {}
    for league in world["leagues"]:
        for source in league["clubs"]:
            club = dict(source)
            club["league_id"] = league["id"]
            club["squad"] = [new_player(position, club["strength"]) for position in POSITIONS]
            clubs[club["id"]] = club
    tables = {league["id"]: blank_table([club["id"] for club in league["clubs"]]) for league in world["leagues"]}
    schedules = {league["id"]: make_schedule([club["id"] for club in league["clubs"]]) for league in world["leagues"]}
    state = {
        "version": 2,
        "season": world["starting_season"],
        "week": 0,
        "user_club": club_id,
        "clubs": clubs,
        "tables": tables,
        "schedules": schedules,
        "market": [],
        "history": [],
        "country_base_coefficients": {country["id"]: country["coefficient"] for country in world["countries"]},
        "country_results": {},
        "previous_league_places": {},
        "champions_history": [],
    }
    state["champions_league"] = start_champions_league(world, state)
    return state


def save_game(state):
    with SAVE_FILE.open("w", encoding="utf-8") as file:
        json.dump(state, file, ensure_ascii=False, indent=2)


def upgrade_save(world, old_state):
    if old_state.get("version") == 2:
        return old_state
    upgraded = create_career(world, old_state["user_club"])
    for club_id, old_club in old_state["clubs"].items():
        if club_id in upgraded["clubs"]:
            old_club["country_id"] = "turkiye"
            upgraded["clubs"][club_id] = old_club
    for league in country_leagues(world, "turkiye"):
        league_id = league["id"]
        if league_id in old_state.get("tables", {}):
            upgraded["tables"][league_id] = old_state["tables"][league_id]
            upgraded["schedules"][league_id] = old_state["schedules"][league_id]
    for key in ("season", "week", "user_club", "market", "history"):
        if key in old_state:
            upgraded[key] = old_state[key]
    return upgraded


def club_name(state, club_id):
    return state["clubs"][club_id]["name"]


def user_club(state):
    return state["clubs"][state["user_club"]]


def current_league(world, league_id):
    return next(league for league in world["leagues"] if league["id"] == league_id)


def ordered_table(state, league_id):
    table = state["tables"][league_id]
    return sorted(table.items(), key=lambda row: (row[1]["points"], row[1]["gf"] - row[1]["ga"], row[1]["gf"]), reverse=True)


def country_leagues(world, country_id):
    return sorted((league for league in world["leagues"] if league["country_id"] == country_id), key=lambda league: league["tier"])


def country_coefficient(state, country_id):
    base = state["country_base_coefficients"][country_id]
    recent_seasons = sorted(state["country_results"], key=int)[-5:]
    earned = sum(state["country_results"][season].get(country_id, 0) for season in recent_seasons)
    current = state.get("champions_league")
    if current and current["stage"] != "complete":
        earned += current["country_points"].get(country_id, 0)
    return base + earned * 0.25


def coefficient_ranking(world, state):
    countries = sorted(world["countries"], key=lambda item: (-country_coefficient(state, item["id"]), item["name"]))
    return [(country, country_coefficient(state, country["id"])) for country in countries]


def start_champions_league(world, state):
    ranked = [country for country, _ in coefficient_ranking(world, state)]
    placements = state.get("previous_league_places", {})
    participants = []
    for rank, country in enumerate(ranked):
        leagues = country_leagues(world, country["id"])
        top_league = leagues[0]
        previous = placements.get(country["id"], [])
        if previous:
            ranked_clubs = previous
        else:
            ranked_clubs = [club["id"] for club in sorted(top_league["clubs"], key=lambda club: club["strength"], reverse=True)]
        slots = 2 if rank < 4 else 1
        participants.extend(ranked_clubs[:slots])
    random.shuffle(participants)
    groups = {letter: participants[index * 4:(index + 1) * 4] for index, letter in enumerate("ABCD")}
    return {
        "season": state["season"],
        "stage": "groups",
        "week": 0,
        "participants": participants,
        "groups": groups,
        "group_schedules": {letter: make_schedule(club_ids) for letter, club_ids in groups.items()},
        "group_tables": {letter: blank_table(club_ids) for letter, club_ids in groups.items()},
        "knockout_fixtures": [],
        "results": [],
        "country_points": {country["id"]: 0 for country in world["countries"]},
        "champion": None,
    }


def add_country_points(state, club_id, points):
    tournament = state["champions_league"]
    country_id = state["clubs"][club_id]["country_id"]
    tournament["country_points"][country_id] += points


def cup_match(state, home_id, away_id, table=None, knockout=False):
    home = state["clubs"][home_id]
    away = state["clubs"][away_id]
    home_goals, away_goals = simulate_score(home, away)
    record_match(home, away, home_goals, away_goals)
    tournament = state["champions_league"]
    if table is not None:
        update_table(table, home_id, away_id, home_goals, away_goals)
        if home_goals > away_goals:
            add_country_points(state, home_id, 2)
        elif away_goals > home_goals:
            add_country_points(state, away_id, 2)
        else:
            add_country_points(state, home_id, 1)
            add_country_points(state, away_id, 1)
    elif knockout and home_goals == away_goals:
        total_strength = team_rating(home) + team_rating(away)
        if random.random() < team_rating(home) / total_strength:
            home_goals += 1
        else:
            away_goals += 1
    tournament["results"].append({"home": home_id, "away": away_id, "score": [home_goals, away_goals], "stage": tournament["stage"]})
    return home_goals, away_goals


def group_qualifiers(state, tournament):
    qualifiers = {}
    for letter, table in tournament["group_tables"].items():
        ordered = sorted(table.items(), key=lambda row: (row[1]["points"], row[1]["gf"] - row[1]["ga"], row[1]["gf"]), reverse=True)
        qualifiers[letter] = [club_id for club_id, _ in ordered[:2]]
        for club_id in qualifiers[letter]:
            tournament["country_points"][state["clubs"][club_id]["country_id"]] += 2
    return qualifiers


def advance_champions_league(state):
    tournament = state["champions_league"]
    if tournament["stage"] == "complete":
        return
    if tournament["stage"] == "groups":
        round_index = tournament["week"]
        played = []
        for letter, schedule in tournament["group_schedules"].items():
            for home_id, away_id in schedule[round_index]:
                score = cup_match(state, home_id, away_id, tournament["group_tables"][letter])
                played.append((home_id, away_id, score))
        tournament["week"] += 1
        print(f"Şampiyonlar Ligi grup haftası {tournament['week']}/6 tamamlandı.")
        user_id = state["user_club"]
        for home_id, away_id, score in played:
            if user_id in (home_id, away_id):
                print(f"Avrupa: {club_name(state, home_id)} {score[0]} - {score[1]} {club_name(state, away_id)}")
        if tournament["week"] == 6:
            qualifiers = group_qualifiers(state, tournament)
            tournament["knockout_fixtures"] = [
                [qualifiers["A"][0], qualifiers["B"][1]],
                [qualifiers["B"][0], qualifiers["A"][1]],
                [qualifiers["C"][0], qualifiers["D"][1]],
                [qualifiers["D"][0], qualifiers["C"][1]],
            ]
            tournament["stage"] = "quarterfinals"
        return
    winners = []
    for home_id, away_id in tournament["knockout_fixtures"]:
        home_goals, away_goals = cup_match(state, home_id, away_id, knockout=True)
        winner = home_id if home_goals > away_goals else away_id
        losers = [away_id if winner == home_id else home_id]
        winners.append(winner)
        add_country_points(state, winner, 2 if tournament["stage"] == "quarterfinals" else 1)
        print(f"Avrupa elemesi: {club_name(state, home_id)} {home_goals} - {away_goals} {club_name(state, away_id)} | Tur atladı: {club_name(state, winner)}")
    if tournament["stage"] == "quarterfinals":
        random.shuffle(winners)
        tournament["knockout_fixtures"] = [[winners[0], winners[1]], [winners[2], winners[3]]]
        tournament["stage"] = "semifinals"
    elif tournament["stage"] == "semifinals":
        tournament["knockout_fixtures"] = [[winners[0], winners[1]]]
        tournament["stage"] = "final"
    else:
        champion_id = winners[0]
        tournament["champion"] = champion_id
        tournament["stage"] = "complete"
        add_country_points(state, champion_id, 3)
        state["country_results"][str(state["season"])] = dict(tournament["country_points"])
        state["champions_history"].append({"season": state["season"], "champion": champion_id})
        print(f"Şampiyonlar Ligi şampiyonu: {club_name(state, champion_id)}")


def show_table(world, state, league_id=None):
    league_id = league_id or user_club(state)["league_id"]
    league = current_league(world, league_id)
    print(f"\n{league['name']} | Sezon {state['season']} | Hafta {state['week']}/14")
    print(" Sıra  Takım                         O   G   B   M   AV  P")
    for rank, (club_id, row) in enumerate(ordered_table(state, league_id), 1):
        name = club_name(state, club_id)
        print(f" {rank:>3}   {name:<27.27} {row['played']:>2} {row['won']:>3} {row['drawn']:>3} {row['lost']:>3} {row['gf'] - row['ga']:>4} {row['points']:>3}")


def show_coefficients(world, state):
    print("\nÜlke katsayıları | İlk 4 ülke 2, diğer ülkeler 1 Şampiyonlar Ligi takımı gönderir")
    for rank, (country, coefficient) in enumerate(coefficient_ranking(world, state), 1):
        slots = 2 if rank <= 4 else 1
        print(f"{rank:>2}. {country['name']:<18} {coefficient:>6.2f} puan | {slots} kontenjan")


def show_champions_league(world, state):
    tournament = state["champions_league"]
    stages = {"groups": "Grup aşaması", "quarterfinals": "Çeyrek finaller", "semifinals": "Yarı finaller", "final": "Final", "complete": "Tamamlandı"}
    print(f"\nŞampiyonlar Ligi {tournament['season']} | {stages[tournament['stage']]}")
    if tournament["stage"] == "complete":
        print(f"Şampiyon: {club_name(state, tournament['champion'])}")
    if tournament["stage"] == "groups":
        for letter, table in tournament["group_tables"].items():
            print(f"\nGrup {letter}")
            ordered = sorted(table.items(), key=lambda row: (row[1]["points"], row[1]["gf"] - row[1]["ga"], row[1]["gf"]), reverse=True)
            for rank, (club_id, row) in enumerate(ordered, 1):
                print(f"{rank}. {club_name(state, club_id):<25} {row['played']} maç  {row['points']} puan  AV {row['gf'] - row['ga']}")
    elif tournament["stage"] != "complete":
        for home_id, away_id in tournament["knockout_fixtures"]:
            print(f"{club_name(state, home_id)} - {club_name(state, away_id)}")
    if tournament["country_points"]:
        earned = sorted(tournament["country_points"].items(), key=lambda item: item[1], reverse=True)
        print("\nBu sezon kıta puanı: " + " | ".join(f"{next(country['name'] for country in world['countries'] if country['id'] == country_id)} {points}" for country_id, points in earned[:5]))


def show_squad(state):
    club = user_club(state)
    print(f"\n{club['name']} kadrosu | Bütçe: {club['budget']:,} TL")
    print(" No  Poz  Oyuncu                         Yaş  GEN  POT  FIT  MOR  G  A       Değer")
    players = sorted(club["squad"], key=lambda item: (-item["rating"], item["position"]))
    for index, player in enumerate(players, 1):
        print(f" {index:>2}  {player['position']:<3}  {player['name']:<28.28} {player['age']:>3} {player['rating']:>4} {player['potential']:>4} {player['fitness']:>4} {player['morale']:>4} {player['goals']:>2} {player['assists']:>2} {player['value']:>11,}")


def team_rating(club):
    squad = sorted(club["squad"], key=lambda player: player["rating"], reverse=True)[:11]
    if not squad:
        return 20
    return sum(player["rating"] * (0.75 + player["fitness"] / 400) for player in squad) / len(squad)


def simulate_score(home, away):
    strength_difference = team_rating(home) - team_rating(away) + 3
    home_average = max(0.35, min(2.4, 1.25 + strength_difference / 35))
    away_average = max(0.25, min(2.0, 1.05 - strength_difference / 40))
    weights = [0.18, 0.38, 0.27, 0.12, 0.05]
    home_weights = [weight * (1.55 / home_average) ** goals for goals, weight in enumerate(weights)]
    away_weights = [weight * (1.15 / away_average) ** goals for goals, weight in enumerate(weights)]
    return random.choices(range(5), weights=home_weights)[0], random.choices(range(5), weights=away_weights)[0]


def update_table(table, home_id, away_id, home_goals, away_goals):
    home, away = table[home_id], table[away_id]
    home["played"] += 1
    away["played"] += 1
    home["gf"] += home_goals
    home["ga"] += away_goals
    away["gf"] += away_goals
    away["ga"] += home_goals
    if home_goals > away_goals:
        home["won"] += 1
        home["points"] += 3
        away["lost"] += 1
    elif home_goals < away_goals:
        away["won"] += 1
        away["points"] += 3
        home["lost"] += 1
    else:
        home["drawn"] += 1
        away["drawn"] += 1
        home["points"] += 1
        away["points"] += 1


def record_match(home, away, home_goals, away_goals):
    for club, scored, conceded in ((home, home_goals, away_goals), (away, away_goals, home_goals)):
        squad = club["squad"]
        weights = [3 if player["position"] in ("SF", "SNT", "KY") else 2 if player["position"] in ("OS", "OOS") else 1 for player in squad]
        for _ in range(scored):
            scorer = random.choices(squad, weights=weights)[0]
            scorer["goals"] += 1
            assist_options = [player for player in squad if player["id"] != scorer["id"]]
            if assist_options:
                random.choice(assist_options)["assists"] += 1
        morale_change = 2 if scored > conceded else -2 if scored < conceded else 1
        for player in squad:
            player["morale"] = max(0, min(100, player["morale"] + morale_change))


def play_week(world, state):
    state["week"] += 1
    user_id = state["user_club"]
    user_match = None
    for league in world["leagues"]:
        league_id = league["id"]
        for home_id, away_id in state["schedules"][league_id][state["week"] - 1]:
            home, away = state["clubs"][home_id], state["clubs"][away_id]
            home_goals, away_goals = simulate_score(home, away)
            update_table(state["tables"][league_id], home_id, away_id, home_goals, away_goals)
            record_match(home, away, home_goals, away_goals)
            if user_id in (home_id, away_id):
                user_match = (home_id, away_id, home_goals, away_goals)
            home["budget"] += 45000 + home_goals * 18000
            away["budget"] += 25000 + away_goals * 12000
            for club in (home, away):
                for player in club["squad"]:
                    player["fitness"] = max(45, player["fitness"] - random.randint(2, 6))
    club = user_club(state)
    club["budget"] -= sum(player["wage"] for player in club["squad"])
    for player in club["squad"]:
        player["fitness"] = min(100, player["fitness"] + random.randint(4, 8))
    home_id, away_id, home_goals, away_goals = user_match
    print(f"\nHafta {state['week']}: {club_name(state, home_id)} {home_goals} - {away_goals} {club_name(state, away_id)}")
    show_table(world, state)
    advance_champions_league(state)
    if state["week"] == 14:
        finish_season(world, state)


def finish_season(world, state):
    all_league_ids = [league["id"] for league in world["leagues"]]
    placements = {league["id"]: [club_id for club_id, _ in ordered_table(state, league["id"])] for league in world["leagues"]}
    moves = {}
    national_champions = {}
    for country in world["countries"]:
        leagues = country_leagues(world, country["id"])
        league_ids = [league["id"] for league in leagues]
        national_champions[country["id"]] = placements[league_ids[0]][0]
        state["previous_league_places"][country["id"]] = list(placements[league_ids[0]])
        for index, league_id in enumerate(league_ids):
            if index > 0:
                for club_id in placements[league_id][:2]:
                    moves[club_id] = league_ids[index - 1]
            if index < len(league_ids) - 1:
                for club_id in placements[league_id][-2:]:
                    moves[club_id] = league_ids[index + 1]
    user_country = user_club(state)["country_id"]
    champion_id = national_champions[user_country]
    state["history"].append({"season": state["season"], "national_champions": national_champions})
    print(f"\n{state['season']} sezonu tamamlandı. {next(country['name'] for country in world['countries'] if country['id'] == user_country)} şampiyonu: {club_name(state, champion_id)}")
    for club_id, league_id in moves.items():
        state["clubs"][club_id]["league_id"] = league_id
        print(f"Yükselme/düşme: {club_name(state, club_id)} -> {current_league(world, league_id)['name']}")
    state["season"] += 1
    state["week"] = 0
    for league_id in all_league_ids:
        club_ids = [club_id for club_id, club in state["clubs"].items() if club["league_id"] == league_id]
        state["tables"][league_id] = blank_table(club_ids)
        state["schedules"][league_id] = make_schedule(club_ids)
    for club in state["clubs"].values():
        for player in club["squad"]:
            player["age"] += 1
            player["fitness"] = min(100, player["fitness"] + 25)
    state["champions_league"] = start_champions_league(world, state)


def train_team(state):
    club = user_club(state)
    print("\nAntrenman seç: 1) Teknik  2) Fizik  3) Taktik")
    choice = input("> ").strip()
    if choice not in TRAINING_AREAS:
        print("Geçersiz antrenman seçimi.")
        return
    area = TRAINING_AREAS[choice]
    eligible = [player for player in club["squad"] if player["rating"] < player["potential"]]
    if not eligible:
        print("Gelişime açık oyuncu kalmadı.")
        return
    player = min(eligible, key=lambda item: (item["rating"] / max(1, item["potential"]), -item["potential"]))
    player["fitness"] = max(45, player["fitness"] - 4)
    player["morale"] = min(100, player["morale"] + 2)
    if random.random() < (0.55 if player["age"] < 25 else 0.28):
        player["rating"] += 1
        player["value"] = player["rating"] ** 2 * 850
        print(f"{player['name']} {area} antrenmanında gelişti: GEN {player['rating']} / POT {player['potential']}.")
    else:
        print(f"{player['name']} {area} çalıştı. Kondisyonu azaldı; gelişim için düzenli antrenman gerekli.")


def academy(state):
    club = user_club(state)
    cost = 180000
    if len(club["squad"]) >= 25:
        print("Kadro 25 oyuncu sınırında. Önce oyuncu sat.")
        return
    if club["budget"] < cost:
        print("Altyapı denemesi için bütçe yetersiz (180.000 TL).")
        return
    club["budget"] -= cost
    position = random.choice(["KL", "STP", "SLB", "SĞB", "DOS", "OS", "OOS", "KY", "SNT", "SF"])
    prospect = new_player(position, max(24, club["strength"] - 4), youth=True)
    prospect["value"] = prospect["rating"] ** 2 * 650
    club["squad"].append(prospect)
    print(f"Altyapıdan {prospect['age']} yaşındaki {prospect['name']} ({position}) A takıma yükseldi. GEN {prospect['rating']}, POT {prospect['potential']}.")


def refresh_market(state):
    if not state["market"] or random.random() < 0.35:
        state["market"] = [new_player(random.choice(POSITIONS), random.randint(28, 72)) for _ in range(8)]
    print("\nTransfer pazarı")
    for index, player in enumerate(state["market"], 1):
        print(f"{index}. {player['position']} {player['name']} | {player['age']} yaş | GEN {player['rating']} | {player['value']:,} TL | Maaş {player['wage']:,}/hafta")
    choice = input("Transfer etmek için numara, çıkmak için Enter: ").strip()
    if not choice:
        return
    if not choice.isdigit() or not 1 <= int(choice) <= len(state["market"]):
        print("Geçersiz seçim.")
        return
    club = user_club(state)
    if len(club["squad"]) >= 25:
        print("Kadro 25 oyuncu sınırında.")
        return
    player = state["market"][int(choice) - 1]
    if club["budget"] < player["value"]:
        print("Transfer bütçesi yetersiz.")
        return
    club["budget"] -= player["value"]
    player["morale"] = 75
    club["squad"].append(player)
    state["market"].pop(int(choice) - 1)
    print(f"{player['name']} {player['value']:,} TL bonservisle transfer edildi.")


def sell_player(state):
    club = user_club(state)
    if len(club["squad"]) <= 11:
        print("Sahaya çıkmak için kadroda en az 11 oyuncu kalmalı.")
        return
    show_squad(state)
    choice = input("Satılacak oyuncu numarası (Enter ile vazgeç): ").strip()
    if not choice:
        return
    players = sorted(club["squad"], key=lambda item: (-item["rating"], item["position"]))
    if not choice.isdigit() or not 1 <= int(choice) <= len(players):
        print("Geçersiz oyuncu numarası.")
        return
    player = players[int(choice) - 1]
    club["squad"].remove(player)
    club["budget"] += player["value"]
    print(f"{player['name']} {player['value']:,} TL karşılığında satıldı.")


def status(world, state):
    club = user_club(state)
    league = current_league(world, club["league_id"])
    row = state["tables"][club["league_id"]][club["id"]]
    wages = sum(player["wage"] for player in club["squad"])
    print(f"\n{club['name']} | {league['name']} | Sezon {state['season']}, Hafta {state['week']}/14")
    print(f"Bütçe: {club['budget']:,} TL | Haftalık maaş: {wages:,} TL | Kadro: {len(club['squad'])} | Takım gücü: {team_rating(club):.1f}")
    print(f"Lig puanı: {row['points']} | Galibiyet {row['won']} - Beraberlik {row['drawn']} - Mağlubiyet {row['lost']}")


def choose_club(world):
    print("\nYeni kariyer için ülke seç:")
    for index, country in enumerate(world["countries"], 1):
        print(f"{index:>2}. {country['name']}")
    while True:
        choice = input("Ülke numarası: ").strip()
        if choice.isdigit() and 1 <= int(choice) <= len(world["countries"]):
            country = world["countries"][int(choice) - 1]
            top_league = country_leagues(world, country["id"])[0]
            print(f"\n{country['name']} kulüpleri")
            for club_index, club in enumerate(top_league["clubs"], 1):
                print(f"{club_index:>2}. {club['name']:<26} Güç {club['strength']:>2} | Bütçe {club['budget']:,} TL")
            while True:
                club_choice = input("Kulüp numarası: ").strip()
                if club_choice.isdigit() and 1 <= int(club_choice) <= len(top_league["clubs"]):
                    return top_league["clubs"][int(club_choice) - 1]["id"]
                print("Listeden geçerli bir numara gir.")
        print("Listeden geçerli bir ülke numarası gir.")


def main():
    world = load_world()
    print(f"=== {world['title']} ===")
    if SAVE_FILE.exists() and input("Kayıt bulundu. Devam et (D) / Yeni kariyer (Y): ").strip().lower() != "y":
        with SAVE_FILE.open(encoding="utf-8") as file:
            state = upgrade_save(world, json.load(file))
    else:
        state = create_career(world, choose_club(world))
    while True:
        status(world, state)
        print("\n1) Kadro  2) Lig tablosu  3) Antrenman  4) Altyapı  5) Transfer pazarı")
        print("6) Oyuncu sat  7) Haftayı ilerlet  8) Ligler  9) Şampiyonlar Ligi  10) Ülke puanları  11) Kaydet ve çık")
        choice = input("> ").strip()
        if choice == "1":
            show_squad(state)
        elif choice == "2":
            show_table(world, state)
        elif choice == "3":
            train_team(state)
        elif choice == "4":
            academy(state)
        elif choice == "5":
            refresh_market(state)
        elif choice == "6":
            sell_player(state)
        elif choice == "7":
            play_week(world, state)
        elif choice == "8":
            for index, country in enumerate(world["countries"], 1):
                print(f"{index}. {country['name']}")
            country_choice = input("Ülke numarası: ").strip()
            if country_choice.isdigit() and 1 <= int(country_choice) <= len(world["countries"]):
                country = world["countries"][int(country_choice) - 1]
                leagues = country_leagues(world, country["id"])
                for index, league in enumerate(leagues, 1):
                    print(f"{index}. {league['name']}")
                league_choice = input("Lig numarası: ").strip()
                if league_choice.isdigit() and 1 <= int(league_choice) <= len(leagues):
                    show_table(world, state, leagues[int(league_choice) - 1]["id"])
        elif choice == "9":
            show_champions_league(world, state)
        elif choice == "10":
            show_coefficients(world, state)
        elif choice == "11":
            save_game(state)
            print(f"Kariyer kaydedildi: {SAVE_FILE.name}")
            break
        else:
            print("Geçersiz seçim.")


if __name__ == "__main__":
    main()