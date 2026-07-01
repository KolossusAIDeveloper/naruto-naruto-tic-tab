"""
Chart Helper - Generate interactive charts for Kolossus AI responses.

Usage in scripts:
    from chart_helper import Chart

    # Simple line chart
    Chart.line("Sales Data", [
        {"x": "Jan", "y": 100},
        {"x": "Feb", "y": 150},
    ]).render()

    # Multi-series chart
    Chart("bar", "Revenue Comparison") \
        .add_series("2024", [{"x": "Q1", "y": 100}, {"x": "Q2", "y": 120}]) \
        .add_series("2025", [{"x": "Q1", "y": 150}, {"x": "Q2", "y": 180}]) \
        .render()

    # From pandas DataFrame
    Chart.from_dataframe(df, chart_type="line", x_col="date", y_col="value").render()
"""

import json
from typing import Any, Dict, List, Optional, Union


class Chart:
    """Helper class to generate interactive chart JSON for Kolossus AI."""

    SUPPORTED_TYPES = [
        "line", "area", "spline", "splineArea", "stepLine", "stepArea",
        "bar", "column", "stackedBar", "stackedColumn",
        "scatter", "bubble", "rangeColumn", "rangeArea",
        "pie", "doughnut", "radialBar",
        "candlestick", "ohlc", "hilo",
        "pyramid", "funnel",
        "polar", "radar",
        "waterfall", "boxPlot", "histogram"
    ]

    def __init__(
        self,
        chart_type: str = "line",
        title: str = "",
        subtitle: str = ""
    ):
        """
        Initialize a chart.

        Args:
            chart_type: Type of chart (line, bar, pie, etc.)
            title: Chart title
            subtitle: Chart subtitle
        """
        self.config: Dict[str, Any] = {
            "type": chart_type if chart_type in self.SUPPORTED_TYPES else "line",
            "title": title,
            "subtitle": subtitle,
            "series": [],
            "options": {
                "legend": True,
                "tooltip": True,
                "animation": True
            }
        }

    def add_series(
        self,
        name: str,
        data: List[Dict[str, Any]],
        color: Optional[str] = None,
        width: Optional[float] = None,
        show_markers: bool = True
    ) -> "Chart":
        """
        Add a data series to the chart.

        Args:
            name: Series name (appears in legend)
            data: List of data points, e.g., [{"x": "Jan", "y": 100}, ...]
            color: Hex color (e.g., "#aaf684")
            width: Line/bar width
            show_markers: Show data point markers (for line charts)

        Returns:
            Self for chaining
        """
        series: Dict[str, Any] = {
            "name": name,
            "data": data
        }
        if color:
            series["color"] = color
        if width is not None:
            series["width"] = width
        if not show_markers:
            series["showMarkers"] = False

        self.config["series"].append(series)
        return self

    def set_options(
        self,
        legend: Optional[bool] = None,
        tooltip: Optional[bool] = None,
        zoom: Optional[bool] = None,
        pan: Optional[bool] = None,
        animation: Optional[bool] = None,
        data_labels: Optional[bool] = None,
        height: Optional[float] = None,
        legend_position: Optional[str] = None
    ) -> "Chart":
        """
        Configure chart options.

        Args:
            legend: Show legend
            tooltip: Show tooltips on hover
            zoom: Enable zoom
            pan: Enable pan
            animation: Enable animations
            data_labels: Show values on data points
            height: Chart height in pixels
            legend_position: "top", "bottom", "left", "right"

        Returns:
            Self for chaining
        """
        opts = self.config["options"]
        if legend is not None:
            opts["legend"] = legend
        if tooltip is not None:
            opts["tooltip"] = tooltip
        if zoom is not None:
            opts["zoom"] = zoom
        if pan is not None:
            opts["pan"] = pan
        if animation is not None:
            opts["animation"] = animation
        if data_labels is not None:
            opts["dataLabels"] = data_labels
        if height is not None:
            opts["height"] = height
        if legend_position is not None:
            opts["legendPosition"] = legend_position
        return self

    def set_axis(
        self,
        axis: str = "x",
        label: Optional[str] = None,
        axis_type: Optional[str] = None,
        min_val: Optional[float] = None,
        max_val: Optional[float] = None,
        interval: Optional[float] = None,
        format_str: Optional[str] = None
    ) -> "Chart":
        """
        Configure axis settings.

        Args:
            axis: "x" or "y"
            label: Axis label
            axis_type: "category", "numeric", "datetime", "logarithmic"
            min_val: Minimum value
            max_val: Maximum value
            interval: Tick interval
            format_str: Number/date format

        Returns:
            Self for chaining
        """
        axis_key = "xAxis" if axis == "x" else "yAxis"
        axis_config: Dict[str, Any] = {}

        if label:
            axis_config["label"] = label
        if axis_type:
            axis_config["type"] = axis_type
        if min_val is not None:
            axis_config["min"] = min_val
        if max_val is not None:
            axis_config["max"] = max_val
        if interval is not None:
            axis_config["interval"] = interval
        if format_str:
            axis_config["format"] = format_str

        if axis_config:
            self.config[axis_key] = axis_config
        return self

    def to_json(self) -> str:
        """Get the chart configuration as JSON string."""
        return json.dumps(self.config, indent=2)

    def to_markdown(self) -> str:
        """Get the chart as a markdown code block."""
        return f"```chart\n{self.to_json()}\n```"

    def to_marker(self) -> str:
        """Get the chart as a [CHART: ...] marker (alternative format)."""
        return f"[CHART: {json.dumps(self.config)}]"

    def render(self, format: str = "markdown") -> None:
        """
        Print the chart (renders inline in Kolossus AI).

        Args:
            format: "markdown" for ```chart block, "marker" for [CHART: ...] marker
        """
        if format == "marker":
            print(self.to_marker())
        else:
            print(self.to_markdown())

    # Convenience class methods for quick chart creation

    @classmethod
    def line(
        cls,
        title: str,
        data: List[Dict[str, Any]],
        series_name: str = "Data",
        **options
    ) -> "Chart":
        """Create a simple line chart."""
        chart = cls("line", title)
        chart.add_series(series_name, data)
        if options:
            chart.set_options(**options)
        return chart

    @classmethod
    def bar(
        cls,
        title: str,
        data: List[Dict[str, Any]],
        series_name: str = "Data",
        **options
    ) -> "Chart":
        """Create a simple bar chart."""
        chart = cls("bar", title)
        chart.add_series(series_name, data)
        if options:
            chart.set_options(**options)
        return chart

    @classmethod
    def column(
        cls,
        title: str,
        data: List[Dict[str, Any]],
        series_name: str = "Data",
        **options
    ) -> "Chart":
        """Create a simple column chart."""
        chart = cls("column", title)
        chart.add_series(series_name, data)
        if options:
            chart.set_options(**options)
        return chart

    @classmethod
    def pie(
        cls,
        title: str,
        data: List[Dict[str, Any]],
        series_name: str = "Data",
        **options
    ) -> "Chart":
        """Create a pie chart."""
        chart = cls("pie", title)
        chart.add_series(series_name, data)
        if options:
            chart.set_options(**options)
        return chart

    @classmethod
    def doughnut(
        cls,
        title: str,
        data: List[Dict[str, Any]],
        series_name: str = "Data",
        **options
    ) -> "Chart":
        """Create a doughnut chart."""
        chart = cls("doughnut", title)
        chart.add_series(series_name, data)
        if options:
            chart.set_options(**options)
        return chart

    @classmethod
    def area(
        cls,
        title: str,
        data: List[Dict[str, Any]],
        series_name: str = "Data",
        **options
    ) -> "Chart":
        """Create an area chart."""
        chart = cls("area", title)
        chart.add_series(series_name, data)
        if options:
            chart.set_options(**options)
        return chart

    @classmethod
    def scatter(
        cls,
        title: str,
        data: List[Dict[str, Any]],
        series_name: str = "Data",
        **options
    ) -> "Chart":
        """Create a scatter chart."""
        chart = cls("scatter", title)
        chart.add_series(series_name, data)
        if options:
            chart.set_options(**options)
        return chart

    @classmethod
    def candlestick(
        cls,
        title: str,
        data: List[Dict[str, Any]],
        series_name: str = "Data",
        **options
    ) -> "Chart":
        """
        Create a candlestick chart.
        Data format: [{"x": "date", "open": n, "high": n, "low": n, "close": n}, ...]
        """
        chart = cls("candlestick", title)
        chart.add_series(series_name, data)
        if options:
            chart.set_options(**options)
        return chart

    @classmethod
    def from_dataframe(
        cls,
        df,
        chart_type: str = "line",
        title: str = "",
        x_col: Optional[str] = None,
        y_cols: Optional[List[str]] = None,
        **options
    ) -> "Chart":
        """
        Create a chart from a pandas DataFrame.

        Args:
            df: pandas DataFrame
            chart_type: Type of chart
            title: Chart title
            x_col: Column to use for x-axis (default: index or first column)
            y_cols: Columns to use for y-axis (default: all numeric columns)
            **options: Additional chart options

        Returns:
            Chart instance
        """
        chart = cls(chart_type, title)

        # Determine x column
        if x_col is None:
            if df.index.name:
                x_values = df.index.tolist()
            else:
                x_col = df.columns[0]
                x_values = df[x_col].tolist()
        else:
            x_values = df[x_col].tolist()

        # Determine y columns
        if y_cols is None:
            # Use all numeric columns except x_col
            numeric_cols = df.select_dtypes(include=['number']).columns.tolist()
            y_cols = [c for c in numeric_cols if c != x_col]

        # Add series for each y column
        for col in y_cols:
            data = [
                {"x": str(x), "y": float(y) if y == y else 0}  # Handle NaN
                for x, y in zip(x_values, df[col].tolist())
            ]
            chart.add_series(col, data)

        if options:
            chart.set_options(**options)

        return chart

    @classmethod
    def from_dict(
        cls,
        data: Dict[str, List[Any]],
        chart_type: str = "line",
        title: str = "",
        x_key: Optional[str] = None,
        **options
    ) -> "Chart":
        """
        Create a chart from a dictionary.

        Args:
            data: Dict like {"labels": [...], "series1": [...], "series2": [...]}
            chart_type: Type of chart
            title: Chart title
            x_key: Key to use for x-axis labels
            **options: Additional chart options

        Returns:
            Chart instance
        """
        chart = cls(chart_type, title)

        # Find x values
        x_key = x_key or "labels" if "labels" in data else list(data.keys())[0]
        x_values = data.get(x_key, list(range(len(list(data.values())[0]))))

        # Add series for each other key
        for key, values in data.items():
            if key == x_key:
                continue
            series_data = [
                {"x": str(x), "y": float(y) if isinstance(y, (int, float)) else 0}
                for x, y in zip(x_values, values)
            ]
            chart.add_series(key, series_data)

        if options:
            chart.set_options(**options)

        return chart


# Convenience function for quick charts
def chart(
    chart_type: str,
    title: str,
    data: Union[List[Dict], Dict[str, List]],
    **options
) -> None:
    """
    Quick function to render a chart.

    Usage:
        chart("line", "Sales", [{"x": "Jan", "y": 100}, {"x": "Feb", "y": 150}])
        chart("bar", "Revenue", {"labels": ["Q1", "Q2"], "sales": [100, 150]})
    """
    if isinstance(data, list):
        Chart(chart_type, title).add_series("Data", data).set_options(**options).render()
    else:
        Chart.from_dict(data, chart_type, title, **options).render()
