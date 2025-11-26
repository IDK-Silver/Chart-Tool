"""Command-line interface using Typer."""

import typer
from typing import List, Optional
from pathlib import Path

from .utils import (
    load_csv,
    validate_metrics,
    validate_highlight_color,
    calc_y_range,
    get_colors
)
from .plot import single_chart, combined_chart

app = typer.Typer(
    name="chart-tool",
    help="Generate comparison bar charts from CSV data.",
    add_completion=False
)


@app.command()
def main(
    input: str = typer.Option(
        ...,
        "--input", "-i",
        help="Path to CSV file"
    ),
    output: str = typer.Option(
        ...,
        "--output", "-o",
        help="Path to output image"
    ),
    metric: List[str] = typer.Option(
        ...,
        "--metric", "-m",
        help="Metric column(s) to plot"
    ),
    label_column: Optional[str] = typer.Option(
        None,
        "--label-column", "-l",
        help="Column name for X-axis labels (default: first column)"
    ),
    highlight: Optional[List[str]] = typer.Option(
        None,
        "--highlight",
        help="Item(s) to highlight"
    ),
    color: Optional[List[str]] = typer.Option(
        None,
        "--color",
        help="Color(s) for highlighted items"
    ),
    title: Optional[str] = typer.Option(
        None,
        "--title", "-t",
        help="Chart title"
    ),
    subtitle: Optional[str] = typer.Option(
        None,
        "--subtitle", "-s",
        help="Chart subtitle"
    ),
    width: float = typer.Option(
        14.0,
        "--width",
        help="Figure width in inches"
    ),
    height: float = typer.Option(
        7.0,
        "--height",
        help="Figure height in inches"
    ),
    y_min: Optional[float] = typer.Option(
        None,
        "--y-min",
        help="Y-axis minimum value"
    ),
    y_max: Optional[float] = typer.Option(
        None,
        "--y-max",
        help="Y-axis maximum value"
    ),
    break_axis: bool = typer.Option(
        False,
        "--break-axis",
        help="Show break axis marker"
    ),
    sort: str = typer.Option(
        "desc",
        "--sort",
        help="Sort order: asc, desc, none"
    ),
    dpi: int = typer.Option(
        200,
        "--dpi",
        help="Output resolution"
    ),
    base_color: str = typer.Option(
        "#B8B8B8",
        "--base-color",
        help="Color for non-highlighted items"
    )
):
    """Generate comparison bar charts from CSV data."""
    
    # Handle None lists
    highlight = highlight or []
    color = color or []
    
    # Adjust colors if needed
    if highlight:
        color = validate_highlight_color(highlight, color)
    
    # Load CSV
    try:
        df, label_col = load_csv(input, label_column)
    except (FileNotFoundError, ValueError) as e:
        typer.echo(f"Error: {e}", err=True)
        raise typer.Exit(code=1)
    
    # Validate metrics
    try:
        validate_metrics(df, metric, label_col)
    except ValueError as e:
        typer.echo(f"Error: {e}", err=True)
        raise typer.Exit(code=1)
    
    # Validate sort
    if sort not in ['asc', 'desc', 'none']:
        typer.echo(f"Error: Invalid sort option '{sort}'. Use: asc, desc, none", err=True)
        raise typer.Exit(code=1)
    
    # Get labels
    labels = df[label_col].tolist()
    
    # Check highlighted items exist
    for item in highlight:
        if item not in labels:
            typer.echo(f"Warning: '{item}' not found in data", err=True)
    
    # Generate chart
    if len(metric) == 1:
        # Single chart
        metric_name = metric[0]
        values = df[metric_name].tolist()
        colors = get_colors(labels, highlight, color, base_color)
        y_range = calc_y_range(values, y_min, y_max)
        
        single_chart(
            labels=labels,
            values=values,
            colors=colors,
            highlights=highlight,
            metric_name=metric_name,
            title=title,
            subtitle=subtitle,
            y_range=y_range,
            width=width,
            height=height,
            break_axis=break_axis,
            sort=sort,
            output_path=output,
            dpi=dpi
        )
    else:
        # Combined chart
        metrics_data = {}
        for metric_name in metric:
            values = df[metric_name].tolist()
            colors = get_colors(labels, highlight, color, base_color)
            y_range = calc_y_range(values, y_min, y_max)
            metrics_data[metric_name] = (values, colors, y_range)
        
        combined_chart(
            labels=labels,
            metrics_data=metrics_data,
            highlights=highlight,
            title=title,
            subtitle=subtitle,
            width=width,
            height=height,
            break_axis=break_axis,
            sort=sort,
            output_path=output,
            dpi=dpi,
            base_color=base_color
        )
    
    typer.echo(f"Chart saved to: {output}")


if __name__ == "__main__":
    app()
