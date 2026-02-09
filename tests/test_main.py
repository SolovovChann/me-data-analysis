from unittest.mock import ANY, Mock, patch

from main import REPORT_MAPPING, main


class TestMainFunction:
    @patch("main._create_parser")
    @patch("main.print")
    def test_exits_with_error_when_no_files_provided(
        self,
        mock_print: Mock,
        mock_parser: Mock,
    ) -> None:
        mock_parser.return_value.parse_args.return_value.files = []
        mock_parser.return_value.parse_args.return_value.report = "average-gdp"

        result = main()

        assert result == 1
        mock_print.assert_called_once_with(
            "Specify at least one file with a '--file' flag"
        )

    @patch("main._create_parser")
    @patch("main.print")
    def test_exits_with_error_when_no_report_provided(
        self,
        mock_print: Mock,
        mock_parser: Mock,
    ) -> None:
        mock_parser.return_value.parse_args.return_value.files = [Mock()]
        mock_parser.return_value.parse_args.return_value.report = None

        result = main()

        assert result == 1
        mock_print.assert_called_once_with(
            "Specify report type with a '--report' flag"
        )

    @patch("main._create_parser")
    @patch("main._read_files_as_entries")
    @patch("main.tabulate.tabulate")
    @patch("main.print")
    def test_prints_report_when_valid_args_provided(
        self,
        mock_print: Mock,
        mock_tabulate: Mock,
        mock_read_entries: Mock,
        mock_parser: Mock,
    ) -> None:
        mock_parser.return_value.parse_args.return_value.files = [Mock()]
        mock_parser.return_value.parse_args.return_value.report = "average-gdp"

        mock_entries = [{"country": "A", "gdp": "100"}]
        mock_read_entries.return_value = mock_entries

        mock_tabulate.return_value = "formatted table"

        result = main()

        assert result == 0
        mock_read_entries.assert_called_once()
        mock_tabulate.assert_called_once_with(
            ANY,
            headers="keys",
            tablefmt="pretty",
            showindex=True,
        )
        mock_print.assert_called_with("formatted table")

    @patch("main._create_parser")
    @patch("main._read_files_as_entries")
    @patch("main.tabulate.tabulate")
    def test_calls_correct_report_function(
        self,
        mock_tabulate: Mock,
        mock_read_entries: Mock,
        mock_parser: Mock,
    ) -> None:
        mock_parser.return_value.parse_args.return_value.files = [Mock()]
        mock_parser.return_value.parse_args.return_value.report = "average-gdp"

        mock_entries = [{"country": "A", "gdp": "100"}]
        mock_read_entries.return_value = mock_entries

        mock_tabulate.return_value = "table"

        with patch.dict(REPORT_MAPPING) as mock_dict:
            mock_dict["average-gdp"] = Mock(
                return_value=[{"country": "A", "gdp": 150.0}]
            )

            main()

            mock_dict["average-gdp"].assert_called_once_with(mock_entries)
