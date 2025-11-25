# 🖼️ Universal Image Converter

A comprehensive Python application for converting images between all major formats including PNG, JPG, WEBP, BMP, TIFF, and SVG.

## Features

✨ **Multi-Format Support**
- Raster formats: PNG, JPG/JPEG, WEBP, BMP, TIFF
- Vector format: SVG

🔄 **Smart Conversion**
- **Raster to Raster**: Direct pixel-based conversion with transparency handling
- **SVG to Raster**: Vector rendering to pixels with custom dimensions
- **Raster to SVG**: Base64 embedding for pseudo-vectorization

📦 **Batch Processing**
- Upload and convert multiple files simultaneously
- Download individual files or all as ZIP

🎨 **User-Friendly Interface**
- Modern Streamlit web UI
- Real-time progress tracking
- Detailed error reporting

## Installation

### Prerequisites
- Python 3.8 or higher
- pip package manager

### Setup

1. **Clone or download this repository**

2. **Install dependencies**:
```bash
pip install -r requirements.txt
```

### Dependencies
- `streamlit`: Web UI framework
- `Pillow`: Raster image processing
- `cairosvg`: SVG to raster conversion
- `svglib`: SVG handling
- `reportlab`: PDF/SVG support

## Usage

### Running the Application

```bash
streamlit run image_converter.py
```

The application will open in your default web browser at `http://localhost:8501`

### How to Use

1. **Select Output Format**: Choose your desired format from the sidebar dropdown
2. **Upload Images**: Click the upload area and select one or more image files
3. **Configure Options** (Optional): Set custom dimensions for SVG to raster conversions
4. **Convert**: Click the "Convert All" button
5. **Download**: Download individual files or all files as a ZIP archive

### Conversion Examples

#### PNG to JPG
- Automatically handles transparency by adding white background
- High-quality JPEG output (95% quality)

#### SVG to PNG
- Renders vector graphics to raster
- Optional custom width/height settings

#### JPG to SVG
- Embeds raster image in SVG wrapper
- Preserves original dimensions
- Base64 encoding for portability

## Code Structure

### Main Components

#### `ImageConverter` Class
The core conversion engine with three main methods:

- **`convert_raster_to_raster()`**: Handles conversions between raster formats
  - Transparency handling for JPG/BMP
  - Quality optimization for JPEG/WEBP
  
- **`convert_svg_to_raster()`**: Renders SVG to raster formats
  - Uses cairosvg for vector rendering
  - Supports custom dimensions
  
- **`convert_raster_to_svg()`**: Embeds raster images in SVG
  - Base64 encoding
  - Proper MIME type detection
  - Dimension preservation

- **`convert()`**: Main dispatcher method
  - Format validation
  - Routing to appropriate conversion method

#### Helper Functions

- **`create_zip_file()`**: Creates ZIP archives for batch downloads
- **`get_file_extension()`**: Extracts and validates file extensions
- **`main()`**: Streamlit UI and application logic

### Error Handling

All conversion methods return a tuple of `(result_bytes, error_message)`:
- On success: `(converted_bytes, None)`
- On failure: `(None, error_description)`

This allows for graceful error handling and user feedback.

## Transparency Handling

When converting images with transparency (RGBA, LA, or palette mode) to formats that don't support it (JPG, BMP):

1. A white RGB background is created
2. The original image is pasted on top
3. The alpha channel is used as a mask

This ensures clean conversions without artifacts.

## Format Details

| Format | Type | Transparency | Compression | Best For |
|--------|------|--------------|-------------|----------|
| PNG | Raster | ✅ Yes | Lossless | Graphics, logos, screenshots |
| JPG | Raster | ❌ No | Lossy | Photos, complex images |
| WEBP | Raster | ✅ Yes | Lossy/Lossless | Web images, modern browsers |
| BMP | Raster | ❌ No | None | Windows compatibility |
| TIFF | Raster | ✅ Yes | Lossless | Professional photography |
| SVG | Vector | ✅ Yes | N/A | Scalable graphics, icons |

## Troubleshooting

### Common Issues

**Issue**: `cairosvg` installation fails
- **Solution**: Install system dependencies:
  - **macOS**: `brew install cairo pkg-config`
  - **Ubuntu/Debian**: `sudo apt-get install libcairo2-dev pkg-config`
  - **Windows**: Download GTK+ runtime from https://github.com/tschoonj/GTK-for-Windows-Runtime-Environment-Installer

**Issue**: SVG conversion produces blank images
- **Solution**: Ensure SVG file is valid and contains visible elements

**Issue**: Out of memory with large files
- **Solution**: Process files individually or reduce SVG output dimensions

## License

This project is open source and available for educational and commercial use.

## Contributing

Contributions are welcome! Please feel free to submit issues or pull requests.

## Author

Built by a Senior Python Developer with expertise in image processing and web applications.
