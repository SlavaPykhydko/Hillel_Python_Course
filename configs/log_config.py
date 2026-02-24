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

    logging.basicConfig(
        level=logging.DEBUG,
        # format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
        # format = "%(message)s",
        handlers=[
            RichHandler(
                console=console,
                show_time=True,
                show_level=True,
                show_path=True,
                rich_tracebacks=True,
                markup=True,
                tracebacks_code_width=False),
            logging.FileHandler(log_file)
            # logging.StreamHandler()
        ]
    )

    for handler in logging.getLogger().handlers:
        handler.addFilter(SensitiveDataFilter())