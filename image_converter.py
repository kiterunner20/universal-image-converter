"""
Universal Image Converter
A comprehensive image conversion tool supporting PNG, JPG, WEBP, BMP, TIFF, and SVG formats.
"""

import io
import base64
import zipfile
from pathlib import Path
from typing import List, Tuple, Optional
from PIL import Image
import cairosvg
import streamlit as st


class ImageConverter:
    """Handles all image conversion operations."""
    
    RASTER_FORMATS = {'PNG', 'JPG', 'JPEG', 'WEBP', 'BMP', 'TIFF'}
    VECTOR_FORMATS = {'SVG'}
    ALL_FORMATS = RASTER_FORMATS | VECTOR_FORMATS
    
    @staticmethod
    def convert_raster_to_raster(input_bytes: bytes, input_format: str, 
                                 output_format: str) -> Tuple[bytes, str]:
        """
        Convert between raster image formats.
        
        Args:
            input_bytes: Input image bytes
            input_format: Source format (e.g., 'PNG')
            output_format: Target format (e.g., 'JPG')
            
        Returns:
            Tuple of (converted_bytes, error_message)
        """
        try:
            # Open the image
            img = Image.open(io.BytesIO(input_bytes))
            
            # Handle transparency for formats that don't support it
            if output_format.upper() in ['JPG', 'JPEG', 'BMP'] and img.mode in ['RGBA', 'LA', 'P']:
                # Create a white background
                background = Image.new('RGB', img.size, (255, 255, 255))
                if img.mode == 'P':
                    img = img.convert('RGBA')
                background.paste(img, mask=img.split()[-1] if img.mode == 'RGBA' else None)
                img = background
            elif img.mode not in ['RGB', 'L'] and output_format.upper() not in ['PNG', 'TIFF']:
                img = img.convert('RGB')
            
            # Save to bytes
            output_buffer = io.BytesIO()
            save_format = 'JPEG' if output_format.upper() == 'JPG' else output_format.upper()
            
            # Set quality for JPEG and WEBP
            save_kwargs = {}
            if save_format in ['JPEG', 'WEBP']:
                save_kwargs['quality'] = 95
            
            img.save(output_buffer, format=save_format, **save_kwargs)
            output_buffer.seek(0)
            
            return output_buffer.getvalue(), None
            
        except Exception as e:
            return None, f"Error converting raster to raster: {str(e)}"
    
    @staticmethod
    def convert_svg_to_raster(input_bytes: bytes, output_format: str, 
                             width: Optional[int] = None, 
                             height: Optional[int] = None) -> Tuple[bytes, str]:
        """
        Convert SVG to raster format.
        
        Args:
            input_bytes: SVG file bytes
            output_format: Target format (e.g., 'PNG')
            width: Optional output width
            height: Optional output height
            
        Returns:
            Tuple of (converted_bytes, error_message)
        """
        try:
            # Convert SVG to PNG using cairosvg
            png_bytes = cairosvg.svg2png(
                bytestring=input_bytes,
                output_width=width,
                output_height=height
            )
            
            # If target format is PNG, return directly
            if output_format.upper() == 'PNG':
                return png_bytes, None
            
            # Otherwise, convert PNG to target format
            return ImageConverter.convert_raster_to_raster(
                png_bytes, 'PNG', output_format
            )
            
        except Exception as e:
            return None, f"Error converting SVG to raster: {str(e)}"
    
    @staticmethod
    def convert_raster_to_svg(input_bytes: bytes, input_format: str) -> Tuple[bytes, str]:
        """
        Convert raster image to SVG by embedding it.
        
        Args:
            input_bytes: Input image bytes
            input_format: Source format (e.g., 'PNG')
            
        Returns:
            Tuple of (converted_bytes, error_message)
        """
        try:
            # Open image to get dimensions
            img = Image.open(io.BytesIO(input_bytes))
            width, height = img.size
            
            # Encode image to base64
            base64_data = base64.b64encode(input_bytes).decode('utf-8')
            
            # Determine MIME type
            mime_types = {
                'PNG': 'image/png',
                'JPG': 'image/jpeg',
                'JPEG': 'image/jpeg',
                'WEBP': 'image/webp',
                'BMP': 'image/bmp',
                'TIFF': 'image/tiff'
            }
            mime_type = mime_types.get(input_format.upper(), 'image/png')
            
            # Create SVG wrapper
            svg_content = f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" 
     xmlns:xlink="http://www.w3.org/1999/xlink"
     width="{width}" 
     height="{height}" 
     viewBox="0 0 {width} {height}">
    <image width="{width}" 
           height="{height}" 
           xlink:href="data:{mime_type};base64,{base64_data}"/>
</svg>'''
            
            return svg_content.encode('utf-8'), None
            
        except Exception as e:
            return None, f"Error converting raster to SVG: {str(e)}"
    
    @classmethod
    def convert(cls, input_bytes: bytes, input_format: str, 
                output_format: str, **kwargs) -> Tuple[bytes, str]:
        """
        Main conversion dispatcher.
        
        Args:
            input_bytes: Input file bytes
            input_format: Source format
            output_format: Target format
            **kwargs: Additional parameters (e.g., width, height for SVG)
            
        Returns:
            Tuple of (converted_bytes, error_message)
        """
        input_fmt = input_format.upper()
        output_fmt = output_format.upper()
        
        # Validate formats
        if input_fmt not in cls.ALL_FORMATS or output_fmt not in cls.ALL_FORMATS:
            return None, f"Unsupported format: {input_format} or {output_format}"
        
        # Same format - return as is
        if input_fmt == output_fmt:
            return input_bytes, None
        
        # SVG to Raster
        if input_fmt in cls.VECTOR_FORMATS and output_fmt in cls.RASTER_FORMATS:
            return cls.convert_svg_to_raster(
                input_bytes, output_fmt, 
                kwargs.get('width'), kwargs.get('height')
            )
        
        # Raster to SVG
        if input_fmt in cls.RASTER_FORMATS and output_fmt in cls.VECTOR_FORMATS:
            return cls.convert_raster_to_svg(input_bytes, input_fmt)
        
        # Raster to Raster
        if input_fmt in cls.RASTER_FORMATS and output_fmt in cls.RASTER_FORMATS:
            return cls.convert_raster_to_raster(input_bytes, input_fmt, output_fmt)
        
        return None, "Unsupported conversion path"


def create_zip_file(files: List[Tuple[str, bytes]]) -> bytes:
    """
    Create a ZIP file from multiple files.
    
    Args:
        files: List of (filename, file_bytes) tuples
        
    Returns:
        ZIP file bytes
    """
    zip_buffer = io.BytesIO()
    with zipfile.ZipFile(zip_buffer, 'w', zipfile.ZIP_DEFLATED) as zip_file:
        for filename, file_bytes in files:
            zip_file.writestr(filename, file_bytes)
    zip_buffer.seek(0)
    return zip_buffer.getvalue()


def get_file_extension(filename: str) -> str:
    """Extract file extension from filename."""
    return Path(filename).suffix[1:].upper()


def main():
    """Main Streamlit application."""
    
    # Page configuration
    st.set_page_config(
        page_title="Universal Image Converter",
        page_icon="🖼️",
        layout="wide"
    )
    
    # Header
    st.title("🖼️ Universal Image Converter")
    st.markdown("""
    Convert images between **PNG**, **JPG**, **WEBP**, **BMP**, **TIFF**, and **SVG** formats.
    Upload single or multiple files for batch processing.
    """)
    
    # Sidebar for settings
    with st.sidebar:
        st.header("⚙️ Conversion Settings")
        
        output_format = st.selectbox(
            "Output Format",
            options=['PNG', 'JPG', 'WEBP', 'BMP', 'TIFF', 'SVG'],
            index=0
        )
        
        st.markdown("---")
        st.markdown("### SVG to Raster Options")
        use_custom_size = st.checkbox("Custom output size for SVG", value=False)
        
        svg_width = None
        svg_height = None
        if use_custom_size:
            svg_width = st.number_input("Width (px)", min_value=1, value=800)
            svg_height = st.number_input("Height (px)", min_value=1, value=600)
        
        st.markdown("---")
        st.markdown("""
        ### Supported Conversions
        - **Raster ↔ Raster**: Direct pixel conversion
        - **SVG → Raster**: Vector rendering
        - **Raster → SVG**: Image embedding
        """)
    
    # File uploader
    uploaded_files = st.file_uploader(
        "Upload Images",
        type=['png', 'jpg', 'jpeg', 'webp', 'bmp', 'tiff', 'svg'],
        accept_multiple_files=True,
        help="Upload one or more image files to convert"
    )
    
    if uploaded_files:
        st.success(f"✅ {len(uploaded_files)} file(s) uploaded")
        
        # Display uploaded files
        with st.expander("📁 Uploaded Files", expanded=True):
            cols = st.columns(min(len(uploaded_files), 4))
            for idx, uploaded_file in enumerate(uploaded_files):
                with cols[idx % 4]:
                    st.text(f"📄 {uploaded_file.name}")
                    st.caption(f"Size: {uploaded_file.size / 1024:.2f} KB")
        
        # Convert button
        if st.button("🔄 Convert All", type="primary", use_container_width=True):
            converted_files = []
            errors = []
            
            # Progress bar
            progress_bar = st.progress(0)
            status_text = st.empty()
            
            for idx, uploaded_file in enumerate(uploaded_files):
                # Update progress
                progress = (idx + 1) / len(uploaded_files)
                progress_bar.progress(progress)
                status_text.text(f"Converting {uploaded_file.name}...")
                
                try:
                    # Read file bytes
                    input_bytes = uploaded_file.read()
                    input_format = get_file_extension(uploaded_file.name)
                    
                    # Convert
                    converted_bytes, error = ImageConverter.convert(
                        input_bytes,
                        input_format,
                        output_format,
                        width=svg_width,
                        height=svg_height
                    )
                    
                    if error:
                        errors.append(f"❌ {uploaded_file.name}: {error}")
                    else:
                        # Generate output filename
                        base_name = Path(uploaded_file.name).stem
                        output_filename = f"{base_name}.{output_format.lower()}"
                        converted_files.append((output_filename, converted_bytes))
                        
                except Exception as e:
                    errors.append(f"❌ {uploaded_file.name}: {str(e)}")
            
            # Clear progress
            progress_bar.empty()
            status_text.empty()
            
            # Display results
            if errors:
                st.error("### ⚠️ Conversion Errors")
                for error in errors:
                    st.error(error)
            
            if converted_files:
                st.success(f"### ✅ Successfully converted {len(converted_files)} file(s)")
                
                # Download options
                if len(converted_files) == 1:
                    # Single file download
                    filename, file_bytes = converted_files[0]
                    st.download_button(
                        label=f"⬇️ Download {filename}",
                        data=file_bytes,
                        file_name=filename,
                        mime=f"image/{output_format.lower()}",
                        use_container_width=True
                    )
                else:
                    # Multiple files - create ZIP
                    zip_bytes = create_zip_file(converted_files)
                    st.download_button(
                        label=f"⬇️ Download All as ZIP ({len(converted_files)} files)",
                        data=zip_bytes,
                        file_name=f"converted_images.zip",
                        mime="application/zip",
                        use_container_width=True
                    )
                    
                    # Individual downloads
                    with st.expander("📥 Download Individual Files"):
                        cols = st.columns(min(len(converted_files), 3))
                        for idx, (filename, file_bytes) in enumerate(converted_files):
                            with cols[idx % 3]:
                                st.download_button(
                                    label=f"⬇️ {filename}",
                                    data=file_bytes,
                                    file_name=filename,
                                    mime=f"image/{output_format.lower()}",
                                    key=f"download_{idx}"
                                )
    else:
        st.info("👆 Upload one or more images to get started")
        
        # Example usage
        with st.expander("💡 How to Use"):
            st.markdown("""
            1. **Select Output Format**: Choose your desired output format from the sidebar
            2. **Upload Images**: Click the upload area and select one or more images
            3. **Configure Options**: (Optional) Set custom dimensions for SVG conversions
            4. **Convert**: Click the "Convert All" button
            5. **Download**: Download individual files or all files as a ZIP
            
            ### Format Support
            - **PNG**: Lossless, supports transparency
            - **JPG/JPEG**: Lossy compression, no transparency
            - **WEBP**: Modern format, smaller file sizes
            - **BMP**: Uncompressed bitmap
            - **TIFF**: High-quality, supports multiple pages
            - **SVG**: Vector format (raster images will be embedded)
            """)


if __name__ == "__main__":
    main()
