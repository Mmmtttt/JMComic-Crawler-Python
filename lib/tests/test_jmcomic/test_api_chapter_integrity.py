from types import SimpleNamespace

from jmcomic import jm_client_impl
from jmcomic.jm_client_impl import JmApiClient


class _Response:
    status_code = 200
    text = '{}'

    def __init__(self, url, payload):
        self.request = SimpleNamespace(url=url)
        self.payload = payload


class _ApiResponse:
    def __init__(self, response, ts):
        self.response = response
        self.ts = ts
        self.is_success = True
        self.encoded_data = 'present'
        self.res_data = response.payload


def test_api_client_retries_empty_chapter_images_on_another_domain(monkeypatch):
    monkeypatch.setattr(jm_client_impl, 'JmApiResp', _ApiResponse)
    client = object.__new__(JmApiClient)
    client.retry_times = 1
    client.domain_list = ['first.example', 'second.example']
    client.domain_retry_strategy = None
    requests = []

    def request(url):
        requests.append(url)
        images = [] if len(requests) < 3 else ['00001.webp']
        return _Response(url, {'name': 'chapter', 'images': images})

    response = client.request_with_retry(
        request,
        '/chapter?id=123',
        ts=123456,
    )

    assert response.payload['images'] == ['00001.webp']
    assert [url.split('/')[2] for url in requests] == [
        'first.example', 'first.example', 'second.example'
    ]


def test_api_client_does_not_retry_chapters_with_images(monkeypatch):
    monkeypatch.setattr(jm_client_impl, 'JmApiResp', _ApiResponse)
    client = object.__new__(JmApiClient)
    response = _Response(
        'https://api.example/chapter?id=123',
        {'name': 'chapter', 'images': ['00001.webp']},
    )

    assert client.raise_if_resp_should_retry(response, False, ts=123456) is response
