import countries


def test_infers_countries_worldwide_without_us_default():
    assert countries.infer_country("Berlin, Germany") == "DE"
    assert countries.infer_country("Tokyo, Japan") == "JP"
    assert countries.infer_country("Lagos, Nigeria") == "NG"
    assert countries.infer_country("Nairobi, Kenya") == "KE"
    assert countries.infer_country("São Paulo, Brazil") == "BR"
    assert countries.infer_country("Toronto, Ontario") == "CA"
    assert countries.infer_country("Austin, TX") == "US"
    assert countries.infer_country("Remote") == ""
