from reports import cast_to_int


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
