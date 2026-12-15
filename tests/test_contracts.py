import datetime

from cogs.contracts import gather_step, parse_amount, payouts, treasury, week_bounds, weekly_totals


def test_parse_amount_formats():
    assert parse_amount("45") == 45
    assert parse_amount(" 8 500$ ") == 8500
    assert parse_amount("8.500") == 8500
    assert parse_amount("8к") == 8000
    assert parse_amount("") == 0
    assert parse_amount(None) == 0
    assert parse_amount("много") == 0
    assert parse_amount("1.5к") == 1500
    assert parse_amount("8,5к") == 8500
    assert parse_amount("²") == 0
    assert parse_amount("12.5") == 12


def test_payouts_proportional_to_bills():
    # контракт 87 векселей / 8500$: взял 45 → 4396$, а игра округляет до 500$ → 4500$
    assert payouts(8500, 87, {1: 45, 2: 42}) == {1: 4500, 2: 4000}


def test_payouts_when_people_take_more_than_declared():
    # заявлено 50, разобрали 100 — делим по сумме долей, а не раздаём больше награды
    pay = payouts(1000, 50, {1: 60, 2: 40})
    assert pay == {1: 600, 2: 400}
    assert sum(pay.values()) <= 1000


def test_payouts_without_bills_split_equally_and_zero_reward():
    assert payouts(900, 0, {1: 0, 2: 0, 3: 0}) == {1: 300, 2: 300, 3: 300}
    assert payouts(0, 87, {1: 45}) == {1: 0}
    assert payouts(500, 10, {}) == {}


def test_treasury_percent():
    assert treasury(1000, 10) == 100
    assert treasury(1000, 0) == 0
    assert treasury(45, 15) == 7


def test_gather_step_rounds():
    assert gather_step(100, 200, 1, 1, 2) == "wait"
    assert gather_step(200, 200, 1, 2, 2) == "start"          # кто-то присоединился — стартуем
    assert gather_step(200, 200, 1, 1, 2) == "again"          # никого — второй круг
    assert gather_step(200, 200, 2, 1, 2) == "shadow"         # и снова никого — в теневой список
    assert gather_step(200, 200, 1, 1, 1) == "shadow"


def test_week_bounds_monday_start():
    tz = datetime.timezone.utc
    start, end = week_bounds(datetime.datetime(2026, 12, 10, 15, 0, tzinfo=tz))  # четверг
    assert start == datetime.datetime(2026, 12, 7, tzinfo=tz)
    assert end == datetime.datetime(2026, 12, 14, tzinfo=tz)
    start, _ = week_bounds(datetime.datetime(2026, 12, 7, 0, 0, tzinfo=tz))
    assert start.day == 7


def test_weekly_totals_aggregates_and_sorts():
    rows = [(1, 8500, 87, 10, 45), (1, 8500, 87, 20, 42), (2, 1000, 10, 20, 10)]
    people = weekly_totals(rows, 10)
    assert [p["user_id"] for p in people] == [20, 10]
    p20 = people[0]
    assert p20["bills"] == 52 and p20["contracts"] == 2 and p20["money"] == 4000 + 1000
    assert p20["treasury_bills"] == 5 and p20["treasury_money"] == 500


def test_fit_never_cuts_a_line_and_counts_the_rest():
    from cogs.contracts import fit
    lines = [f"<@{100000000000000000 + i}> — 10 векс." for i in range(200)]
    text = fit(lines, 1024)
    assert len(text) <= 1024
    kept = text.split("\n")
    assert kept[-1] == f"…и ещё {200 - (len(kept) - 1)}"
    assert all(line in lines for line in kept[:-1])
    assert fit(["a" * 10, "b" * 10], 21) == "a" * 10 + "\n" + "b" * 10
    assert fit([], 10) == ""


def test_report_week_is_not_lost_when_bot_was_down_on_report_day():
    import datetime
    from cogs.contracts import report_week
    tz = datetime.timezone(datetime.timedelta(hours=3))
    monday_11 = datetime.datetime(2026, 12, 7, 11, 0, tzinfo=tz)   # понедельник, до часа отчёта
    monday_13 = datetime.datetime(2026, 12, 7, 13, 0, tzinfo=tz)
    wednesday = datetime.datetime(2026, 12, 9, 9, 0, tzinfo=tz)    # бот лежал в понедельник
    last_week = (datetime.datetime(2026, 11, 30, tzinfo=tz), datetime.datetime(2026, 12, 7, tzinfo=tz))
    assert report_week(monday_13, 0, 12) == last_week
    assert report_week(wednesday, 0, 12) == last_week
    assert report_week(monday_11, 0, 12)[1] == last_week[0]        # до часа отчёта — ещё прошлый отчёт


def test_payouts_round_like_the_game():
    # «Опорный Рубеж»: 229 векс. / 23 000$. Игра: 48 векс. → 5 000$, 20 → 2 000$, вдвоём 68 → 7 000$
    assert payouts(23000, 229, {1: 48}) == {1: 5000}
    assert payouts(23000, 229, {1: 20}) == {1: 2000}
    assert sum(payouts(23000, 229, {1: 38, 2: 30}).values()) == 7000
    assert payouts(1000, 50, {1: 33}) == {1: 660}  # маленькие награды не округляем


def test_parse_minutes_accepts_hours_and_minutes():
    from cogs.contracts import parse_minutes
    assert parse_minutes("2 ч 10 мин") == 130
    assert parse_minutes("2ч10м") == 130
    assert parse_minutes("2:10") == 130
    assert parse_minutes("24 ч. 55 мин.") == 1495
    assert parse_minutes("2 часа 10 минут") == 130
    assert parse_minutes("1.5 ч") == 90
    assert parse_minutes("2 ч") == 120
    assert parse_minutes("130") == 130
    assert parse_minutes("") == 0 and parse_minutes(None) == 0
    assert parse_minutes("долго") is None


def test_fmt_minutes_and_left():
    from cogs.contracts import fmt_minutes, left
    assert fmt_minutes(130) == "2 ч 10 мин"
    assert fmt_minutes(120) == "2 ч"
    assert fmt_minutes(45) == "45 мин"
    assert fmt_minutes(0) == "0 мин"
    assert left(1000 + 8 * 3600 + 19 * 60 + 30, now=1000) == "8 ч 19 мин"
    assert left(1030, now=1000) == "меньше минуты"


def test_clean_name_fixes_quotes():
    from cogs.contracts import clean_name
    assert clean_name("Поручение «Опорный Рубеж?") == "Поручение «Опорный Рубеж»"
    assert clean_name("Миссия <<Стальной Рубеж?") == "Миссия «Стальной Рубеж»"
    assert clean_name("Экспедиция «Бирюзовый Фарватер>>>") == "Экспедиция «Бирюзовый Фарватер»"
    assert clean_name("  Операция «Северный Баланс»  ") == "Операция «Северный Баланс»"
    assert clean_name("Что это?") == "Что это?"


def test_match_crew_full_name_first_name_and_ambiguous():
    from cogs.contracts import match_crew
    people = [(1, ["Michael Melchonez | Майкл", "mm"]), (2, ["Kaisyak", "kai", ""]), (3, ["Mona Restez"]),
              (4, ["Mona Lisa"]), (5, ["Ёлка"])]
    crew = [{"name": "Michael Melchonez", "bills": "38 векселей"}, {"name": "Kaisyak Nevpisanez", "bills": "30"},
            {"name": "Mona Restez", "bills": "12"}, {"name": "Mona Other", "bills": "3"},
            {"name": "Glory Redwood", "bills": "5"}]
    matched, unknown = match_crew(crew, people)
    assert matched == {1: 38, 2: 30, 3: 12}
    # «Mona Other»: целиком никого, по имени — две Mona в семье → не гадаем
    assert unknown == ["Mona Other", "Glory Redwood"]
    assert match_crew([{"name": "Ёлка Иванова", "bills": "1 200"}], people) == ({5: 1200}, [])
