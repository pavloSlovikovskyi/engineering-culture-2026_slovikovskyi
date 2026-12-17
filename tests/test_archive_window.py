from types import SimpleNamespace

from app import archive


def test_archive_resets_once_per_window(monkeypatch):
    clock = SimpleNamespace(now=0)
    monkeypatch.setattr(archive, "time", SimpleNamespace(monotonic=lambda: clock.now))
    window = archive.RecentWindow()

    for start, expected in [(0, 3.0), (90, 11.0), (180, 19.0)]:
        clock.now = start
        assert window.observe(int(expected) - 1) is None
        assert window.observe(int(expected) + 1) is None
        assert window.observe(999) == expected
