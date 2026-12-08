"""Entry point for the Expense Tracker."""

import yaml
from argparse import ArgumentParser
from ui.console_ui import ConsoleUI


def main():
    """Read the configuration file and start the application."""
    args = configure_and_parse_commandline_arguments()

    if args.configfile:
        config = None
        with open(args.configfile, "r") as f:
            config = yaml.load(f.read(), Loader=yaml.SafeLoader)

        ui = ConsoleUI(config, args.storage)
        ui.start()


def configure_and_parse_commandline_arguments():
    """Configure and parse command-line arguments."""
    parser = ArgumentParser(
        prog="main.py",
        description="Start the Expense Tracker from a configuration file",
    )
    parser.add_argument(
        "-c",
        "--configfile",
        help="Configuration file to load",
        required=True,
    )
    parser.add_argument(
        "-s",
        "--storage",
        help="Where to save expenses: json, mysql or both",
        choices=["json", "mysql", "both"],
        default="json",
    )
    args = parser.parse_args()
    return args


if __name__ == "__main__":
    main()