from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich import box
from rich.text import Text

console = Console()


def print_stats(stats: dict) -> None:
    table = Table(title="Chicago Taxi Trips — Last 30 Days", box=box.ROUNDED)
    table.add_column("Metric", style="bold cyan")
    table.add_column("Value", style="green")

    table.add_row("Total Trips", f"{stats.get('total_trips', 'N/A'):,}")
    table.add_row("Average Fare", f"${stats.get('avg_fare', 'N/A')}")
    table.add_row("Avg Duration", f"{stats.get('avg_duration_minutes', 'N/A')} min")

    console.print(table)

    if stats.get("top_pickup_areas"):
        areas_table = Table(title="Top Pickup Areas", box=box.SIMPLE)
        areas_table.add_column("Area", style="bold yellow")
        areas_table.add_column("Trips", style="magenta", justify="right")
        for area in stats["top_pickup_areas"]:
            areas_table.add_row(str(area["area"]), f"{area['trips']:,}")
        console.print(areas_table)


def print_report(report_text: str) -> None:
    console.print(
        Panel(
            Text(report_text, justify="left"),
            title="[bold blue]Claude Business Report[/bold blue]",
            border_style="blue",
            padding=(1, 2),
        )
    )
