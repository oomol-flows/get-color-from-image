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

        return {
            "dominant_color": dominant_color,
            "palette": palette
        }

    except Exception as e:
        raise ValueError(f"Color extraction failed: {str(e)}")