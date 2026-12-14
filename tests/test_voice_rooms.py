from cogs.voice_rooms import lock_name, unlock_name


def test_lock_name_swaps_emoji_and_back():
    assert lock_name("🌍・Michael", True, "🌍") == "🔒・Michael"
    assert lock_name("🔒・Michael", False, "🌍") == "🌍・Michael"
    assert lock_name("🔒・Michael", True, "🌍") == "🔒・Michael"
    assert lock_name("🌍・Michael", False, "🌍") == "🌍・Michael"   # открытая не трогается
    assert lock_name("Катка", True, None) == "🔒・Катка"
    assert lock_name("🔒・Катка", False, None) == "🔊・Катка"
    assert lock_name("Raid・Night", True, "🌍") == "🔒・Raid・Night"
    assert lock_name("🔒・Raid・Night", False, "🌍") == "Raid・Night"
    assert len(lock_name("🌍・" + "x" * 120, True, "🌍")) <= 100


def test_unlock_returns_name_before_lock():
    # помним прежнее название — возвращаем его как было, даже с «・» внутри или без значка
    assert unlock_name("🔒・Misha・Pro", "🌍・Misha・Pro", "🌍") == "🌍・Misha・Pro"
    assert unlock_name("🔒・Night", "Night", "🌍") == "Night"
    # после закрытия комнату переименовали — память устарела, работаем по значку
    assert unlock_name("🔒・Другое", "🌍・Michael", "🌍") == "🌍・Другое"
    assert unlock_name("🔒・Michael", None, "🌍") == "🌍・Michael"
