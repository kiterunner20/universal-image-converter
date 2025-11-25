import { Converter } from './converter.js';

// State
const state = {
    files: [],
    targetFormat: 'image/png', // Default
    quality: 0.9
};

// DOM Elements
const dropZone = document.getElementById('dropZone');
const fileInput = document.getElementById('fileInput');
const fileList = document.getElementById('fileList');
const controls = document.getElementById('controls');
const formatSelect = document.getElementById('formatSelect');
const qualityGroup = document.getElementById('qualityGroup');
const qualityRange = document.getElementById('qualityRange');
const qualityValue = document.getElementById('qualityValue');
const convertBtn = document.getElementById('convertBtn');
const loader = convertBtn.querySelector('.loader');
const btnText = convertBtn.querySelector('span');

// Event Listeners
dropZone.addEventListener('dragover', (e) => {
    e.preventDefault();
    dropZone.classList.add('dragover');
});

dropZone.addEventListener('dragleave', () => {
    dropZone.classList.remove('dragover');
});

dropZone.addEventListener('drop', (e) => {
    e.preventDefault();
    dropZone.classList.remove('dragover');
    handleFiles(e.dataTransfer.files);
});

fileInput.addEventListener('change', (e) => {
    handleFiles(e.target.files);
});

formatSelect.addEventListener('change', (e) => {
    state.targetFormat = e.target.value;

    // Show quality slider for JPG/WEBP
    if (state.targetFormat === 'image/jpeg' || state.targetFormat === 'image/webp') {
        qualityGroup.style.display = 'block';
    } else {
        qualityGroup.style.display = 'none';
    }
});

qualityRange.addEventListener('input', (e) => {
    const val = e.target.value;
    qualityValue.textContent = `${val}%`;
    state.quality = val / 100;
});

convertBtn.addEventListener('click', startConversion);

// Functions
function handleFiles(fileListObj) {
    const newFiles = Array.from(fileListObj).filter(file => file.type.startsWith('image/'));

    if (newFiles.length > 0) {
        state.files = [...state.files, ...newFiles];
        renderFileList();
        controls.style.display = 'grid';
    }
}

function renderFileList() {
    fileList.innerHTML = '';

    state.files.forEach((file, index) => {
        const item = document.createElement('div');
        item.className = 'file-item';

        // Create preview
        const reader = new FileReader();
        reader.onload = (e) => {
            item.querySelector('.file-preview').src = e.target.result;
        };
        reader.readAsDataURL(file);

        item.innerHTML = `
            <img class="file-preview" src="">
            <div class="file-info">
                <div class="file-name" title="${file.name}">${file.name}</div>
                <div class="file-meta">
                    <span>${(file.size / 1024).toFixed(1)} KB</span>
                    <span>•</span>
                    <span>${file.type.split('/')[1].toUpperCase()}</span>
                </div>
            </div>
            <div class="file-status status-pending" id="status-${index}">Ready</div>
        `;

        fileList.appendChild(item);
    });
}

async function startConversion() {
    if (state.files.length === 0) return;

    setLoading(true);
    const zip = new JSZip();
    let convertedCount = 0;

    try {
        for (let i = 0; i < state.files.length; i++) {
            const file = state.files[i];
            const statusEl = document.getElementById(`status-${i}`);

            statusEl.textContent = 'Converting...';
            statusEl.className = 'file-status status-pending';

            try {
                const blob = await Converter.convert(file, state.targetFormat, state.quality);

                // Add to ZIP
                const ext = state.targetFormat.split('/')[1].replace('svg+xml', 'svg').replace('jpeg', 'jpg');
                const fileName = file.name.substring(0, file.name.lastIndexOf('.')) || file.name;
                zip.file(`${fileName}.${ext}`, blob);

                statusEl.textContent = 'Done';
                statusEl.className = 'file-status status-success';
                convertedCount++;

            } catch (error) {
                console.error(error);
                statusEl.textContent = 'Error';
                statusEl.className = 'file-status status-error';
            }
        }

        if (convertedCount > 0) {
            // Generate ZIP
            const content = await zip.generateAsync({ type: "blob" });

            // Trigger download
            const link = document.createElement('a');
            link.href = URL.createObjectURL(content);
            link.download = "converted_images.zip";
            link.click();

            // Reset
            setTimeout(() => {
                if (confirm('Conversion complete! Clear file list?')) {
                    state.files = [];
                    renderFileList();
                    controls.style.display = 'none';
                }
            }, 1000);
        }

    } catch (error) {
        console.error('Batch conversion error:', error);
        alert('An error occurred during conversion.');
    } finally {
        setLoading(false);
    }
}

function setLoading(isLoading) {
    convertBtn.disabled = isLoading;
    if (isLoading) {
        loader.style.display = 'block';
        btnText.textContent = 'Processing...';
    } else {
        loader.style.display = 'none';
        btnText.textContent = 'Convert All';
    }
}
