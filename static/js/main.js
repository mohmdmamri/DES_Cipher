// static/js/main.js

document.addEventListener('DOMContentLoaded', function() {
    // Initialize Notyf
    const notyf = new Notyf({
        duration: 5000,
        position: {
            x: 'center',
            y: 'top',
        },
        dismissible: true,
        types: [
            {
                type: 'success',
                background: '#1a202c',
                icon: { className: 'fas fa-check-circle', tagName: 'i', color: '#38a169' },
                progressBar: true
            },
            {
                type: 'error',
                background: '#1a202c',
                icon: { className: 'fas fa-times-circle', tagName: 'i', color: '#e53e3e' },
                progressBar: true
            }
        ]
    });

    // Function to show notifications
    window.showNotification = function(type, message) {
        notyf.open({ type: type, message: message });
    }

    // --- Check for notification data from Flask ---
    const notificationData = document.body.dataset.notification;
    if (notificationData) {
        const notification = JSON.parse(notificationData);
        if (notification) {
            showNotification(notification.type, notification.message);
        }
    }


    // --- Existing Logic ---
    const modeSelect = document.getElementById('mode');
    const ivContainer = document.getElementById('iv-container');
    const paddingSelect = document.getElementById('padding');
    const padCharContainer = document.getElementById('pad-char-container');

    function toggleFields() {
        if (modeSelect && ivContainer) {
            ivContainer.style.display = modeSelect.value === 'CBC' ? 'block' : 'none';
        }
        if (paddingSelect && padCharContainer) {
            padCharContainer.style.display = paddingSelect.value === 'PAD_NORMAL' ? 'block' : 'none';
        }
    }

    if (modeSelect) modeSelect.addEventListener('change', toggleFields);
    if (paddingSelect) paddingSelect.addEventListener('change', toggleFields);

    toggleFields(); // Initial check

    // --- Dynamic Tooltip Update Logic ---
    const tooltips = {
        padding: {
            select: document.getElementById('padding'),
            tooltipTextElement: document.getElementById('padding-tooltip-text'),
            texts: {
                'PAD_PKCS5': 'الخيار الموصى به. يضيف عددًا من البايتات يساوي الفراغ المتبقي، مما يضمن عدم حدوث أخطاء عند فك التشفير.',
                'PAD_NORMAL': 'يضيف حرفًا محددًا من اختيارك لتكملة الكتلة. قد يكون غير آمن إذا كان الحرف موجودًا في نهاية النص الأصلي.'
            }
        },
        mode: {
            select: document.getElementById('mode'),
            tooltipTextElement: document.getElementById('mode-tooltip-text'),
            texts: {
                'ECB': 'وضع بسيط يقوم بتشفير كل كتلة بشكل مستقل. غير آمن للبيانات التي تحتوي على أنماط متكررة (مثل الصور).',
                'CBC': 'الخيار الأكثر أمانًا. يربط كل كتلة بالكتلة التي تسبقها باستخدام IV، مما يخفي الأنماط المتكررة.'
            }
        }
    };

    function updateTooltip(type) {
        const config = tooltips[type];
        if (config && config.select && config.tooltipTextElement) {
            const selectedValue = config.select.value;
            config.tooltipTextElement.textContent = config.texts[selectedValue];
        }
    }

    // Add event listeners and update tooltips on page load
    if (tooltips.padding.select) {
        tooltips.padding.select.addEventListener('change', () => updateTooltip('padding'));
        updateTooltip('padding'); // Initial update
    }
    if (tooltips.mode.select) {
        tooltips.mode.select.addEventListener('change', () => updateTooltip('mode'));
        updateTooltip('mode'); // Initial update
    }
});


// --- Global functions that can be called from HTML (onclick) ---

// Function to copy text to clipboard
function copyResult(elementId) {
    const resultText = document.getElementById(elementId);
    resultText.select();
    resultText.setSelectionRange(0, 99999);
    navigator.clipboard.writeText(resultText.value).then(() => {
        showNotification('success', 'تم نسخ النتيجة بنجاح!');
    }).catch(err => {
        showNotification('error', 'فشل النسخ!');
    });
}

// Function to generate a random 8-byte IV
function generateIV() {
    const chars = 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789';
    let result = '';
    for (let i = 0; i < 8; i++) {
        result += chars.charAt(Math.floor(Math.random() * chars.length));
    }
    const ivInput = document.getElementById('iv-input');
    if (ivInput) {
        ivInput.value = result;
        showNotification('success', 'تم توليد IV عشوائي بنجاح!');
    }
}