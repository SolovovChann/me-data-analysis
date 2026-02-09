from reports import (
    AverageGDPReport,
    Entry,
    calculate_average_gdp,
    cast_to_int,
    group_entries_by_country,
    make_average_gdp_report,
)


class TestCastToInt:
    def test_with_valid_number(self) -> None:
        assert cast_to_int("123") == 123

    def test_with_empty_string(self) -> None:
        assert cast_to_int("") == 0

    def test_with_whitespace(self) -> None:
        assert cast_to_int(" 456 ") == 456

    def test_with_comma(self) -> None:
        assert cast_to_int("1,234") == 1234

    def test_with_invalid_string(self) -> None:
        assert cast_to_int("invalid") == 0

    def test_with_custom_default(self) -> None:
        assert cast_to_int("", default=-1) == -1


class TestCalculateAverageGdp:
    def test_with_valid_entries(self) -> None:
        entries: list[Entry] = [
            {
                "country": "A",
                "year": "",
                "gdp": "100",
                "gdp_growth": "",
                "inflation": "",
                "unemployment": "",
                "population": "",
                "continent": "",
            },
            {
                "country": "B",
                "year": "",
                "gdp": "200",
                "gdp_growth": "",
                "inflation": "",
                "unemployment": "",
                "population": "",
                "continent": "",
            },
        ]
        assert calculate_average_gdp(entries) == 150.0

    def test_with_empty_string_in_gdp(self) -> None:
        entries: list[Entry] = [
            {
                "country": "A",
                "year": "",
                "gdp": "",
                "gdp_growth": "",
                "inflation": "",
                "unemployment": "",
                "population": "",
                "continent": "",
            },
            {
                "country": "B",
                "year": "",
                "gdp": "200",
                "gdp_growth": "",
                "inflation": "",
                "unemployment": "",
                "population": "",
                "continent": "",
            },
        ]
        assert calculate_average_gdp(entries) == 100.0

    def test_with_comma_in_gdp(self) -> None:
        entries: list[Entry] = [
            {
                "country": "A",
                "year": "",
                "gdp": "1,000",
                "gdp_growth": "",
                "inflation": "",
                "unemployment": "",
                "population": "",
                "continent": "",
            },
            {
                "country": "B",
                "year": "",
                "gdp": "2,000",
                "gdp_growth": "",
                "inflation": "",
                "unemployment": "",
                "population": "",
                "continent": "",
            },
        ]
        assert calculate_average_gdp(entries) == 1500.0


class TestGroupEntriesByCountry:
    def test_groups_correctly(self) -> None:
        entries: list[Entry] = [
            {
                "country": "B",
                "year": "",
                "gdp": "",
                "gdp_growth": "",
                "inflation": "",
                "unemployment": "",
                "population": "",
                "continent": "",
            },
            {
                "country": "A",
                "year": "",
                "gdp": "",
                "gdp_growth": "",
                "inflation": "",
                "unemployment": "",
                "population": "",
                "continent": "",
            },
            {
                "country": "B",
                "year": "",
                "gdp": "",
                "gdp_growth": "",
                "inflation": "",
                "unemployment": "",
                "population": "",
                "continent": "",
            },
        ]
        grouped = group_entries_by_country(entries)
        groups = [(country, list(items)) for country, items in grouped]
        assert len(groups) == 2
        assert groups[0][0] == "A"
        assert len(groups[0][1]) == 1
        assert groups[1][0] == "B"
        assert len(groups[1][1]) == 2


class TestMakeAverageGdpReport:
    def test_generates_correct_report(self) -> None:
        entries: list[Entry] = [
            {
                "country": "B",
                "year": "2020",
                "gdp": "100",
                "gdp_growth": "",
                "inflation": "",
                "unemployment": "",
                "population": "",
                "continent": "",
            },
            {
                "country": "B",
                "year": "2021",
                "gdp": "200",
                "gdp_growth": "",
                "inflation": "",
                "unemployment": "",
                "population": "",
                "continent": "",
            },
            {
                "country": "A",
                "year": "2020",
                "gdp": "150",
                "gdp_growth": "",
                "inflation": "",
                "unemployment": "",
                "population": "",
                "continent": "",
            },
        ]
        expected: list[AverageGDPReport] = [
            {"country": "A", "gdp": 150.0},
            {"country": "B", "gdp": 150.0},
        ]
        result = make_average_gdp_report(entries)

        assert result == expected

    def test_with_empty_input(self) -> None:
        assert make_average_gdp_report([]) == []
