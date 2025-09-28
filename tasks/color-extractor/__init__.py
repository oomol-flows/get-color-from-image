#region generated meta
import typing
class Inputs(typing.TypedDict):
    image_path: str
    color_count: float
    quality: float
    output_format: typing.Literal["rgb", "hex", "both"]
class Outputs(typing.TypedDict):
    dominant_color: typing.NotRequired[dict]
    palette: typing.NotRequired[list[dict]]
#endregion

from oocana import Context
from colorthief import ColorThief
import os
import plotly.graph_objects as go
from plotly.subplots import make_subplots

def rgb_to_hex(rgb):
    """Convert RGB tuple to hex string"""
    return f"#{rgb[0]:02x}{rgb[1]:02x}{rgb[2]:02x}"


def main(params: Inputs, _context: Context) -> Outputs:
    """
    Extract colors from image using Color Thief algorithm

    Args:
        params: Input parameters containing image path and extraction settings
        context: OOMOL context object

    Returns:
        Extracted color information and visualization
    """

    image_path = params["image_path"]
    color_count = int(params["color_count"])
    quality = int(params["quality"])
    output_format = params["output_format"]

    # Validate image file exists
    if not os.path.exists(image_path):
        raise ValueError(f"Image file not found: {image_path}")

    try:
        # Initialize ColorThief
        color_thief = ColorThief(image_path)

        # Extract color palette (includes dominant color as first item)
        palette_rgb = color_thief.get_palette(color_count=color_count, quality=quality)

        # First color in palette is the dominant color
        dominant_rgb = palette_rgb[0] if palette_rgb else color_thief.get_color(quality=quality)

        # Format dominant color
        dominant_color = {}
        if output_format in ["rgb", "both"]:
            dominant_color["rgb"] = list(dominant_rgb)
        if output_format in ["hex", "both"]:
            dominant_color["hex"] = rgb_to_hex(dominant_rgb)

        # Format palette
        palette = []
        for color_rgb in palette_rgb:
            color_info = {}
            if output_format in ["rgb", "both"]:
                color_info["rgb"] = list(color_rgb)
            if output_format in ["hex", "both"]:
                color_info["hex"] = rgb_to_hex(color_rgb)
            palette.append(color_info)

        # Create color preview visualization with subplots
        fig = make_subplots(
            rows=2, cols=1,
            row_heights=[0.4, 0.6],
            subplot_titles=("Dominant Color", f"Color Palette ({len(palette)} colors)"),
            vertical_spacing=0.15
        )

        # Display dominant color
        dominant_hex = dominant_color.get("hex", rgb_to_hex(dominant_color["rgb"]))
        dominant_rgb_text = f"RGB({dominant_color['rgb'][0]}, {dominant_color['rgb'][1]}, {dominant_color['rgb'][2]})" if "rgb" in dominant_color else ""
        dominant_hex_text = dominant_hex if "hex" in dominant_color else ""
        dominant_hover_text = f"{dominant_rgb_text}<br>{dominant_hex_text}" if dominant_rgb_text and dominant_hex_text else (dominant_rgb_text or dominant_hex_text)

        fig.add_trace(go.Bar(
            x=[0],
            y=[1],
            marker_color=dominant_hex,
            name="Dominant Color",
            text=dominant_hex,
            textposition="inside",
            textfont=dict(
                color="white" if sum(dominant_color.get("rgb", [0,0,0])) < 400 else "black",
                size=14
            ),
            hovertemplate=f"<b>Dominant Color</b><br>{dominant_hover_text}<extra></extra>",
            showlegend=False,
            width=0.8
        ), row=1, col=1)

        # Display color palette
        x_positions = list(range(len(palette)))
        hex_colors = [color_info.get("hex", rgb_to_hex(color_info["rgb"]))
                     for color_info in palette]

        for i, (hex_color, color_info) in enumerate(zip(hex_colors, palette)):
            rgb_text = f"RGB({color_info['rgb'][0]}, {color_info['rgb'][1]}, {color_info['rgb'][2]})" if "rgb" in color_info else ""
            hex_text = hex_color if "hex" in color_info else ""
            hover_text = f"{rgb_text}<br>{hex_text}" if rgb_text and hex_text else (rgb_text or hex_text)

            fig.add_trace(go.Bar(
                x=[i],
                y=[1],
                marker_color=hex_color,
                name=f"Color {i+1}",
                text=hex_text,
                textposition="inside",
                textfont=dict(color="white" if sum(color_info.get("rgb", [0,0,0])) < 400 else "black"),
                hovertemplate=f"<b>Color {i+1}</b><br>{hover_text}<extra></extra>",
                showlegend=False
            ), row=2, col=1)

        # Update layout
        fig.update_layout(
            height=400,
            margin=dict(l=50, r=50, t=100, b=50),
            plot_bgcolor="white"
        )

        # Update x-axes
        fig.update_xaxes(showticklabels=False, showgrid=False, row=1, col=1)
        fig.update_xaxes(
            tickmode='array',
            tickvals=x_positions,
            ticktext=[f"#{i+1}" for i in x_positions],
            title_text="Colors",
            row=2, col=1
        )

        # Update y-axes
        fig.update_yaxes(showticklabels=False, showgrid=False, row=1, col=1)
        fig.update_yaxes(showticklabels=False, showgrid=False, row=2, col=1)

        # Show the color preview
        fig.show()

        return {
            "dominant_color": dominant_color,
            "palette": palette
        }

    except Exception as e:
        raise ValueError(f"Color extraction failed: {str(e)}")