def normalize_urls():
    urls = [
        "www.google",
        "example.com",
        "www.yandex.ru",
        "http://www.site",
        "www.github.com",
        "mysite"
    ]
    result = [
        (
            ("http://" + url if url.startswith("www") else url)
            + ("" if url.endswith(".com") or (url.startswith("http://") and url.endswith(".com")) else ".com")
        )
        for url in urls
    ]
    print(result)
if __name__ == "__main__":
    normalize_urls()