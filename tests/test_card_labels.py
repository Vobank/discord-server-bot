"""Card labels: the bot keeps its Russian text, and the README screenshots can swap it for English."""
import io

from PIL import Image

from cogs import film_card, welcome_card


def test_default_labels_stay_russian():
    assert welcome_card.LABELS["member_no"].format(n=7) == "ты 7-й участник"
    assert film_card.LABELS["want"] == "Хотят посмотреть"


def test_swapped_labels_change_the_film_card(monkeypatch):
    info = {"year": "2014", "country": "USA", "duration": "2 h", "count": 3}
    russian = film_card.render("Title", ["Drama"], "", "TONIGHT", None, info=info)
    monkeypatch.setitem(film_card.LABELS, "want", "Want to watch")
    english = film_card.render("Title", ["Drama"], "", "TONIGHT", None, info=info)
    assert Image.open(io.BytesIO(english)).size == Image.open(io.BytesIO(russian)).size
    assert english != russian
