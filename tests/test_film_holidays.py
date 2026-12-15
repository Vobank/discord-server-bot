import datetime

from cogs import films


def test_holiday_now_windows():
    assert films.holiday_now(datetime.date(2026, 12, 15)) == ("newyear", 16)
    assert films.holiday_now(datetime.date(2027, 1, 5)) == ("newyear", -5)
    assert films.holiday_now(datetime.date(2027, 1, 20)) is None
    assert films.holiday_now(datetime.date(2026, 10, 20))[0] == "halloween"
    assert films.holiday_now(datetime.date(2026, 3, 1))[0] == "march8"
    assert films.holiday_now(datetime.date(2026, 7, 1)) is None


def test_holiday_shelf_lists_tagged_films_most_wanted_first():
    wish = [{"title": "Один дома", "count": 1, "themes": "newyear", "year": "1990", "watched_before": 0},
            {"title": "Ирония судьбы", "count": 3, "themes": "newyear,valentine", "year": "1975", "watched_before": 0},
            {"title": "Чужой", "count": 5, "themes": "halloween", "year": "1979", "watched_before": 0},
            {"title": "Без разметки", "count": 9, "themes": None, "year": "", "watched_before": 0}]
    lines = films.holiday_lines(wish, datetime.date(2026, 12, 15))
    assert lines[0].startswith("**🎄 Скоро Новый год!**")
    assert lines[0].index("Ирония судьбы") < lines[0].index("Один дома") and "Чужой" not in lines[0]
    assert films.holiday_lines(wish, datetime.date(2026, 7, 1)) == []
    empty = films.holiday_lines(wish[2:], datetime.date(2026, 12, 15))
    assert "пока нет" in empty[0]


def test_theme_embed_and_list_embeds_show_shelf():
    wish = [{"title": "Один дома", "count": 1, "themes": "newyear", "year": "1990", "watched_before": 0,
             "genre": "movie", "genres": "movie"}]
    e = films.theme_embed(wish, "newyear")
    assert "Один дома" in e.description and e.title.startswith("🎄 Новый год — 1")
    embeds = films.list_embeds(wish, [], datetime.date(2026, 12, 20))
    assert embeds[0].description.startswith("**🎄 Скоро Новый год!**")
