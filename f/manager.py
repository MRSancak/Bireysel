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
TRAINING_AREAS = {
    "1": ("Teknik", ("passing", "dribbling")),
    "2": ("Fizik", ("pace", "stamina", "physical")),
    "3": ("Şut", ("shooting",)),
    "4": ("Defans", ("defending", "physical")),
    "5": ("Taktik", ("passing", "defending", "stamina")),
}
FORMATIONS = {
    "1": ("4-4-2", (1, 4, 4, 2), ["KL", "SĞB", "SLB", "STP", "STP", "DOS", "OS", "OS", "KY", "SNT", "SF"]),
    "2": ("4-3-3", (1, 4, 3, 3), ["KL", "SĞB", "SLB", "STP", "STP", "DOS", "OS", "OOS", "KY", "SNT", "KY"]),
    "3": ("4-2-3-1", (1, 4, 5, 1), ["KL", "SĞB", "SLB", "STP", "STP", "DOS", "DOS", "KY", "OOS", "KY", "SNT"]),
    "4": ("3-5-2", (1, 3, 5, 2), ["KL", "STP", "STP", "STP", "SĞB", "SLB", "DOS", "OS", "OOS", "SNT", "SF"]),
    "5": ("3-4-3", (1, 3, 4, 3), ["KL", "SĞB", "STP", "STP", "STP", "SLB", "DOS", "OS", "KY", "SNT", "KY"]),
    "6": ("4-1-4-1", (1, 4, 5, 1), ["KL", "SĞB", "SLB", "STP", "STP", "DOS", "KY", "OS", "OOS", "KY", "SNT"]),
    "7": ("4-5-1", (1, 4, 5, 1), ["KL", "SĞB", "SLB", "STP", "STP", "KY", "DOS", "OS", "OOS", "KY", "SNT"]),
    "8": ("4-3-2-1", (1, 4, 5, 1), ["KL", "SĞB", "SLB", "STP", "STP", "DOS", "OS", "OS", "OOS", "OOS", "SNT"]),
    "9": ("4-2-2-2", (1, 4, 4, 2), ["KL", "SĞB", "SLB", "STP", "STP", "DOS", "DOS", "OOS", "OOS", "SNT", "SF"]),
    "10": ("4-1-2-1-2", (1, 4, 4, 2), ["KL", "SĞB", "SLB", "STP", "STP", "DOS", "OS", "OS", "OOS", "SNT", "SF"]),
    "11": ("5-3-2", (1, 5, 3, 2), ["KL", "SĞB", "STP", "STP", "STP", "SLB", "DOS", "OS", "OOS", "SNT", "SF"]),
    "12": ("5-4-1", (1, 5, 4, 1), ["KL", "SĞB", "STP", "STP", "STP", "SLB", "KY", "DOS", "OS", "OOS", "SNT"]),
    "13": ("3-4-2-1", (1, 3, 6, 1), ["KL", "STP", "STP", "STP", "SĞB", "SLB", "DOS", "OS", "OOS", "OOS", "SNT"]),
}
MENTALITIES = {"1": ("Temkinli", 0.97), "2": ("Dengeli", 1.0), "3": ("Hücum", 1.025)}
PRESSING = {"1": ("Düşük", 0.985), "2": ("Normal", 1.0), "3": ("Yüksek", 1.02)}
TEMPOS = {"1": ("Yavaş", 0.99), "2": ("Normal", 1.0), "3": ("Hızlı", 1.015)}
PASSING_STYLES = {"1": ("Kısa pas", 0.995), "2": ("Dengeli", 1.0), "3": ("Direkt", 1.005)}
WIDTHS = {"1": ("Dar", 0.995), "2": ("Dengeli", 1.0), "3": ("Geniş", 1.005)}
DEFENSIVE_LINES = {"1": ("Derin", 0.995), "2": ("Normal", 1.0), "3": ("Önde", 1.005)}
MARKING = {"1": ("Alan", 1.0), "2": ("Adam", 1.005)}
TRANSITIONS = {"1": ("Topa sahip ol", 0.995), "2": ("Dengeli", 1.0), "3": ("Kontra", 1.005)}
POSITION_LABELS = {
    "KL": "Kaleci", "SĞB": "Sağ bek", "SLB": "Sol bek", "STP": "Stoper",
    "DOS": "Ön libero", "OS": "Merkez orta", "OOS": "10 numara",
    "KY": "Kanat", "SNT": "Santrafor", "SF": "Forvet",
}
POSITION_ORDER = ["KL", "SĞB", "SLB", "STP", "DOS", "OS", "OOS", "KY", "SNT", "SF"]
PLAYER_ATTRIBUTES = {
    "shooting": "Şut", "pace": "Hız", "stamina": "Dayanıklılık",
    "passing": "Pas", "dribbling": "Dribling", "physical": "Fizik", "defending": "Defans",
}
ATTRIBUTE_BONUSES = {
    "KL": {"defending": 14, "physical": 5, "passing": 1, "stamina": 1, "shooting": -18, "pace": -8, "dribbling": -12},
    "STP": {"defending": 12, "physical": 8, "stamina": 4, "pace": -1, "shooting": -7, "dribbling": -3},
    "SĞB": {"defending": 5, "pace": 7, "stamina": 7, "passing": 3, "dribbling": 3, "physical": 2},
    "SLB": {"defending": 5, "pace": 7, "stamina": 7, "passing": 3, "dribbling": 3, "physical": 2},
    "DOS": {"defending": 8, "passing": 5, "physical": 3, "stamina": 3},
    "OS": {"passing": 7, "dribbling": 4, "stamina": 4, "defending": 1},
    "OOS": {"shooting": 4, "passing": 7, "dribbling": 8, "pace": 2, "defending": -3},
    "KY": {"pace": 10, "dribbling": 9, "shooting": 3, "passing": 2, "defending": -7},
    "SNT": {"shooting": 13, "physical": 5, "pace": 2, "defending": -8},
    "SF": {"shooting": 8, "physical": 7, "stamina": 2, "defending": -5},
}
ATTRIBUTE_WEIGHTS = {
    "KL": {"shooting": 0.04, "pace": 0.06, "stamina": 0.1, "passing": 0.13, "dribbling": 0.04, "physical": 0.17, "defending": 0.46},
    "DEF": {"shooting": 0.05, "pace": 0.12, "stamina": 0.14, "passing": 0.1, "dribbling": 0.06, "physical": 0.2, "defending": 0.33},
    "MID": {"shooting": 0.12, "pace": 0.1, "stamina": 0.15, "passing": 0.2, "dribbling": 0.16, "physical": 0.1, "defending": 0.17},
    "ATT": {"shooting": 0.25, "pace": 0.17, "stamina": 0.1, "passing": 0.1, "dribbling": 0.17, "physical": 0.15, "defending": 0.06},
}
FACILITIES = {
    "1": ("Antrenman merkezi", "training", 350000),
    "2": ("Altyapı akademisi", "academy", 300000),
    "3": ("Sağlık ekibi", "medical", 280000),
    "4": ("Scouting ağı", "scouting", 250000),
}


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
    attributes = {
        attribute: max(10, min(95, int(random.gauss(rating + ATTRIBUTE_BONUSES.get(position, {}).get(attribute, 0), 8))))
        for attribute in PLAYER_ATTRIBUTES
    }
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
        "contract_years": random.randint(1, 4),
        "goals": 0,
        "assists": 0,
        "injury_weeks": 0,
        "attributes": attributes,
        "appearances": 0,
        "clean_sheets": 0,
        "yellow_cards": 0,
        "red_cards": 0,
        "season_yellows": 0,
        "suspension_weeks": 0,
        "player_of_match": 0,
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
            club["stadium_capacity"] = max(4500, int(club["strength"] * 520 + 10000))
            club["ticket_price"] = max(100, int(club["strength"] * 4))
            club["weekly_sponsorship"] = max(12000, club["strength"] ** 2 * 20)
            club["facilities"] = {"training": 1, "academy": 1, "medical": 1, "scouting": 1}
            club["board_confidence"] = 65
            club["season_revenue"] = 0
            club["season_wages"] = 0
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
    ensure_management_data(club)
    print(f"\n{club['name']} kadrosu | Bütçe: {club['budget']:,} TL")
    print(f"Taktik: {club['formation']} | {club['mentality']} | {club['pressing']} pres | {club['tempo']} tempo")
    starters = set(club["lineup"])
    print(" No XI ROL Pozisyon    Oyuncu                    Yaş GEN POT FIT MOR SAK CEZA KART ŞUT HIZ DAY PAS DRI FİZ DEF MAÇ  G  A Değer")
    players = sorted(club["squad"], key=lambda item: squad_sort_key(club, item))
    for index, player in enumerate(players, 1):
        flag = "XI" if player["id"] in starters else "--"
        injury = f"{player.get('injury_weeks', 0)}h" if player.get("injury_weeks", 0) else "-"
        suspension = f"{player.get('suspension_weeks', 0)}h" if player.get("suspension_weeks", 0) else "-"
        cards = f"{player['yellow_cards']}s/{player['red_cards']}k"
        assignments = {"captain": "K", "penalty": "P", "free_kick": "S", "corner": "D"}
        role_mark = "/".join(mark for key, mark in assignments.items() if club["team_roles"].get(key) == player["id"]) or "-"
        position = POSITION_LABELS.get(player["position"], player["position"])
        attributes = player["attributes"]
        print(f"{index:>3} {flag:<2} {role_mark:<5} {position:<11.11} {player['name']:<24.24} {player['age']:>3} {player['rating']:>3} {player['potential']:>3} {player['fitness']:>3} {player['morale']:>3} {injury:>3} {suspension:>4} {cards:>5} {attributes['shooting']:>3} {attributes['pace']:>3} {attributes['stamina']:>3} {attributes['passing']:>3} {attributes['dribbling']:>3} {attributes['physical']:>3} {attributes['defending']:>3} {player['appearances']:>4} {player['goals']:>2} {player['assists']:>2} {player['value']:>9,}")


def show_player_profile(player):
    attributes = ensure_player_attributes(player)
    position = POSITION_LABELS.get(player["position"], player["position"])
    availability = f"Sakat: {player['injury_weeks']} hafta" if player["injury_weeks"] else f"Cezalı: {player['suspension_weeks']} hafta" if player["suspension_weeks"] else "Oynayabilir"
    print(f"\n{player['name']} | {position} | Yaş {player['age']} | GEN {player['rating']} | POT {player['potential']}")
    print(f"Şut {attributes['shooting']} | Hız {attributes['pace']} | Dayanıklılık {attributes['stamina']} | Pas {attributes['passing']} | Dribling {attributes['dribbling']} | Fizik {attributes['physical']} | Defans {attributes['defending']}")
    print(f"Kondisyon {player['fitness']} | Moral {player['morale']} | {availability}")
    print(f"Maç {player['appearances']} | Gol {player['goals']} | Asist {player['assists']} | Clean sheet {player['clean_sheets']} | Maçın oyuncusu {player['player_of_match']}")
    print(f"Sarı kart {player['yellow_cards']} | Kırmızı kart {player['red_cards']} | Değer {player['value']:,} TL | Maaş {player['wage']:,} TL/hafta")
    print(f"Sözleşme: {player['contract_years']} sezon")


def formation_details(club):
    return next((details for details in FORMATIONS.values() if details[0] == club.get("formation")), FORMATIONS["1"])


def squad_sort_key(club, player):
    position_order = formation_details(club)[2]
    try:
        slot = position_order.index(player["position"])
    except ValueError:
        slot = len(position_order) + POSITION_ORDER.index(player["position"]) if player["position"] in POSITION_ORDER else len(position_order) + len(POSITION_ORDER)
    starter_rank = 0 if player["id"] in club.get("lineup", []) else 1
    return starter_rank, slot, -player["rating"], player["name"]


def attribute_group(position):
    if position == "KL":
        return "KL"
    if position in ("STP", "SLB", "SĞB"):
        return "DEF"
    if position in ("DOS", "OS", "OOS"):
        return "MID"
    return "ATT"


def ensure_player_attributes(player):
    attributes = player.setdefault("attributes", {})
    position = player.get("position", "OS")
    rating = player.get("rating", 50)
    for attribute in PLAYER_ATTRIBUTES:
        baseline = rating + ATTRIBUTE_BONUSES.get(position, {}).get(attribute, 0)
        attributes.setdefault(attribute, max(10, min(95, int(random.gauss(baseline, 8)))))
    player.setdefault("appearances", 0)
    player.setdefault("clean_sheets", 0)
    player.setdefault("yellow_cards", 0)
    player.setdefault("red_cards", 0)
    player.setdefault("season_yellows", 0)
    player.setdefault("suspension_weeks", 0)
    player.setdefault("player_of_match", 0)
    player.setdefault("contract_years", 1)
    return attributes


def calculate_player_rating(player):
    attributes = ensure_player_attributes(player)
    weights = ATTRIBUTE_WEIGHTS[attribute_group(player.get("position", "OS"))]
    return round(sum(attributes[name] * weights[name] for name in PLAYER_ATTRIBUTES))


def player_match_rating(player):
    base = player.get("rating", 50) * 0.35 + calculate_player_rating(player) * 0.65
    fitness = player.get("fitness", 100)
    morale = player.get("morale", 70)
    return base * (0.72 + fitness / 400) * (0.9 + morale / 1000)


def best_eleven(club):
    available = [player for player in club["squad"] if player.get("injury_weeks", 0) == 0 and player.get("suspension_weeks", 0) == 0]
    selected = []
    role_groups = {
        "KL": {"KL"},
        "SĞB": {"SĞB", "SLB", "STP"}, "SLB": {"SLB", "SĞB", "STP"},
        "STP": {"STP", "SĞB", "SLB"},
        "DOS": {"DOS", "OS", "OOS"}, "OS": {"OS", "DOS", "OOS"}, "OOS": {"OOS", "OS", "DOS"},
        "KY": {"KY", "SF", "SNT"}, "SNT": {"SNT", "SF", "KY"}, "SF": {"SF", "SNT", "KY"},
    }
    for role in formation_details(club)[2]:
        candidates = [player for player in available if player["position"] == role]
        if not candidates:
            candidates = [player for player in available if player["position"] in role_groups.get(role, set())]
        if not candidates:
            candidates = available
        if candidates:
            player = max(candidates, key=lambda item: (item["rating"], item["fitness"], item["morale"]))
            selected.append(player)
            available.remove(player)
    return selected


def suggested_team_roles(club):
    candidates = best_eleven(club)
    if not candidates:
        return {"captain": None, "penalty": None, "free_kick": None, "corner": None}
    return {
        "captain": max(candidates, key=lambda p: p["attributes"]["stamina"] + p["attributes"]["passing"] + p["attributes"]["physical"])["id"],
        "penalty": max(candidates, key=lambda p: p["attributes"]["shooting"])["id"],
        "free_kick": max(candidates, key=lambda p: p["attributes"]["shooting"] + p["attributes"]["passing"])["id"],
        "corner": max(candidates, key=lambda p: p["attributes"]["passing"] + p["attributes"]["dribbling"])["id"],
    }


def ensure_management_data(club):
    club.setdefault("formation", "4-4-2")
    club.setdefault("mentality", "Dengeli")
    club.setdefault("pressing", "Normal")
    club.setdefault("tempo", "Normal")
    club.setdefault("passing_style", "Dengeli")
    club.setdefault("width", "Dengeli")
    club.setdefault("defensive_line", "Normal")
    club.setdefault("marking", "Alan")
    club.setdefault("transition", "Dengeli")
    club.setdefault("stadium_capacity", max(4500, int(club.get("strength", 40) * 520 + 10000)))
    club.setdefault("ticket_price", max(100, int(club.get("strength", 40) * 4)))
    club.setdefault("weekly_sponsorship", max(12000, club.get("strength", 40) ** 2 * 20))
    club.setdefault("board_confidence", 65)
    club.setdefault("season_revenue", 0)
    club.setdefault("season_wages", 0)
    club.setdefault("facilities", {"training": 1, "academy": 1, "medical": 1, "scouting": 1})
    for player in club["squad"]:
        player.setdefault("injury_weeks", 0)
        ensure_player_attributes(player)
    valid_ids = {player["id"] for player in club["squad"]}
    lineup = [player_id for player_id in club.get("lineup", []) if player_id in valid_ids]
    if not lineup:
        lineup = [player["id"] for player in best_eleven(club)]
    club["lineup"] = lineup[:11]
    valid_lineup = set(club["lineup"])
    defaults = suggested_team_roles(club)
    roles = club.setdefault("team_roles", {})
    for role, player_id in defaults.items():
        if roles.get(role) not in valid_lineup:
            roles[role] = player_id


def manage_team_roles(state):
    club = user_club(state)
    ensure_management_data(club)
    roles = [("1", "Kaptan", "captain"), ("2", "Penaltıcı", "penalty"), ("3", "Serbest vuruş", "free_kick"), ("4", "Korner", "corner")]
    players = sorted(club["squad"], key=lambda player: squad_sort_key(club, player))
    show_squad(state)
    for key, label, role in roles:
        current = next((player["name"] for player in players if player["id"] == club["team_roles"].get(role)), "Otomatik")
        print(f"{key}) {label} | Mevcut: {current}")
    print("Rol seçmek için görev numarası, geri dönmek için Enter")
    selected_role = input("> ").strip()
    mapping = {key: (label, role) for key, label, role in roles}
    if selected_role not in mapping:
        return
    label, role = mapping[selected_role]
    player_choice = input(f"{label} olacak oyuncu numarası: ").strip()
    if not player_choice.isdigit() or not 1 <= int(player_choice) <= len(players):
        print("Geçersiz oyuncu numarası.")
        return
    player = players[int(player_choice) - 1]
    if player["injury_weeks"] or player["suspension_weeks"]:
        print("Sakat veya cezalı oyuncuya görev verilemez.")
        return
    club["team_roles"][role] = player["id"]
    print(f"{player['name']} takımın {label.lower()} sorumlusu oldu.")


def starting_eleven(club):
    ensure_management_data(club)
    players = {player["id"]: player for player in club["squad"]}
    starters = [players[player_id] for player_id in club["lineup"] if player_id in players and players[player_id]["injury_weeks"] == 0 and players[player_id]["suspension_weeks"] == 0]
    selected_ids = {player["id"] for player in starters}
    reserves = [player for player in best_eleven(club) if player["id"] not in selected_ids]
    reserves.extend(sorted(
        (player for player in club["squad"] if player["id"] not in selected_ids and player not in reserves and player["injury_weeks"] == 0 and player["suspension_weeks"] == 0),
        key=lambda player: player["rating"], reverse=True,
    ))
    return (starters + reserves)[:11]


def manage_squad(state):
    club = user_club(state)
    ensure_management_data(club)
    while True:
        show_squad(state)
        print("\nNumara: ilk 11'e al/çıkar | A: en iyi 11 | P: oyuncu profili | Enter: geri")
        choice = input("> ").strip().lower()
        if not choice:
            if len(club["lineup"]) < 11:
                print("Kadrodan çıkmadan önce ilk 11'i 11 oyuncuya tamamla.")
                continue
            return
        if choice == "a":
            available = [player for player in club["squad"] if player["injury_weeks"] == 0 and player["suspension_weeks"] == 0]
            if len(available) < 11:
                print("İlk 11 için en az 11 sağlıklı oyuncu gerekli.")
                continue
            club["lineup"] = [player["id"] for player in best_eleven(club)]
            print("Dizilişe rol uyumuyla en iyi sağlıklı 11 oyuncu seçildi.")
            continue
        players = sorted(club["squad"], key=lambda item: squad_sort_key(club, item))
        if choice == "p":
            player_choice = input("Profilini görmek için oyuncu numarası: ").strip()
            if player_choice.isdigit() and 1 <= int(player_choice) <= len(players):
                show_player_profile(players[int(player_choice) - 1])
            else:
                print("Geçersiz oyuncu numarası.")
            input("Kadroya dönmek için Enter: ")
            continue
        if not choice.isdigit() or not 1 <= int(choice) <= len(players):
            print("Geçersiz oyuncu numarası.")
            continue
        player = players[int(choice) - 1]
        if player["injury_weeks"]:
            print(f"{player['name']} sakat ve ilk 11'e alınamaz.")
            continue
        if player["suspension_weeks"]:
            print(f"{player['name']} cezalı ve ilk 11'e alınamaz.")
            continue
        if player["id"] in club["lineup"]:
            club["lineup"].remove(player["id"])
        elif len(club["lineup"]) >= 11:
            print("İlk 11 dolu. Önce çıkarmak istediğin oyuncuyu seç.")
        else:
            club["lineup"].append(player["id"])


def manage_tactics(state):
    club = user_club(state)
    ensure_management_data(club)
    print(f"\nAktif taktik: {club['formation']} | {club['mentality']} | {club['pressing']} pres | {club['tempo']} tempo")
    print("Diziliş seç:")
    for key, details in FORMATIONS.items():
        print(f"{key:>2}) {details[0]}")
    choice = input("> ").strip()
    if choice in FORMATIONS:
        club["formation"] = FORMATIONS[choice][0]
    settings = [
        ("Zihniyet", "mentality", MENTALITIES),
        ("Pres", "pressing", PRESSING),
        ("Tempo", "tempo", TEMPOS),
        ("Pas stili", "passing_style", PASSING_STYLES),
        ("Hücum genişliği", "width", WIDTHS),
        ("Savunma çizgisi", "defensive_line", DEFENSIVE_LINES),
        ("Markaj", "marking", MARKING),
        ("Top geçişi", "transition", TRANSITIONS),
    ]
    for label, field, options in settings:
        print(f"{label} (mevcut: {club[field]}): " + "  ".join(f"{key}) {name}" for key, (name, _) in options.items()))
        choice = input("> ").strip()
        if choice in options:
            club[field] = options[choice][0]
    print(f"Taktikler kaydedildi: {club['formation']} | {club['mentality']} | pres {club['pressing']} | tempo {club['tempo']} | {club['passing_style']} | {club['width']} oyun | {club['defensive_line']} savunma | {club['marking']} markaj | {club['transition']}")


def team_rating(club):
    squad = starting_eleven(club)
    if not squad:
        return 20
    required_roles = {}
    selected_roles = {}
    for role in formation_details(club)[2]:
        required_roles[role] = required_roles.get(role, 0) + 1
    for player in squad:
        role = player["position"]
        selected_roles[role] = selected_roles.get(role, 0) + 1
    matched_roles = sum(min(required, selected_roles.get(role, 0)) for role, required in required_roles.items())
    balance_penalty = (len(squad) - matched_roles) * 1.1
    mentality_factor = next((factor for name, factor in MENTALITIES.values() if name == club["mentality"]), 1.0)
    pressing_factor = next((factor for name, factor in PRESSING.values() if name == club["pressing"]), 1.0)
    tempo_factor = next((factor for name, factor in TEMPOS.values() if name == club["tempo"]), 1.0)
    passing_factor = next((factor for name, factor in PASSING_STYLES.values() if name == club["passing_style"]), 1.0)
    width_factor = next((factor for name, factor in WIDTHS.values() if name == club["width"]), 1.0)
    line_factor = next((factor for name, factor in DEFENSIVE_LINES.values() if name == club["defensive_line"]), 1.0)
    marking_factor = next((factor for name, factor in MARKING.values() if name == club["marking"]), 1.0)
    transition_factor = next((factor for name, factor in TRANSITIONS.values() if name == club["transition"]), 1.0)
    base_rating = sum(player_match_rating(player) for player in squad) / len(squad)
    return max(15, (base_rating - balance_penalty) * mentality_factor * pressing_factor * tempo_factor * passing_factor * width_factor * line_factor * marking_factor * transition_factor)


def tactical_profile(club):
    attack = {"Temkinli": 0.96, "Dengeli": 1.0, "Hücum": 1.06}.get(club.get("mentality"), 1.0)
    defense = {"Temkinli": 1.06, "Dengeli": 1.0, "Hücum": 0.95}.get(club.get("mentality"), 1.0)
    pressing = club.get("pressing", "Normal")
    attack *= {"Düşük": 0.99, "Normal": 1.0, "Yüksek": 1.02}.get(pressing, 1.0)
    defense *= {"Düşük": 0.98, "Normal": 1.0, "Yüksek": 1.03}.get(pressing, 1.0)
    tempo = club.get("tempo", "Normal")
    attack *= {"Yavaş": 0.97, "Normal": 1.0, "Hızlı": 1.04}.get(tempo, 1.0)
    defense *= {"Yavaş": 1.03, "Normal": 1.0, "Hızlı": 0.98}.get(tempo, 1.0)
    passing = club.get("passing_style", "Dengeli")
    attack *= {"Kısa pas": 1.0, "Dengeli": 1.0, "Direkt": 1.035}.get(passing, 1.0)
    defense *= {"Kısa pas": 1.02, "Dengeli": 1.0, "Direkt": 0.99}.get(passing, 1.0)
    wide_players = sum(player["position"] == "KY" for player in starting_eleven(club))
    width = club.get("width", "Dengeli")
    attack *= {"Dar": 0.99, "Dengeli": 1.0, "Geniş": 1.035 if wide_players >= 2 else 1.01}.get(width, 1.0)
    defensive_line = club.get("defensive_line", "Normal")
    defense *= {"Derin": 1.05, "Normal": 1.0, "Önde": 1.0}.get(defensive_line, 1.0)
    counter_risk = 0.06 if defensive_line == "Önde" else 0.0
    defense *= 1.025 if club.get("marking") == "Adam" else 1.0
    transition = club.get("transition", "Dengeli")
    attack *= {"Topa sahip ol": 0.99, "Dengeli": 1.0, "Kontra": 1.04}.get(transition, 1.0)
    defense *= {"Topa sahip ol": 1.025, "Dengeli": 1.0, "Kontra": 0.99}.get(transition, 1.0)
    return attack, defense, counter_risk


def simulate_score(home, away):
    strength_difference = team_rating(home) - team_rating(away) + 3
    home_attack, home_defense, home_risk = tactical_profile(home)
    away_attack, away_defense, away_risk = tactical_profile(away)
    if home.get("scouting_target") == away["id"]:
        home_attack *= 1.035
        away_attack *= 0.98
    if away.get("scouting_target") == home["id"]:
        away_attack *= 1.035
        home_attack *= 0.98
    home_average = (1.25 + strength_difference / 35) * home_attack / away_defense * (1 + away_risk)
    away_average = (1.05 - strength_difference / 40) * away_attack / home_defense * (1 + home_risk)
    home_average = max(0.35, min(2.4, home_average))
    away_average = max(0.25, min(2.0, away_average))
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
        squad = starting_eleven(club) or club["squad"]
        for player in squad:
            player["appearances"] += 1
        weights = [
            max(1, player["attributes"]["shooting"] * 1.5 + player["attributes"]["pace"] * 0.3 + player["attributes"]["physical"] * 0.2)
            for player in squad
        ]
        roles = club.get("team_roles", {})
        penalty_taker = next((player for player in squad if player["id"] == roles.get("penalty")), None)
        for _ in range(scored):
            scorer = penalty_taker if penalty_taker and random.random() < 0.12 else random.choices(squad, weights=weights)[0]
            scorer["goals"] += 1
            assist_options = [player for player in squad if player["id"] != scorer["id"]]
            if assist_options:
                assist_weights = [
                    max(1, player["attributes"]["passing"] + player["attributes"]["dribbling"] * 0.25 + (12 if player["id"] in (roles.get("free_kick"), roles.get("corner")) else 0))
                    for player in assist_options
                ]
                random.choices(assist_options, weights=assist_weights)[0]["assists"] += 1
        if conceded == 0:
            for player in squad:
                if player["position"] in ("KL", "STP", "SLB", "SĞB", "DOS"):
                    player["clean_sheets"] += 1
        morale_change = 2 if scored > conceded else -2 if scored < conceded else 1
        high_press = club.get("pressing", "Normal") == "Yüksek"
        for player in squad:
            captain_bonus = 1 if player["id"] == roles.get("captain") else 0
            player["morale"] = max(0, min(100, player["morale"] + morale_change + captain_bonus))
            red_chance = 0.0015 + (0.001 if high_press else 0)
            yellow_chance = 0.026 + (0.012 if high_press else 0) + max(0, 50 - player["attributes"]["physical"]) / 4000
            if random.random() < red_chance:
                player["red_cards"] += 1
                player["suspension_weeks"] = max(1, player["suspension_weeks"])
            elif random.random() < yellow_chance:
                player["yellow_cards"] += 1
                player["season_yellows"] += 1
                if player["season_yellows"] >= 5:
                    player["season_yellows"] = 0
                    player["suspension_weeks"] = max(1, player["suspension_weeks"])


def match_statistics(home, away, home_goals, away_goals):
    home_players = starting_eleven(home)
    away_players = starting_eleven(away)
    home_passing = sum(player["attributes"]["passing"] for player in home_players) / max(1, len(home_players))
    away_passing = sum(player["attributes"]["passing"] for player in away_players) / max(1, len(away_players))
    home_possession = max(28, min(72, round(50 + (home_passing - away_passing) * 0.45 + random.randint(-5, 5))))
    home_shots = max(home_goals, random.randint(7, 16) + round(tactical_profile(home)[0] - 1))
    away_shots = max(away_goals, random.randint(6, 15) + round(tactical_profile(away)[0] - 1))
    home_target = max(home_goals, min(home_shots, round(home_shots * random.uniform(0.3, 0.52))))
    away_target = max(away_goals, min(away_shots, round(away_shots * random.uniform(0.3, 0.52))))
    home_accuracy = max(62, min(94, round(69 + home_passing / 9 + (4 if home.get("passing_style") == "Kısa pas" else 0))))
    away_accuracy = max(62, min(94, round(69 + away_passing / 9 + (4 if away.get("passing_style") == "Kısa pas" else 0))))
    home_xg = round(home_goals * 0.62 + max(0, home_target - home_goals) * 0.22 + max(0, home_shots - home_target) * 0.045, 2)
    away_xg = round(away_goals * 0.62 + max(0, away_target - away_goals) * 0.22 + max(0, away_shots - away_target) * 0.045, 2)
    return {
        "possession": [home_possession, 100 - home_possession],
        "shots": [home_shots, away_shots],
        "shots_on_target": [home_target, away_target],
        "pass_accuracy": [home_accuracy, away_accuracy],
        "corners": [random.randint(2, 9), random.randint(2, 9)],
        "fouls": [random.randint(7, 17), random.randint(7, 17)],
        "attendance": match_attendance(home, away),
        "xg": [home_xg, away_xg],
    }


def match_attendance(home, away):
    capacity = home["stadium_capacity"]
    reference_price = max(1, int(home.get("strength", 40) * 4))
    price_ratio = home["ticket_price"] / reference_price
    popularity = 0.34 + home.get("strength", 40) / 250 + away.get("strength", 40) / 800
    price_factor = 1 / max(0.55, 1 + (price_ratio - 1) * 0.75)
    return max(800, min(capacity, int(capacity * popularity * price_factor)))


def set_ticket_price(state):
    club = user_club(state)
    ensure_management_data(club)
    reference = max(1, int(club.get("strength", 40) * 4))
    print(f"\nStadyum kapasitesi: {club['stadium_capacity']:,} | Mevcut bilet: {club['ticket_price']:,} TL | Önerilen: {reference:,} TL")
    choice = input("Yeni bilet fiyatı (50-5000 TL, Enter iptal): ").strip()
    if not choice:
        return
    if not choice.isdigit() or not 50 <= int(choice) <= 5000:
        print("Bilet fiyatı 50-5000 TL arasında olmalı.")
        return
    club["ticket_price"] = int(choice)
    print(f"Bilet fiyatı {club['ticket_price']:,} TL olarak ayarlandı.")


def show_facilities(state):
    club = user_club(state)
    ensure_management_data(club)
    names = {"training": "Antrenman merkezi", "academy": "Altyapı akademisi", "medical": "Sağlık ekibi", "scouting": "Scouting ağı"}
    print("\nKulüp tesisleri")
    for key, name in names.items():
        level = club["facilities"][key]
        base_cost = next(item[2] for item in FACILITIES.values() if item[1] == key)
        if level < 5:
            print(f"{name}: seviye {level}/5 | sonraki yükseltme {base_cost * (level + 1) ** 2:,} TL")
        else:
            print(f"{name}: seviye 5/5 | maksimum")


def upgrade_facility(state):
    club = user_club(state)
    ensure_management_data(club)
    show_facilities(state)
    choice = input("Yükseltilecek tesis numarası (Enter iptal): ").strip()
    if not choice:
        return
    if choice not in FACILITIES:
        print("Geçersiz tesis seçimi.")
        return
    name, key, base_cost = FACILITIES[choice]
    level = club["facilities"][key]
    if level >= 5:
        print("Bu tesis maksimum seviyede.")
        return
    cost = base_cost * (level + 1) ** 2
    if club["budget"] < cost:
        print(f"Bütçe yetersiz: {cost:,} TL gerekli.")
        return
    club["budget"] -= cost
    club["facilities"][key] += 1
    print(f"{name} seviye {level + 1} oldu. Harcama: {cost:,} TL.")


def next_opponent(state):
    club = user_club(state)
    if state["week"] >= len(state["schedules"][club["league_id"]]):
        return None
    fixtures = state["schedules"][club["league_id"]][state["week"]]
    for home_id, away_id in fixtures:
        if club["id"] == home_id:
            return state["clubs"][away_id]
        if club["id"] == away_id:
            return state["clubs"][home_id]
    return None


def scout_next_opponent(state):
    club = user_club(state)
    ensure_management_data(club)
    opponent = next_opponent(state)
    if opponent is None:
        print("Sıradaki lig rakibi bulunamadı.")
        return
    level = club["facilities"]["scouting"]
    cost = 20000 + level * 12000
    if club["budget"] < cost:
        print(f"Scouting raporu için bütçe yetersiz ({cost:,} TL gerekli).")
        return
    club["budget"] -= cost
    club["scouting_target"] = opponent["id"]
    squad = starting_eleven(opponent)
    attributes = list(PLAYER_ATTRIBUTES)
    averages = {attribute: round(sum(player["attributes"][attribute] for player in squad) / max(1, len(squad))) for attribute in attributes}
    threat = max(squad, key=lambda player: player["attributes"]["shooting"] + player["attributes"]["pace"] * 0.6 + player["attributes"]["dribbling"] * 0.4)
    print(f"\nRakip raporu: {opponent['name']} | Takım gücü {team_rating(opponent):.1f} | Diziliş {opponent.get('formation', '4-4-2')}")
    if level >= 2:
        print("İlk 11 ortalamaları: " + " | ".join(f"{PLAYER_ATTRIBUTES[a]} {averages[a]}" for a in attributes))
    if level >= 3:
        print(f"Öne çıkan hücum oyuncusu: {threat['name']} ({threat['position']}) | Şut {threat['attributes']['shooting']} | Hız {threat['attributes']['pace']}")
    weak_area = min(("defending", "physical", "stamina"), key=lambda attribute: averages[attribute])
    print(f"Öneri: rakibin görece zayıf alanı {PLAYER_ATTRIBUTES[weak_area].lower()} ({averages[weak_area]}). Rapor maliyeti {cost:,} TL.")
    state.setdefault("scouting_reports", {})[opponent["id"]] = {
        "week": state["week"], "team_rating": team_rating(opponent), "averages": averages,
        "threat": threat["id"],
    }


def renew_contract(state):
    club = user_club(state)
    ensure_management_data(club)
    show_squad(state)
    choice = input("Sözleşme yenilenecek oyuncu numarası (Enter iptal): ").strip()
    if not choice:
        return
    players = sorted(club["squad"], key=lambda player: squad_sort_key(club, player))
    if not choice.isdigit() or not 1 <= int(choice) <= len(players):
        print("Geçersiz oyuncu numarası.")
        return
    player = players[int(choice) - 1]
    demand = max(player["wage"], int(player["rating"] * 190 * (1.15 if player["morale"] < 45 else 1.0)))
    print(f"{player['name']} mevcut maaş {player['wage']:,} TL/hafta; yaklaşık talep {demand:,} TL/hafta.")
    wage_input = input("Teklif edeceğin haftalık maaş: ").strip()
    term_input = input("Sözleşme süresi (1-5 sezon): ").strip()
    if not wage_input.isdigit() or not term_input.isdigit() or not 1 <= int(term_input) <= 5:
        print("Maaş ve sözleşme süresi geçerli olmalı.")
        return
    offered_wage = int(wage_input)
    signing_bonus = offered_wage * 2
    if offered_wage < demand:
        player["morale"] = max(0, player["morale"] - 3)
        print("Oyuncu teklifi reddetti; morali düştü.")
    elif club["budget"] < signing_bonus:
        print(f"İmza bonusu için bütçe yetersiz ({signing_bonus:,} TL gerekli).")
    else:
        club["budget"] -= signing_bonus
        player["wage"] = offered_wage
        player["contract_years"] = int(term_input)
        player["morale"] = min(100, player["morale"] + 5)
        print(f"Sözleşme yenilendi: {int(term_input)} sezon, {offered_wage:,} TL/hafta, {signing_bonus:,} TL imza bonusu.")


def board_review(world, state, placements):
    club = user_club(state)
    league_id = club["league_id"]
    table_order = placements[league_id]
    place = table_order.index(club["id"]) + 1
    peer_strengths = sorted(
        (team["strength"] for team in state["clubs"].values() if team["league_id"] == league_id),
        reverse=True,
    )
    expected_place = peer_strengths.index(club["strength"]) + 1
    league_size = len(table_order)
    target_place = 2 if expected_place <= 2 else max(4, (league_size + 1) // 2) if expected_place <= (league_size + 1) // 2 else league_size - 1
    club["board_target_place"] = target_place
    success = place <= target_place
    confidence_change = 9 if success else -min(18, 5 + (place - target_place) * 2)
    club["board_confidence"] = max(0, min(100, club["board_confidence"] + confidence_change))
    reward = max(0, int(club["budget"] * (0.08 if success else 0.0)))
    club["budget"] += reward
    result = "karşılandı" if success else "karşılanamadı"
    print(f"Yönetim kurulu: hedef {target_place}. sıra, sezon {place}. sırada bitti; hedef {result}.")
    print(f"Yönetim güveni {club['board_confidence']}/100" + (f" | Başarı bonusu {reward:,} TL" if reward else ""))


def process_contracts(state):
    user_id = state["user_club"]
    state.setdefault("market", [])
    for club_id, club in state["clubs"].items():
        ensure_management_data(club)
        expired = []
        for player in club["squad"]:
            player["contract_years"] = max(0, player["contract_years"] - 1)
            if player["contract_years"] == 0:
                expired.append(player)
        for player in expired:
            if club_id == user_id and len(club["squad"]) > 11:
                club["squad"].remove(player)
                player["free_agent"] = True
                player["value"] = 0
                state["market"].append(player)
                print(f"Sözleşmesi biten {player['name']} serbest kaldı.")
            elif club_id == user_id:
                player["contract_years"] = 1
                player["wage"] = int(player["wage"] * 1.1)
                print(f"Kadro 11'in altına düşmesin diye {player['name']} ile zorunlu 1 yıllık uzatma yapıldı.")
            elif player["morale"] >= 42 and club["budget"] > 0:
                player["contract_years"] = random.randint(1, 3)
                player["wage"] = int(player["wage"] * 1.06)
            elif len(club["squad"]) > 11:
                club["squad"].remove(player)
                club["squad"].append(new_player(player["position"], club["strength"]))
            else:
                player["contract_years"] = 1


def show_match_history(state):
    history = state.get("match_history", [])
    if not history:
        print("\nHenüz maç geçmişi yok.")
        return
    print("\nSon maçlar")
    for match in history[-10:]:
        stats = match["stats"]
        print(f"{match['season']} H{match['week']:>2} | {match['home_name']} {match['score'][0]}-{match['score'][1]} {match['away_name']} | xG {stats['xg'][0]:.2f}-{stats['xg'][1]:.2f} | Top {stats['possession'][0]}%-{stats['possession'][1]}%")


def show_player_leaders(world, state):
    league_id = user_club(state)["league_id"]
    league = current_league(world, league_id)
    players = [player for club in state["clubs"].values() if club["league_id"] == league_id for player in club["squad"]]
    categories = [
        ("Gol krallığı", "goals"),
        ("Asist krallığı", "assists"),
        ("En çok clean sheet", "clean_sheets"),
        ("Maçın oyuncusu", "player_of_match"),
    ]
    print(f"\n{league['name']} oyuncu istatistikleri")
    for label, field in categories:
        leaders = sorted((player for player in players if player.get(field, 0) > 0), key=lambda player: (player[field], player["appearances"]), reverse=True)[:5]
        print(f"\n{label}")
        if not leaders:
            print("Henüz istatistik yok.")
        for rank, player in enumerate(leaders, 1):
            club = next(team for team in state["clubs"].values() if player in team["squad"])
            print(f"{rank}. {player['name']:<24.24} {club['name']:<24.24} {player[field]} | Maç {player['appearances']}")


def play_week(world, state):
    state["week"] += 1
    user_id = state["user_club"]
    user_match = None
    injured_before_week = {
        player["id"]
        for club in state["clubs"].values()
        for player in club["squad"]
        if player.get("injury_weeks", 0) > 0
    }
    suspended_before_week = {
        player["id"]
        for club in state["clubs"].values()
        for player in club["squad"]
        if player.get("suspension_weeks", 0) > 0
    }
    for league in world["leagues"]:
        league_id = league["id"]
        for home_id, away_id in state["schedules"][league_id][state["week"] - 1]:
            home, away = state["clubs"][home_id], state["clubs"][away_id]
            home_goals, away_goals = simulate_score(home, away)
            if home.get("scouting_target") == away_id:
                home.pop("scouting_target", None)
            if away.get("scouting_target") == home_id:
                away.pop("scouting_target", None)
            update_table(state["tables"][league_id], home_id, away_id, home_goals, away_goals)
            record_match(home, away, home_goals, away_goals)
            if user_id in (home_id, away_id):
                user_match = (home_id, away_id, home_goals, away_goals)
            attendance = match_attendance(home, away)
            gate_income = int(attendance * home["ticket_price"] * 0.38)
            home_income = gate_income + 45000 + home_goals * 18000 + home["weekly_sponsorship"]
            away_income = 25000 + away_goals * 12000 + int(away["weekly_sponsorship"] * 0.25)
            home_wages = sum(player["wage"] for player in home["squad"])
            away_wages = sum(player["wage"] for player in away["squad"])
            home["budget"] += home_income - home_wages
            away["budget"] += away_income - away_wages
            home["season_revenue"] += home_income
            away["season_revenue"] += away_income
            home["season_wages"] += home_wages
            away["season_wages"] += away_wages
            for club in (home, away):
                starters = starting_eleven(club)
                starter_ids = {player["id"] for player in starters}
                high_press = club.get("pressing", "Normal") == "Yüksek"
                fast_tempo = club.get("tempo", "Normal") == "Hızlı"
                for player in club["squad"]:
                    if player["id"] in starter_ids:
                        fatigue = random.randint(4, 8) + int(high_press) + int(fast_tempo) - player["attributes"]["stamina"] // 24
                        player["fitness"] = max(35, player["fitness"] - max(1, fatigue))
                    else:
                        player["fitness"] = min(100, player["fitness"] + random.randint(3, 7))
                medical_level = club.get("facilities", {}).get("medical", 1)
                injury_chance = max(0.002, 0.006 + (0.012 if high_press else 0) + max(0, 60 - sum(p["attributes"]["stamina"] for p in starters) / max(1, len(starters))) / 5000 - medical_level * 0.001)
                for player in starters:
                    injury_risk = injury_chance + max(0, 55 - player["attributes"]["physical"]) / 4000
                    if random.random() < injury_risk:
                        player["injury_weeks"] = random.choices((1, 2, 3), weights=(65, 30, 5))[0]
                        if club["id"] == user_id:
                            print(f"Sakatlık: {player['name']} {player['injury_weeks']} hafta sahalardan uzak kalacak.")
                        break
    for club in state["clubs"].values():
        for player in club["squad"]:
            if player["id"] in injured_before_week:
                recovery = 2 if club.get("facilities", {}).get("medical", 1) >= 4 else 1
                player["injury_weeks"] = max(0, player["injury_weeks"] - recovery)
            if player["id"] in suspended_before_week:
                player["suspension_weeks"] = max(0, player["suspension_weeks"] - 1)
    home_id, away_id, home_goals, away_goals = user_match
    print(f"\nHafta {state['week']}: {club_name(state, home_id)} {home_goals} - {away_goals} {club_name(state, away_id)}")
    home, away = state["clubs"][home_id], state["clubs"][away_id]
    stats = match_statistics(home, away, home_goals, away_goals)
    print(f"Şut {stats['shots'][0]}-{stats['shots'][1]} | İsabetli {stats['shots_on_target'][0]}-{stats['shots_on_target'][1]} | xG {stats['xg'][0]:.2f}-{stats['xg'][1]:.2f}")
    print(f"Topa sahip olma {stats['possession'][0]}%-{stats['possession'][1]}% | Pas isabeti {stats['pass_accuracy'][0]}%-{stats['pass_accuracy'][1]}% | Korner {stats['corners'][0]}-{stats['corners'][1]} | Faul {stats['fouls'][0]}-{stats['fouls'][1]}")
    print(f"Seyirci {stats['attendance']:,} | Kapı geliri {stats['attendance'] * home['ticket_price'] * 0.38:,.0f} TL")
    participants = starting_eleven(home) + starting_eleven(away)
    man_of_the_match = max(participants, key=lambda player: player_match_rating(player) + player["goals"] * 0.35 + player["assists"] * 0.25)
    man_of_the_match["player_of_match"] += 1
    print(f"Maçın oyuncusu: {man_of_the_match['name']} ({POSITION_LABELS.get(man_of_the_match['position'], man_of_the_match['position'])})")
    state.setdefault("match_history", []).append({
        "season": state["season"], "week": state["week"],
        "home": home_id, "away": away_id,
        "home_name": home["name"], "away_name": away["name"],
        "score": [home_goals, away_goals], "stats": stats,
        "player_of_match": man_of_the_match["id"],
    })
    state["match_history"] = state["match_history"][-100:]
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
    board_review(world, state, placements)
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
        club["season_revenue"] = 0
        club["season_wages"] = 0
        for player in club["squad"]:
            player["age"] += 1
            player["fitness"] = min(100, player["fitness"] + 25)
            player["season_yellows"] = 0
            seasonal_player_development(player)
            process_contracts(state)
    state["champions_league"] = start_champions_league(world, state)


def seasonal_player_development(player):
    attributes = ensure_player_attributes(player)
    age = player["age"]
    if age <= 24 and player["rating"] < player["potential"]:
        growth_chance = min(0.7, 0.35 + (player["potential"] - player["rating"]) / 100)
        if random.random() < growth_chance:
            attribute = random.choice(tuple(attributes))
            attributes[attribute] = min(95, attributes[attribute] + 1)
    elif age >= 30:
        decline_chance = min(0.65, 0.12 + (age - 30) * 0.07)
        if random.random() < decline_chance:
            attribute = random.choice(("pace", "stamina", "physical"))
            attributes[attribute] = max(10, attributes[attribute] - 1)
    player["rating"] = max(15, min(95, calculate_player_rating(player)))
    player["value"] = player["rating"] ** 2 * (650 if age < 21 else 850)
    player["wage"] = max(player["wage"], player["rating"] * 170)


def train_team(state):
    club = user_club(state)
    print("\nAntrenman seç: 1) Teknik  2) Fizik  3) Şut  4) Defans  5) Taktik")
    choice = input("> ").strip()
    if choice not in TRAINING_AREAS:
        print("Geçersiz antrenman seçimi.")
        return
    area, attributes_to_train = TRAINING_AREAS[choice]
    show_squad(state)
    player_choice = input("Antrenman yapılacak oyuncu numarası: ").strip()
    players = sorted(club["squad"], key=lambda item: squad_sort_key(club, item))
    if not player_choice.isdigit() or not 1 <= int(player_choice) <= len(players):
        print("Geçersiz oyuncu numarası.")
        return
    player = players[int(player_choice) - 1]
    if player["injury_weeks"]:
        print("Sakat oyuncu antrenmana katılamaz.")
        return
    attributes = player["attributes"]
    target_attribute = min(attributes_to_train, key=lambda attribute: attributes[attribute])
    development_chance = 0.62 if player["age"] < 25 else 0.3
    development_chance = min(0.9, development_chance + club["facilities"]["training"] * 0.04)
    if random.random() < development_chance and attributes[target_attribute] < 95:
        attributes[target_attribute] += 1
        player["rating"] = max(15, min(95, calculate_player_rating(player)))
        player["value"] = player["rating"] ** 2 * 850
        player["wage"] = max(player["wage"], player["rating"] * 170)
        print(f"{player['name']} {area} çalışmasında {PLAYER_ATTRIBUTES[target_attribute]} {attributes[target_attribute]} oldu. GEN {player['rating']} / POT {player['potential']}.")
    else:
        player["morale"] = min(100, player["morale"] + (4 if area == "Taktik" else 2))
        print(f"{player['name']} {area} çalıştı. Moral {player['morale']}.")
    if area == "Fizik":
        player["fitness"] = min(100, player["fitness"] + 12)
    else:
        player["fitness"] = max(45, player["fitness"] - 4)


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
    academy_level = club["facilities"]["academy"]
    prospect = new_player(position, max(24, club["strength"] - 4 + (academy_level - 1) * 2), youth=True)
    prospect["potential"] = min(95, prospect["potential"] + (academy_level - 1) * 2)
    prospect["value"] = prospect["rating"] ** 2 * 650
    club["squad"].append(prospect)
    print(f"Altyapıdan {prospect['age']} yaşındaki {prospect['name']} ({position}) A takıma yükseldi. GEN {prospect['rating']}, POT {prospect['potential']}.")


def refresh_market(state):
    free_agents = [player for player in state["market"] if player.get("free_agent")]
    if not state["market"] or random.random() < 0.35:
        scouting_level = user_club(state).get("facilities", {}).get("scouting", 1)
        minimum_rating = max(24, 28 + (scouting_level - 1) * 2)
        maximum_rating = min(82, 72 + (scouting_level - 1) * 2)
        state["market"] = free_agents + [new_player(random.choice(POSITIONS), random.randint(minimum_rating, maximum_rating)) for _ in range(8)]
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
    if player.pop("free_agent", False):
        player["contract_years"] = 2
    else:
        player.setdefault("contract_years", 2)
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
    players = sorted(club["squad"], key=lambda item: squad_sort_key(club, item))
    if not choice.isdigit() or not 1 <= int(choice) <= len(players):
        print("Geçersiz oyuncu numarası.")
        return
    player = players[int(choice) - 1]
    club["squad"].remove(player)
    club["budget"] += player["value"]
    print(f"{player['name']} {player['value']:,} TL karşılığında satıldı.")


def status(world, state):
    club = user_club(state)
    ensure_management_data(club)
    league = current_league(world, club["league_id"])
    row = state["tables"][club["league_id"]][club["id"]]
    wages = sum(player["wage"] for player in club["squad"])
    print(f"\n{club['name']} | {league['name']} | Sezon {state['season']}, Hafta {state['week']}/14")
    injured = sum(player["injury_weeks"] > 0 for player in club["squad"])
    suspended = sum(player["suspension_weeks"] > 0 for player in club["squad"])
    expiring = sum(player["contract_years"] <= 1 for player in club["squad"])
    facilities = club["facilities"]
    print(f"Bütçe: {club['budget']:,} TL | Haftalık maaş: {wages:,} TL | Kadro: {len(club['squad'])} | Sakat: {injured} | Cezalı: {suspended} | Sözleşmesi bitecek: {expiring} | Güç: {team_rating(club):.1f}")
    print(f"Yönetim güveni: {club['board_confidence']}/100 | Hedef: {club.get('board_target_place', 'sezon başında belirlenecek')}. sıra | Stadyum {club['stadium_capacity']:,} | Bilet {club['ticket_price']:,} TL")
    print(f"Sezon geliri: {club['season_revenue']:,} TL | Maaş gideri: {club['season_wages']:,} TL | Sponsor/hafta: {club['weekly_sponsorship']:,} TL")
    print(f"Tesis seviyeleri: antrenman {facilities['training']} | altyapı {facilities['academy']} | sağlık {facilities['medical']} | scouting {facilities['scouting']}")
    print(f"Taktik: {club['formation']} | {club['mentality']} | {club['pressing']} pres | {club['tempo']} tempo | {club['passing_style']} | {club['width']} oyun | {club['defensive_line']} savunma | {club['marking']} markaj | {club['transition']}")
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
        print("\n1) Kadro/ilk 11  2) Lig tablosu  3) Antrenman  4) Altyapı  5) Transfer pazarı")
        print("6) Oyuncu sat  7) Haftayı ilerlet  8) Ligler  9) Şampiyonlar Ligi  10) Ülke puanları  11) Taktikler  12) Maç geçmişi")
        print("13) Sözleşme yenile  14) Bilet fiyatı  15) Rakip scout et  16) Tesisler  17) Tesis yükselt")
        print("18) Takım rolleri  19) Oyuncu istatistikleri  20) Kaydet ve çık")
        choice = input("> ").strip()
        if choice == "1":
            manage_squad(state)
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
            manage_tactics(state)
        elif choice == "12":
            show_match_history(state)
        elif choice == "13":
            renew_contract(state)
        elif choice == "14":
            set_ticket_price(state)
        elif choice == "15":
            scout_next_opponent(state)
        elif choice == "16":
            show_facilities(state)
        elif choice == "17":
            upgrade_facility(state)
        elif choice == "18":
            manage_team_roles(state)
        elif choice == "19":
            show_player_leaders(world, state)
        elif choice == "20":
            save_game(state)
            print(f"Kariyer kaydedildi: {SAVE_FILE.name}")
            break
        else:
            print("Geçersiz seçim.")


if __name__ == "__main__":
    main()