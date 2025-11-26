"""Plotting functions for generating bar charts."""

import matplotlib.pyplot as plt
import numpy as np
from typing import List, Optional, Tuple

# Set default font
plt.rcParams['font.family'] = 'DejaVu Sans'
plt.rcParams['axes.unicode_minus'] = False


def _add_break_axis_marker(ax) -> None:
    """Add break axis marker at bottom left of axes."""
    d = 0.012
    kwargs = dict(transform=ax.transAxes, color='k', clip_on=False, linewidth=1.2)
    ax.plot((-d, +d), (-0.008, 0.012), **kwargs)
    ax.plot((-d, +d), (0.012, 0.032), **kwargs)
    ax.text(-0.02, -0.06, '0', transform=ax.transAxes, fontsize=12, ha='center', va='top')


def _style_axes(ax) -> None:
    """Apply common styling to axes."""
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    ax.spines['left'].set_linewidth(1.2)
    ax.spines['bottom'].set_linewidth(1.2)
    ax.yaxis.grid(True, linestyle='-', alpha=0.3, color='gray')
    ax.set_axisbelow(True)


def single_chart(
    labels: List[str],
    values: List[float],
    colors: List[str],
    highlights: List[str],
    metric_name: str,
    title: Optional[str],
    subtitle: Optional[str],
    y_range: Tuple[float, float],
    width: float,
    height: float,
    break_axis: bool,
    sort: str,
    output_path: str,
    dpi: int
) -> None:
    """
    Generate a single metric bar chart.
    
    Args:
        labels: List of label names
        values: List of metric values
        colors: List of colors for each label
        highlights: Labels to highlight (for bold text)
        metric_name: Name of the metric (for Y-axis label)
        title: Chart title (None for auto)
        subtitle: Subtitle text (None for none)
        y_range: Tuple of (y_min, y_max)
        width: Figure width in inches
        height: Figure height in inches
        break_axis: Whether to show break axis marker
        sort: Sort order ('asc', 'desc', 'none')
        output_path: Path to save the chart
        dpi: Output resolution
    """
    # Sort data
    if sort == 'desc':
        sorted_indices = np.argsort(values)[::-1]
    elif sort == 'asc':
        sorted_indices = np.argsort(values)
    else:
        sorted_indices = list(range(len(values)))
    
    sorted_labels = [labels[i] for i in sorted_indices]
    sorted_values = [values[i] for i in sorted_indices]
    sorted_colors = [colors[i] for i in sorted_indices]
    
    # Create figure
    fig, ax = plt.subplots(figsize=(width, height), facecolor='white')
    ax.set_facecolor('white')
    
    # Draw bars
    bars = ax.bar(range(len(sorted_labels)), sorted_values, color=sorted_colors, width=0.65)
    ax.set_ylim(y_range)
    
    # Add value labels
    for bar, val, label in zip(bars, sorted_values, sorted_labels):
        is_highlight = label in highlights
        fontweight = 'bold' if is_highlight else 'normal'
        color = sorted_colors[sorted_labels.index(label)] if is_highlight else '#333333'
        fontsize = 15 if is_highlight else 13
        ax.annotate(f'{val:.2f}',
                   xy=(bar.get_x() + bar.get_width() / 2, bar.get_height()),
                   xytext=(0, 5),
                   textcoords="offset points",
                   ha='center', va='bottom',
                   fontsize=fontsize, fontweight=fontweight, color=color)
    
    # Title
    chart_title = title if title else f'{metric_name}'
    ax.set_title(chart_title, fontsize=24, fontweight='bold', pad=15)
    
    # Subtitle
    if subtitle:
        ax.text(0.5, 1.08, subtitle, transform=ax.transAxes,
               ha='center', fontsize=14, style='italic', color='#333333')
    
    # Y-axis label
    ax.set_ylabel(metric_name, fontsize=15, fontweight='bold')
    
    # X-axis labels
    ax.set_xticks(range(len(sorted_labels)))
    ax.set_xticklabels(sorted_labels, rotation=45, ha='right', fontsize=13)
    ax.tick_params(axis='y', labelsize=12)
    
    # Style
    _style_axes(ax)
    
    # Break axis marker
    if break_axis:
        _add_break_axis_marker(ax)
    
    plt.tight_layout()
    plt.savefig(output_path, dpi=dpi, bbox_inches='tight', facecolor='white')
    plt.close()


def combined_chart(
    labels: List[str],
    metrics_data: dict,  # {metric_name: (values, colors, y_range)}
    highlights: List[str],
    title: Optional[str],
    subtitle: Optional[str],
    width: float,
    height: float,
    break_axis: bool,
    sort: str,
    output_path: str,
    dpi: int,
    base_color: str
) -> None:
    """
    Generate a combined chart with multiple metrics.
    
    Args:
        labels: List of label names
        metrics_data: Dict mapping metric names to (values, colors, y_range)
        highlights: Labels to highlight
        title: Overall chart title
        subtitle: Subtitle text
        width: Base figure width per subplot
        height: Figure height
        break_axis: Whether to show break axis marker
        sort: Sort order
        output_path: Path to save the chart
        dpi: Output resolution
        base_color: Color for non-highlighted labels
    """
    n_metrics = len(metrics_data)
    fig_width = width * n_metrics
    
    fig, axes = plt.subplots(1, n_metrics, figsize=(fig_width, height), facecolor='white')
    
    # Handle single metric case
    if n_metrics == 1:
        axes = [axes]
    
    for ax, (metric_name, (values, colors, y_range)) in zip(axes, metrics_data.items()):
        # Sort data
        if sort == 'desc':
            sorted_indices = np.argsort(values)[::-1]
        elif sort == 'asc':
            sorted_indices = np.argsort(values)
        else:
            sorted_indices = list(range(len(values)))
        
        sorted_labels = [labels[i] for i in sorted_indices]
        sorted_values = [values[i] for i in sorted_indices]
        sorted_colors = [colors[i] for i in sorted_indices]
        
        # Draw bars
        bars = ax.bar(range(len(sorted_labels)), sorted_values, color=sorted_colors, width=0.7)
        ax.set_ylim(y_range)
        
        # Add value labels
        for bar, val, label in zip(bars, sorted_values, sorted_labels):
            is_highlight = label in highlights
            fontweight = 'bold' if is_highlight else 'normal'
            color = sorted_colors[sorted_labels.index(label)] if is_highlight else '#333333'
            fontsize = 13 if is_highlight else 11
            ax.annotate(f'{val:.2f}',
                       xy=(bar.get_x() + bar.get_width() / 2, bar.get_height()),
                       xytext=(0, 3),
                       textcoords="offset points",
                       ha='center', va='bottom',
                       fontsize=fontsize, fontweight=fontweight, color=color)
        
        # Subplot title (metric name)
        ax.set_title(metric_name, fontsize=20, fontweight='bold', pad=12)
        ax.set_ylabel(metric_name, fontsize=14, fontweight='bold')
        
        # X-axis labels
        ax.set_xticks(range(len(sorted_labels)))
        ax.set_xticklabels(sorted_labels, rotation=50, ha='right', fontsize=11)
        ax.tick_params(axis='y', labelsize=11)
        
        # Style
        _style_axes(ax)
        
        # Break axis marker
        if break_axis:
            d = 0.015
            kwargs = dict(transform=ax.transAxes, color='k', clip_on=False, linewidth=1)
            ax.plot((-d, +d), (-0.01, 0.01), **kwargs)
            ax.plot((-d, +d), (0.015, 0.035), **kwargs)
            ax.text(-0.03, -0.08, '0', transform=ax.transAxes, fontsize=11, ha='center')
    
    # Overall title
    if title:
        fig.suptitle(title, fontsize=24, fontweight='bold', y=1.02)
    
    # Subtitle
    if subtitle:
        subtitle_y = 0.94 if title else 1.02
        fig.text(0.5, subtitle_y, subtitle, ha='center', fontsize=14, style='italic', color='#333333')
    
    # Legend
    if highlights:
        from matplotlib.patches import Patch
        legend_elements = []
        
        # Add highlighted items to legend
        highlight_colors = []
        for item in highlights:
            for metric_name, (values, colors, _) in metrics_data.items():
                idx = labels.index(item)
                highlight_colors.append(colors[idx])
                break
        
        for item, color in zip(highlights, highlight_colors):
            legend_elements.append(Patch(facecolor=color, label=f'{item} (Ours)'))
        
        legend_elements.append(Patch(facecolor=base_color, label='Baselines'))
        fig.legend(handles=legend_elements, loc='upper left', bbox_to_anchor=(0.02, 0.98), fontsize=13)
    
    plt.tight_layout(rect=[0, 0, 1, 0.94] if title else [0, 0, 1, 1])
    plt.savefig(output_path, dpi=dpi, bbox_inches='tight', facecolor='white')
    plt.close()
