from agent_demo.cli import build_parser


def test_parser_accepts_add_command() -> None:
    parser = build_parser()
    args = parser.parse_args(["add", "hello"])

    assert args.command == "add"
    assert args.title == "hello"


def test_parser_default_list_status() -> None:
    parser = build_parser()
    args = parser.parse_args(["list"])

    assert args.command == "list"
    assert args.status == "all"
