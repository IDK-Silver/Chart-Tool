"""Utility functions for data loading, validation, and calculations."""

import pandas as pd
from pathlib import Path
from typing import List, Optional, Tuple


def load_csv(filepath: str, label_column: Optional[str] = None) -> Tuple[pd.DataFrame, str]:
    """
    Load CSV file and return DataFrame with label column name.
    
    Args:
        filepath: Path to CSV file
        label_column: Column name for labels (None = use first column)
        
    Returns:
        Tuple of (DataFrame, label_column_name)
        
    Raises:
        FileNotFoundError: If file doesn't exist
        ValueError: If CSV format is invalid
    """
    path = Path(filepath)
    
    if not path.exists():
        raise FileNotFoundError(f"File not found: {filepath}")
    
    df = pd.read_csv(filepath)
    
    if df.empty:
        raise ValueError("CSV file is empty")
    
    if len(df.columns) < 2:
        raise ValueError("CSV must have at least 2 columns (labels + metrics)")
    
    # Determine label column
    if label_column is None:
        label_column = df.columns[0]
    elif label_column not in df.columns:
        raise ValueError(
            f"Label column '{label_column}' not found. "
            f"Available columns: {list(df.columns)}"
        )
    
    return df, label_column


def validate_metrics(df: pd.DataFrame, metrics: List[str], label_column: str) -> None:
    """
    Validate that all requested metrics exist in DataFrame.
    
    Args:
        df: DataFrame with metric columns
        metrics: List of metric names to validate
        label_column: Name of the label column (to exclude from available metrics)
        
    Raises:
        ValueError: If any metric is not found
    """
    available = set(df.columns) - {label_column}
    missing = set(metrics) - available
    
    if missing:
        raise ValueError(
            f"Metrics not found: {missing}. "
            f"Available metrics: {available}"
        )


def validate_highlight_color(highlights: List[str], colors: List[str]) -> List[str]:
    """
    Validate and adjust highlight/color counts.
    
    Args:
        highlights: List of items to highlight
        colors: List of colors for highlighting
        
    Returns:
        List of colors (adjusted if needed)
    """
    if len(highlights) == 0:
        return []
    
    if len(colors) == 0:
        # No colors provided
        if len(highlights) == 1:
            # Single highlight: use fixed default color
            return ['#E07B54']
        else:
            # Multiple highlights: generate random colors
            return [_generate_random_color() for _ in highlights]
    
    if len(highlights) == len(colors):
        return colors
    
    # Mismatch: use provided colors + generate for the rest
    result = list(colors)
    while len(result) < len(highlights):
        if len(highlights) - len(result) == 1 and len(result) == 0:
            # Only one left and no colors yet: use fixed
            result.append('#E07B54')
        else:
            result.append(_generate_random_color())
    
    return result[:len(highlights)]


def _generate_random_color() -> str:
    """Generate a random hex color from predefined nice colors."""
    import random
    
    nice_colors = [
        '#E07B54', '#3498DB', '#2ECC71', '#9B59B6', '#F39C12',
        '#1ABC9C', '#E74C3C', '#34495E', '#16A085', '#D35400',
        '#8E44AD', '#27AE60', '#2980B9', '#C0392B', '#7F8C8D'
    ]
    return random.choice(nice_colors)


def calc_y_range(
    data: List[float],
    y_min: Optional[float] = None,
    y_max: Optional[float] = None,
    padding: float = 0.1
) -> Tuple[float, float]:
    """
    Calculate Y-axis range with optional padding.
    
    Args:
        data: List of values
        y_min: Manual minimum (None for auto)
        y_max: Manual maximum (None for auto)
        padding: Padding ratio for auto calculation
        
    Returns:
        Tuple of (y_min, y_max)
    """
    data_min = min(data)
    data_max = max(data)
    data_range = data_max - data_min
    
    # Prevent zero range
    if data_range == 0:
        data_range = data_max * 0.1 if data_max != 0 else 1
    
    if y_min is None:
        y_min = data_min - data_range * padding
    
    if y_max is None:
        y_max = data_max + data_range * padding
    
    return (y_min, y_max)


def get_colors(
    labels: List[str],
    highlights: List[str],
    highlight_colors: List[str],
    base_color: str
) -> List[str]:
    """
    Generate color list for all labels.
    
    Args:
        labels: All label names
        highlights: Labels to highlight
        highlight_colors: Colors for highlighted labels
        base_color: Color for non-highlighted labels
        
    Returns:
        List of colors matching label order
    """
    highlight_map = dict(zip(highlights, highlight_colors))
    return [highlight_map.get(label, base_color) for label in labels]
