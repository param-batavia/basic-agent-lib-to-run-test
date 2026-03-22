from agent_demo.cli import build_parser, main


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


def test_parser_delete_command() -> None:
    parser = build_parser()
    args = parser.parse_args(["delete", "3"])
    assert args.command == "delete"
    assert args.task_id == 3


def test_parser_rename_command() -> None:
    parser = build_parser()
    args = parser.parse_args(["rename", "2", "new title"])
    assert args.command == "rename"
    assert args.task_id == 2
    assert args.title == "new title"


def test_parser_data_file_option() -> None:
    parser = build_parser()
    args = parser.parse_args(["--data-file", "tasks.json", "list"])
    assert args.data_file == "tasks.json"


def test_delete_command_missing_id(capsys) -> None:
    main(["add", "task one"])
    rc = main(["delete", "99"])
    assert rc == 1


def test_rename_command_via_data_file(tmp_path) -> None:
    data_file = str(tmp_path / "tasks.json")
    main(["--data-file", data_file, "add", "original"])
    rc = main(["--data-file", data_file, "rename", "1", "updated"])
    assert rc == 0
    rc2 = main(["--data-file", data_file, "list"])
    assert rc2 == 0


def test_data_file_persists_tasks(tmp_path) -> None:
    data_file = str(tmp_path / "tasks.json")
    main(["--data-file", data_file, "add", "persistent task"])
    rc = main(["--data-file", data_file, "list"])
    assert rc == 0


def test_delete_via_data_file(tmp_path) -> None:
    data_file = str(tmp_path / "tasks.json")
    main(["--data-file", data_file, "add", "to remove"])
    rc = main(["--data-file", data_file, "delete", "1"])
    assert rc == 0
