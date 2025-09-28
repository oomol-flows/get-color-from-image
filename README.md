# Image Color Extractor

A powerful visual workflow tool for extracting colors from images. This project helps you discover the dominant colors and color palettes in any image using advanced algorithms.

## 🎨 What This Tool Does

The Image Color Extractor analyzes any image file and provides you with:

- **Dominant Color**: The most prominent color in your image
- **Color Palette**: A collection of the most important colors from your image
- **Multiple Formats**: Colors available in both RGB and HEX formats for different use cases

## 🚀 Who Can Use This

This tool is designed for anyone who works with images and colors:

- **Designers** - Extract color palettes for design inspiration
- **Artists** - Analyze color compositions in artwork
- **Web Developers** - Get exact color codes for websites
- **Marketing Teams** - Maintain brand color consistency
- **Content Creators** - Find complementary colors for visual content
- **Anyone** - Curious about the colors in their photos

## 📋 Available Blocks (Components)

### Color Extractor Block

**What it does**: Analyzes an image and extracts its most important colors

**Inputs you provide**:
- **Image File**: Upload any image (JPG, PNG, BMP, GIF, WebP)
- **Number of Colors**: How many colors you want in your palette (2-20 colors)
- **Quality Setting**: How detailed the analysis should be (1-10, higher = more accurate)
- **Output Format**: Choose RGB numbers, HEX codes, or both

**What you get back**:
- **Dominant Color**: The single most prominent color
- **Color Palette**: A list of the most important colors in order of prominence

## 🎯 Common Use Cases

### 1. Design Inspiration
Upload a photo of nature, artwork, or any inspiring image to get a professional color palette for your next design project.

### 2. Brand Color Analysis
Analyze your company logo or marketing materials to ensure consistent color usage across all platforms.

### 3. Website Color Schemes
Extract colors from images to create harmonious color schemes for websites and digital interfaces.

### 4. Art and Photography Analysis
Understand the color composition of paintings, photographs, or digital artwork.

### 5. Color Matching
Find exact color codes to match specific shades from physical objects or images.

## 🛠 How to Use

1. **Upload Your Image**: Select any image file from your computer
2. **Configure Settings**:
   - Choose how many colors you want (default: 5)
   - Set quality level (default: 10 for best results)
   - Pick your preferred color format
3. **Run the Analysis**: The tool will process your image
4. **Get Your Results**: Receive the dominant color and full color palette

## 📊 Output Examples

### Dominant Color
```
RGB: [74, 144, 226]
HEX: #4a90e2
```

### Color Palette
```
Color 1: RGB [74, 144, 226] | HEX #4a90e2
Color 2: RGB [45, 62, 80]   | HEX #2d3e50
Color 3: RGB [149, 165, 166] | HEX #95a5a6
Color 4: RGB [241, 196, 15]  | HEX #f1c40f
Color 5: RGB [231, 76, 60]   | HEX #e74c3c
```

## 🔧 Technical Details

- **Algorithm**: Uses the Color Thief algorithm for accurate color extraction
- **Supported Formats**: JPG, JPEG, PNG, BMP, GIF, WebP
- **Color Accuracy**: Advanced sampling techniques ensure representative color selection
- **Performance**: Optimized for quick processing of images up to high resolution

## 🎨 Tips for Best Results

- **High Quality Images**: Better image quality leads to more accurate color extraction
- **Good Lighting**: Images with even lighting produce more representative colors
- **Clear Subjects**: Images with distinct color areas work better than heavily blended images
- **Adjust Quality**: Use higher quality settings (8-10) for precise color matching
- **Experiment with Count**: Try different numbers of colors to find the perfect palette size

## 📝 Project Information

- **Version**: 0.1.0
- **Author**: alwaysmavs
- **License**: Open source
- **Language**: Python-based with visual workflow interface

## 🆘 Support

This tool is part of the OOMOL platform workflow system, designed to make complex image processing tasks accessible to everyone, regardless of technical background.

---

*Transform any image into a beautiful color palette with just a few clicks!*