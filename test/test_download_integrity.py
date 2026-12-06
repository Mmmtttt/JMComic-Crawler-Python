import jmcomic_api


def test_zero_local_images_cannot_be_reported_as_success(monkeypatch, tmp_path):
    class FakeDownloader:
        all_success = True

        def __init__(self, *args, **kwargs):
            pass

        def download_album(self, album_id):
            return object()

    monkeypatch.setattr(jmcomic_api, 'ProgressDownloader', FakeDownloader)
    monkeypatch.setattr(jmcomic_api, '_build_option', lambda *args, **kwargs: object())
    monkeypatch.setattr(jmcomic_api, 'get_total_pages', lambda *args, **kwargs: 0)
    monkeypatch.setattr(jmcomic_api, 'get_local_progress', lambda *args, **kwargs: 0)
    monkeypatch.setattr(jmcomic_api, 'get_album_detail', lambda *args, **kwargs: {'album_id': 123})

    detail, success = jmcomic_api.download_album(
        123,
        download_dir=str(tmp_path),
        client=object(),
        show_progress=False,
    )

    assert detail['local_pages'] == 0
    assert success is False


def test_complete_download_with_local_images_can_succeed(monkeypatch, tmp_path):
    class FakeDownloader:
        all_success = True

        def __init__(self, *args, **kwargs):
            pass

        def download_album(self, album_id):
            return object()

    monkeypatch.setattr(jmcomic_api, 'ProgressDownloader', FakeDownloader)
    monkeypatch.setattr(jmcomic_api, '_build_option', lambda *args, **kwargs: object())
    monkeypatch.setattr(jmcomic_api, 'get_total_pages', lambda *args, **kwargs: 1)
    monkeypatch.setattr(jmcomic_api, 'get_local_progress', lambda *args, **kwargs: 1)
    monkeypatch.setattr(jmcomic_api, 'get_album_detail', lambda *args, **kwargs: {'album_id': 123})

    _, success = jmcomic_api.download_album(
        123,
        download_dir=str(tmp_path),
        client=object(),
        show_progress=False,
    )

    assert success is True
