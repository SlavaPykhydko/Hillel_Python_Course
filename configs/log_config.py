import logging
from pathlib import Path

from rich.console import Console
from rich.logging import RichHandler

from configs.sensitive_data_filter_for_logs import SensitiveDataFilter


def setup_logging():
    root_dir = Path(__file__).resolve().parent.parent
    logs_dir = root_dir / "logs"

    logs_dir.mkdir(exist_ok=True)

    log_file = logs_dir / "general.log"

    console = Console(width=150)

    console_handler = RichHandler(
        console=console,
        show_time=True,
        show_level=True,
        show_path=True,
        rich_tracebacks=True,
        markup=True,
        tracebacks_code_width=False)

    file_handler = logging.FileHandler(log_file)
    file_formatter = logging.Formatter(
        "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
    )
    file_handler.setFormatter(file_formatter)

    logger = logging.getLogger()
    logger.setLevel(logging.DEBUG)

    logger.addHandler(console_handler)
    logger.addHandler(file_handler)

    for handler in logging.getLogger().handlers:
        handler.addFilter(SensitiveDataFilter())