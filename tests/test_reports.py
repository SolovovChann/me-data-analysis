from reports import (
    Entry,
    calculate_average_gdp,
    cast_to_int,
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
