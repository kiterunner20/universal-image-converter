/**
 * Image Converter Module
 * Handles actual image conversion logic using Canvas API
 */

export const Converter = {
    /**
     * Read a file and return an Image object
     * @param {File} file 
     * @returns {Promise<HTMLImageElement>}
     */
    readImage(file) {
        return new Promise((resolve, reject) => {
            const reader = new FileReader();
            reader.onload = (e) => {
                const img = new Image();
                img.onload = () => resolve(img);
                img.onerror = reject;
                img.src = e.target.result;
            };
            reader.onerror = reject;
            reader.readAsDataURL(file);
        });
    },

    /**
     * Convert raster image to another raster format
     * @param {HTMLImageElement} img 
     * @param {string} format (image/png, image/jpeg, etc.)
     * @param {number} quality (0 to 1)
     * @returns {Promise<Blob>}
     */
    async convertRasterToRaster(img, format, quality = 0.9) {
        const canvas = document.createElement('canvas');
        canvas.width = img.width;
        canvas.height = img.height;
        const ctx = canvas.getContext('2d');

        // Handle transparency for formats that don't support it (JPG, BMP)
        if (format === 'image/jpeg' || format === 'image/bmp') {
            ctx.fillStyle = '#FFFFFF';
            ctx.fillRect(0, 0, canvas.width, canvas.height);
        }

        ctx.drawImage(img, 0, 0);

        return new Promise((resolve) => {
            canvas.toBlob((blob) => {
                resolve(blob);
            }, format, quality);
        });
    },

    /**
     * Convert raster image to SVG (embedding)
     * @param {File} file 
     * @returns {Promise<Blob>}
     */
    async convertRasterToSVG(file) {
        return new Promise((resolve, reject) => {
            const reader = new FileReader();
            reader.onload = (e) => {
                const base64 = e.target.result;
                const img = new Image();
                img.onload = () => {
                    const svgContent = `<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" 
     xmlns:xlink="http://www.w3.org/1999/xlink"
     width="${img.width}" 
     height="${img.height}" 
     viewBox="0 0 ${img.width} ${img.height}">
    <image width="${img.width}" 
           height="${img.height}" 
           xlink:href="${base64}"/>
</svg>`;
                    const blob = new Blob([svgContent], { type: 'image/svg+xml' });
                    resolve(blob);
                };
                img.src = base64;
            };
            reader.onerror = reject;
            reader.readAsDataURL(file);
        });
    },

    /**
     * Main conversion dispatcher
     * @param {File} file 
     * @param {string} targetFormat 
     * @param {number} quality 
     * @returns {Promise<Blob>}
     */
    async convert(file, targetFormat, quality = 0.9) {
        // Special case: Raster to SVG
        if (targetFormat === 'image/svg+xml') {
            return this.convertRasterToSVG(file);
        }

        // Standard Raster conversion
        const img = await this.readImage(file);
        return this.convertRasterToRaster(img, targetFormat, quality);
    }
};
