import csv
from project import determine_categorie, categorize, getcsv


def test_determine_categorie():
    assert determine_categorie("Landlord Real Estate", "Rent October", "-780,00") == "Housing & Bills"
    assert determine_categorie("Spotify AB", "SPOTIFY P19283746", "-12,99") == "Subscriptions"
    assert determine_categorie("Employer Corp", "Salary October 2026", "2450,00") == "Salary"
    assert determine_categorie("Unknown Local Shop", "Card Payment 9981", "-15,00") == "other"


def test_categorize(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)

    sample = tmp_path / "sample.csv"
    sample.write_text(
        "Date;Payee;Description;Amount;Currency\n"
        "01.10.2026;Employer Corp;Salary October 2026;2450,00;EUR\n"
        "05.10.2026;Spotify AB;SPOTIFY P19283746;-12,99;EUR\n"
        "26.11.2026;Unknown Local Shop;Card Payment 9981;-15,00;EUR\n"

    )

    categorize("sample.csv", 1)

    with open(tmp_path / "new_file1.csv", "r") as f:
        rows = list(csv.DictReader(f, delimiter=";"))

    assert len(rows) == 3
    assert rows[0]["categories"] == "Salary"
    assert rows[1]["categories"] == "Subscriptions"
    assert rows[2]["categories"] == "other"


def test_getcsv(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)

    valid_csv = tmp_path / "test.csv"
    valid_csv.write_text("Payee;Description;Amount\nSpotify;Music;-12,99\n")

    monkeypatch.setattr("builtins.input", lambda _: "test.csv")
    assert getcsv() == "test.csv"
