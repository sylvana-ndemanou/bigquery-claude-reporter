import sys
from dotenv import load_dotenv
from rich.console import Console
from rich.progress import Progress, SpinnerColumn, TextColumn

from src.bq_client import get_taxi_stats
from src.claude_client import generate_report
from src.report import print_stats, print_report

load_dotenv()
console = Console()


def main():
    with Progress(
        SpinnerColumn(),
        TextColumn("[progress.description]{task.description}"),
        console=console,
        transient=True,
    ) as progress:
        task = progress.add_task("Querying BigQuery...", total=None)
        try:
            stats = get_taxi_stats()
        except Exception as e:
            console.print(f"[red]BigQuery error:[/red] {e}")
            sys.exit(1)

        progress.update(task, description="Generating report with Claude...")
        try:
            report = generate_report(stats)
        except Exception as e:
            console.print(f"[red]Claude API error:[/red] {e}")
            sys.exit(1)

    print_stats(stats)
    console.print()
    print_report(report)


if __name__ == "__main__":
    main()
