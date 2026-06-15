from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.progress import track
from rich import box
import subprocess, sys, re, time

console = Console()

# ── Header ──────────────────────────────────────────────
console.print(Panel.fit(
    "[bold cyan]DPI Engine — Deep Packet Inspection[/bold cyan]\n"
    "[dim]Packet analyzer with SNI-based app detection[/dim]",
    border_style="cyan"
))

# ── Get input ───────────────────────────────────────────
pcap_in  = sys.argv[1] if len(sys.argv) > 1 else "test_dpi.pcap"
pcap_out = sys.argv[2] if len(sys.argv) > 2 else "output.pcap"

console.print(f"\n[bold]Input:[/bold]  [green]{pcap_in}[/green]")
console.print(f"[bold]Output:[/bold] [green]{pcap_out}[/green]\n")

# ── Run engine ──────────────────────────────────────────
console.print("[yellow]Running DPI engine...[/yellow]")
time.sleep(0.5)

result = subprocess.run(
    ["./dpi_simple", pcap_in, pcap_out],
    capture_output=True, text=True
)
raw = result.stdout

# ── Parse domains ───────────────────────────────────────
domains = re.findall(r"- (.+?) -> (.+)", raw)

# ── Parse stats ─────────────────────────────────────────
total     = re.search(r"Total Packets:\s+(\d+)", raw)
forwarded = re.search(r"Forwarded:\s+(\d+)", raw)
dropped   = re.search(r"Dropped:\s+(\d+)", raw)

# ── Stats panel ─────────────────────────────────────────
t = total.group(1)     if total     else "?"
f = forwarded.group(1) if forwarded else "?"
d = dropped.group(1)   if dropped   else "?"

console.print(Panel(
    f"[white]Total Packets :[/white]  [bold cyan]{t}[/bold cyan]\n"
    f"[white]Forwarded     :[/white]  [bold green]{f}[/bold green]\n"
    f"[white]Dropped       :[/white]  [bold red]{d}[/bold red]",
    title="[bold]Statistics[/bold]",
    border_style="blue",
    expand=False
))

# ── Domains table ───────────────────────────────────────
if domains:
    table = Table(
        title="Detected Applications",
        box=box.ROUNDED,
        border_style="cyan",
        header_style="bold magenta"
    )
    table.add_column("Domain", style="white")
    table.add_column("App", style="bold green")

    for domain, app in domains:
        blocked = "BLOCKED" in app.upper()
        app_display = f"[bold red]{app} 🚫[/bold red]" if blocked else f"[green]{app}[/green]"
        table.add_row(domain.strip(), app_display)

    console.print(table)

console.print(f"\n[bold green]✓ Done![/bold green] Output saved to [cyan]{pcap_out}[/cyan]\n")
