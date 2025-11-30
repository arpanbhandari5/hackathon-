// Ag// Language options (English, Nepali, Magar, Gurung)
const languages = {
    english: 'English',
    nepali: 'नेपाली',
    magar: 'मगर',
    gurung: 'गुरुङ'
}; Mobile App JavaScript
const API_BASE_URL = 'http://localhost:5000/api';
let currentLanguage = 'english';
let currentSection = 'home';

// Language options (English, Nepali, Magar, Gurung)
const languages = {
    english: 'English',
    nepali: 'à¤¨à¥‡à¤ªà¤¾à¤²à¥€',
    magar: 'à¤®à¤—à¤°',
    gurung: 'à¤—à¥à¤°à¥à¤™'
};

// UI text translations
const translations = {
    english: {
        title: 'ðŸŒ¾ AgriSathi',
        subtitle: 'Your Farming Companion',
        photo: 'Photo',
        calendar: 'Calendar',
        weather: 'Weather',
        profile: 'Profile',
        diseaseDetection: 'Disease Detection',
        diseaseDetectionDesc: 'Take crop photos to identify diseases',
        weatherAlerts: 'Weather Alerts',
        weatherAlertsDesc: 'Get weather and farming updates',
        farmingCalendar: 'Farming Calendar',
        farmingCalendarDesc: 'Learn optimal planting and harvesting times',
        quickActions: 'Quick Actions',
        takePicture: 'Take Picture',
        selectImage: 'Select Image',
        analyzing: 'Analyzing...',
        loading: 'Loading...',
        healthy: 'Healthy',
        disease: 'Disease',
        confidence: 'Confidence',
        treatment: 'Treatment',
        prevention: 'Prevention',
        recommendations: 'Recommendations',
        latestAlerts: 'ðŸ”” Latest Alerts',
        currentCondition: 'Partly Cloudy'
    },
    nepali: {
        title: 'ðŸŒ¾ AgriSathi',
        subtitle: 'à¤¤à¤ªà¤¾à¤ˆà¤‚à¤•à¥‹ à¤–à¥‡à¤¤à¥€ à¤¸à¤¾à¤¥à¥€',
        photo: 'à¤«à¥‹à¤Ÿà¥‹',
        calendar: 'à¤ªà¤žà¥à¤šà¤¾à¤™à¥à¤—',
        weather: 'à¤®à¥Œà¤¸à¤®',
        profile: 'à¤ªà¥à¤°à¥‹à¤«à¤¾à¤‡à¤²',
        diseaseDetection: 'à¤°à¥‹à¤— à¤ªà¤¹à¤¿à¤šà¤¾à¤¨',
        diseaseDetectionDesc: 'à¤¬à¤¾à¤²à¥€à¤•à¥‹ à¤«à¥‹à¤Ÿà¥‹ à¤–à¤¿à¤šà¥‡à¤° à¤°à¥‹à¤— à¤¥à¤¾à¤¹à¤¾ à¤ªà¤¾à¤‰à¤¨à¥à¤¹à¥‹à¤¸à¥',
        weatherAlerts: 'à¤®à¥Œà¤¸à¤® à¤šà¥‡à¤¤à¤¾à¤µà¤¨à¥€',
        weatherAlertsDesc: 'à¤®à¥Œà¤¸à¤® à¤° à¤–à¥‡à¤¤à¥€ à¤¸à¤®à¥à¤¬à¤¨à¥à¤§à¥€ à¤…à¤ªà¤¡à¥‡à¤Ÿ',
        farmingCalendar: 'à¤–à¥‡à¤¤à¥€ à¤ªà¤žà¥à¤šà¤¾à¤™à¥à¤—',
        farmingCalendarDesc: 'à¤°à¥‹à¤ªà¥à¤¨à¥‡ à¤° à¤•à¤¾à¤Ÿà¥à¤¨à¥‡ à¤‰à¤¤à¥à¤¤à¤® à¤¸à¤®à¤¯ à¤œà¤¾à¤¨à¥à¤¨à¥à¤¹à¥‹à¤¸à¥',
        quickActions: 'à¤¦à¥à¤°à¥à¤¤ à¤•à¤¾à¤°à¥à¤¯à¤¹à¤°à¥‚',
        takePicture: 'à¤«à¥‹à¤Ÿà¥‹ à¤–à¤¿à¤šà¥à¤¨à¥à¤¹à¥‹à¤¸à¥',
        selectImage: 'à¤¤à¤¸à¥à¤µà¤¿à¤° à¤›à¤¾à¤¨à¥à¤¨à¥à¤¹à¥‹à¤¸à¥',
        analyzing: 'à¤µà¤¿à¤¶à¥à¤²à¥‡à¤·à¤£ à¤—à¤°à¥à¤¦à¥ˆ...',
        loading: 'à¤²à¥‹à¤¡ à¤—à¤°à¥à¤¦à¥ˆ...',
        healthy: 'à¤¸à¥à¤µà¤¸à¥à¤¥',
        disease: 'à¤°à¥‹à¤—',
        confidence: 'à¤µà¤¿à¤¶à¥à¤µà¤¾à¤¸',
        treatment: 'à¤‰à¤ªà¤šà¤¾à¤°',
        prevention: 'à¤°à¥‹à¤•à¤¥à¤¾à¤®',
        recommendations: 'à¤¸à¥à¤à¤¾à¤µ',
        latestAlerts: 'ðŸ”” à¤¤à¤¾à¤œà¤¾ à¤¸à¥‚à¤šà¤¨à¤¾à¤¹à¤°à¥‚',
        currentCondition: 'à¤†à¤‚à¤¶à¤¿à¤• à¤¬à¤¾à¤¦à¤²'
    },
    magar: {
        title: 'ðŸŒ¾ AgriSathi',
        subtitle: 'à¤¤à¤ªà¤¾à¤ˆà¤‚à¤•à¥‹ à¤–à¥‡à¤¤à¥€ à¤¸à¤¾à¤¥à¥€',
        photo: 'à¤«à¥‹à¤Ÿà¥‹',
        calendar: 'à¤ªà¤žà¥à¤šà¤¾à¤™à¥à¤—',
        weather: 'à¤®à¥Œà¤¸à¤®',
        profile: 'à¤ªà¥à¤°à¥‹à¤«à¤¾à¤‡à¤²',
        diseaseDetection: 'à¤°à¥‹à¤— à¤ªà¤¹à¤¿à¤šà¤¾à¤¨',
        diseaseDetectionDesc: 'à¤¬à¤¾à¤²à¥€à¤•à¥‹ à¤«à¥‹à¤Ÿà¥‹ à¤–à¤¿à¤šà¥‡à¤° à¤°à¥‹à¤— à¤¥à¤¾à¤¹à¤¾ à¤ªà¤¾à¤‰à¤¨à¥à¤¹à¥‹à¤¸à¥',
        weatherAlerts: 'à¤®à¥Œà¤¸à¤® à¤šà¥‡à¤¤à¤¾à¤µà¤¨à¥€',
        weatherAlertsDesc: 'à¤®à¥Œà¤¸à¤® à¤° à¤–à¥‡à¤¤à¥€ à¤¸à¤®à¥à¤¬à¤¨à¥à¤§à¥€ à¤…à¤ªà¤¡à¥‡à¤Ÿ',
        farmingCalendar: 'à¤–à¥‡à¤¤à¥€ à¤ªà¤žà¥à¤šà¤¾à¤™à¥à¤—',
        farmingCalendarDesc: 'à¤°à¥‹à¤ªà¥à¤¨à¥‡ à¤° à¤•à¤¾à¤Ÿà¥à¤¨à¥‡ à¤‰à¤¤à¥à¤¤à¤® à¤¸à¤®à¤¯ à¤œà¤¾à¤¨à¥à¤¨à¥à¤¹à¥‹à¤¸à¥',
        quickActions: 'à¤¦à¥à¤°à¥à¤¤ à¤•à¤¾à¤°à¥à¤¯à¤¹à¤°à¥‚',
        takePicture: 'à¤«à¥‹à¤Ÿà¥‹ à¤–à¤¿à¤šà¥à¤¨à¥à¤¹à¥‹à¤¸à¥',
        selectImage: 'à¤¤à¤¸à¥à¤µà¤¿à¤° à¤›à¤¾à¤¨à¥à¤¨à¥à¤¹à¥‹à¤¸à¥',
        analyzing: 'à¤µà¤¿à¤¶à¥à¤²à¥‡à¤·à¤£ à¤—à¤°à¥à¤¦à¥ˆ...',
        loading: 'à¤²à¥‹à¤¡ à¤—à¤°à¥à¤¦à¥ˆ...',
        healthy: 'à¤¸à¥à¤µà¤¸à¥à¤¥',
        disease: 'à¤°à¥‹à¤—',
        confidence: 'à¤µà¤¿à¤¶à¥à¤µà¤¾à¤¸',
        treatment: 'à¤‰à¤ªà¤šà¤¾à¤°',
        prevention: 'à¤°à¥‹à¤•à¤¥à¤¾à¤®',
        recommendations: 'à¤¸à¥à¤à¤¾à¤µ',
        latestAlerts: 'ðŸ”” à¤¤à¤¾à¤œà¤¾ à¤¸à¥‚à¤šà¤¨à¤¾à¤¹à¤°à¥‚',
        currentCondition: 'à¤†à¤‚à¤¶à¤¿à¤• à¤¬à¤¾à¤¦à¤²'
    },
    gurung: {
        title: 'ðŸŒ¾ AgriSathi',
        subtitle: 'à¤¤à¤ªà¤¾à¤ˆà¤‚à¤•à¥‹ à¤–à¥‡à¤¤à¥€ à¤¸à¤¾à¤¥à¥€',
        photo: 'à¤«à¥‹à¤Ÿà¥‹',
        calendar: 'à¤ªà¤žà¥à¤šà¤¾à¤™à¥à¤—',
        weather: 'à¤®à¥Œà¤¸à¤®',
        profile: 'à¤ªà¥à¤°à¥‹à¤«à¤¾à¤‡à¤²',
        diseaseDetection: 'à¤°à¥‹à¤— à¤ªà¤¹à¤¿à¤šà¤¾à¤¨',
        diseaseDetectionDesc: 'à¤¬à¤¾à¤²à¥€à¤•à¥‹ à¤«à¥‹à¤Ÿà¥‹ à¤–à¤¿à¤šà¥‡à¤° à¤°à¥‹à¤— à¤¥à¤¾à¤¹à¤¾ à¤ªà¤¾à¤‰à¤¨à¥à¤¹à¥‹à¤¸à¥',
        weatherAlerts: 'à¤®à¥Œà¤¸à¤® à¤šà¥‡à¤¤à¤¾à¤µà¤¨à¥€',
        weatherAlertsDesc: 'à¤®à¥Œà¤¸à¤® à¤° à¤–à¥‡à¤¤à¥€ à¤¸à¤®à¥à¤¬à¤¨à¥à¤§à¥€ à¤…à¤ªà¤¡à¥‡à¤Ÿ',
        farmingCalendar: 'à¤–à¥‡à¤¤à¥€ à¤ªà¤žà¥à¤šà¤¾à¤™à¥à¤—',
        farmingCalendarDesc: 'à¤°à¥‹à¤ªà¥à¤¨à¥‡ à¤° à¤•à¤¾à¤Ÿà¥à¤¨à¥‡ à¤‰à¤¤à¥à¤¤à¤® à¤¸à¤®à¤¯ à¤œà¤¾à¤¨à¥à¤¨à¥à¤¹à¥‹à¤¸à¥',
        quickActions: 'à¤¦à¥à¤°à¥à¤¤ à¤•à¤¾à¤°à¥à¤¯à¤¹à¤°à¥‚',
        takePicture: 'à¤«à¥‹à¤Ÿà¥‹ à¤–à¤¿à¤šà¥à¤¨à¥à¤¹à¥‹à¤¸à¥',
        selectImage: 'à¤¤à¤¸à¥à¤µà¤¿à¤° à¤›à¤¾à¤¨à¥à¤¨à¥à¤¹à¥‹à¤¸à¥',
        analyzing: 'à¤µà¤¿à¤¶à¥à¤²à¥‡à¤·à¤£ à¤—à¤°à¥à¤¦à¥ˆ...',
        loading: 'à¤²à¥‹à¤¡ à¤—à¤°à¥à¤¦à¥ˆ...',
        healthy: 'à¤¸à¥à¤µà¤¸à¥à¤¥',
        disease: 'à¤°à¥‹à¤—',
        confidence: 'à¤µà¤¿à¤¶à¥à¤µà¤¾à¤¸',
        treatment: 'à¤‰à¤ªà¤šà¤¾à¤°',
        prevention: 'à¤°à¥‹à¤•à¤¥à¤¾à¤®',
        recommendations: 'à¤¸à¥à¤à¤¾à¤µ',
        latestAlerts: 'ðŸ”” à¤¤à¤¾à¤œà¤¾ à¤¸à¥‚à¤šà¤¨à¤¾à¤¹à¤°à¥‚',
        currentCondition: 'à¤†à¤‚à¤¶à¤¿à¤• à¤¬à¤¾à¤¦à¤²'
    }
};

// Initialize mobile app
document.addEventListener('DOMContentLoaded', function() {
    initializeMobileApp();
    updateMobileUILanguage(); // Initialize with current language
    loadWeatherSummary();
    checkOnlineStatus();
    requestLocationPermission();
});

function initializeMobileApp() {
    // Service Worker registration for offline functionality
    if ('serviceWorker' in navigator) {
        navigator.serviceWorker.register('/static/js/sw.js')
            .then(function(registration) {
                console.log('SW registered:', registration);
            })
            .catch(function(error) {
                console.log('SW registration failed:', error);
            });
    }

    // Request notification permission
    if ('Notification' in window) {
        Notification.requestPermission();
    }

    // Add touch event listeners for better mobile experience
    addTouchEventListeners();
}

function addTouchEventListeners() {
    // Add touch feedback for buttons
    const cards = document.querySelectorAll('.quick-action-card');
    cards.forEach(card => {
        card.addEventListener('touchstart', function() {
            this.style.transform = 'scale(0.98)';
        });
        
        card.addEventListener('touchend', function() {
            this.style.transform = 'scale(1)';
        });
    });
}

// Navigation
function showSection(sectionName) {
    // Hide all sections
    const sections = document.querySelectorAll('.section');
    sections.forEach(section => section.classList.add('hidden'));
    
    // Show selected section
    document.getElementById(sectionName + 'Section').classList.remove('hidden');
    
    // Update navigation
    const navItems = document.querySelectorAll('.nav-item');
    navItems.forEach(item => item.classList.remove('active'));
    event.target.closest('.nav-item').classList.add('active');
    
    currentSection = sectionName;

    // Load section-specific data
    if (sectionName === 'weather') {
        getWeatherMobile();
    } else if (sectionName === 'calendar') {
        getCalendarAdviceMobile();
    }
}

// Quick navigation functions
function showCamera() {
    showSection('camera');
}

function showCalendar() {
    showSection('calendar');
}

function showWeather() {
    showSection('weather');
}

function showAlerts() {
    showSection('alerts');
}

// Language switching
function toggleLanguage() {
    const langKeys = Object.keys(languages);
    const currentIndex = langKeys.indexOf(currentLanguage);
    const nextIndex = (currentIndex + 1) % langKeys.length;
    currentLanguage = langKeys[nextIndex];
    
    document.getElementById('currentLang').textContent = languages[currentLanguage];
    updateMobileUILanguage();
}

function updateMobileUILanguage() {
    // Update UI text based on selected language
    const t = translations[currentLanguage];
    
    // Fallback to nepali if translation not found for magar/gurung
    if (!t) {
        console.warn(`Translation not found for ${currentLanguage}, falling back to nepali`);
        const fallbackT = translations['nepali'];
        updateUIWithTranslations(fallbackT);
        return;
    }
    
    updateUIWithTranslations(t);
}

function updateUIWithTranslations(t) {
    // Update header
    const headerTitle = document.getElementById('headerTitle');
    const headerSubtitle = document.getElementById('headerSubtitle');
    if (headerTitle) headerTitle.textContent = t.title;
    if (headerSubtitle) headerSubtitle.textContent = t.subtitle;
    
    // Update navigation items
    const navPhoto = document.getElementById('navPhoto');
    const navCalendar = document.getElementById('navCalendar');
    const navWeather = document.getElementById('navWeather');
    const navProfile = document.getElementById('navProfile');
    
    if (navPhoto) navPhoto.textContent = t.photo;
    if (navCalendar) navCalendar.textContent = t.calendar;
    if (navWeather) navWeather.textContent = t.weather;
    if (navProfile) navProfile.textContent = t.profile;
    
    // Update quick action cards
    const diseaseDetectionTitle = document.getElementById('diseaseDetectionTitle');
    const diseaseDetectionDesc = document.getElementById('diseaseDetectionDesc');
    const weatherAlertsTitle = document.getElementById('weatherAlertsTitle');
    const weatherAlertsDesc = document.getElementById('weatherAlertsDesc');
    const farmingCalendarTitle = document.getElementById('farmingCalendarTitle');
    const farmingCalendarDesc = document.getElementById('farmingCalendarDesc');
    
    if (diseaseDetectionTitle) diseaseDetectionTitle.textContent = t.diseaseDetection;
    if (diseaseDetectionDesc) diseaseDetectionDesc.textContent = t.diseaseDetectionDesc;
    if (weatherAlertsTitle) weatherAlertsTitle.textContent = t.weatherAlerts;
    if (weatherAlertsDesc) weatherAlertsDesc.textContent = t.weatherAlertsDesc;
    if (farmingCalendarTitle) farmingCalendarTitle.textContent = t.farmingCalendar;
    if (farmingCalendarDesc) farmingCalendarDesc.textContent = t.farmingCalendarDesc;
    
    // Update other elements
    const currentCondition = document.getElementById('currentCondition');
    if (currentCondition) currentCondition.textContent = t.currentCondition;
    
    // Update buttons
    const takePictureBtn = document.querySelector('button[onclick="takePicture()"]');
    if (takePictureBtn) takePictureBtn.textContent = t.takePicture;
    
    console.log('Language changed to:', currentLanguage);
}

// Camera functionality
function takePicture() {
    document.getElementById('mobileImageInput').click();
}

document.getElementById('mobileImageInput').addEventListener('change', function(event) {
    const file = event.target.files[0];
    if (file) {
        const reader = new FileReader();
        reader.onload = function(e) {
            document.getElementById('previewImageMobile').src = e.target.result;
            document.getElementById('imagePreviewMobile').classList.remove('hidden');
        };
        reader.readAsDataURL(file);
    }
});

// Disease diagnosis for mobile
async function diagnoseMobile() {
    const fileInput = document.getElementById('mobileImageInput');
    const file = fileInput.files[0];
    
    if (!file) {
        showMobileAlert('à¤•à¥ƒà¤ªà¤¯à¤¾ à¤ªà¤¹à¤¿à¤²à¥‡ à¤«à¥‹à¤Ÿà¥‹ à¤–à¤¿à¤šà¥à¤¨à¥à¤¹à¥‹à¤¸à¥', 'warning');
        return;
    }
    
    showLoading();
    
    try {
        const formData = new FormData();
        formData.append('image', file);
        formData.append('language', currentLanguage);
        
        const response = await fetch(`${API_BASE_URL}/diagnose`, {
            method: 'POST',
            body: formData
        });
        
        const result = await response.json();
        displayMobileDiagnosisResult(result);
        
        // Send notification if permission granted
        if (Notification.permission === 'granted') {
            new Notification('AgriSathi', {
                body: 'à¤°à¥‹à¤— à¤ªà¤¹à¤¿à¤šà¤¾à¤¨ à¤ªà¥‚à¤°à¤¾ à¤­à¤¯à¥‹!',
                icon: '/static/images/icon-192.png'
            });
        }
        
    } catch (error) {
        console.error('Error:', error);
        showMobileAlert('à¤°à¥‹à¤— à¤ªà¤¹à¤¿à¤šà¤¾à¤¨ à¤—à¤°à¥à¤¨ à¤¸à¤•à¤¿à¤à¤¨à¥¤ à¤•à¥ƒà¤ªà¤¯à¤¾ à¤«à¥‡à¤°à¤¿ à¤ªà¥à¤°à¤¯à¤¾à¤¸ à¤—à¤°à¥à¤¨à¥à¤¹à¥‹à¤¸à¥à¥¤', 'danger');
    } finally {
        hideLoading();
    }
}

function displayMobileDiagnosisResult(result) {
    const resultDiv = document.getElementById('diagnosisResultMobile');
    
    if (result.success) {
        const isHealthy = result.is_healthy;
        const cardClass = isHealthy ? 'success-card' : 'danger-card';
        const icon = isHealthy ? 'âœ…' : 'âš ï¸';
        
        let html = `
            <div class="${cardClass}">
                <strong>${icon} ${result.info.name}</strong>
                <br>
                <small><strong>à¤²à¤•à¥à¤·à¤£:</strong> ${result.info.symptoms}</small>
                <br>
                <small><strong>à¤‰à¤ªà¤šà¤¾à¤°:</strong> ${result.info.treatment}</small>
                <br>
                <small><strong>à¤µà¤¿à¤¶à¥à¤µà¤¸à¤¨à¥€à¤¯à¤¤à¤¾:</strong> ${(result.confidence * 100).toFixed(1)}%</small>
            </div>
        `;
        
        if (result.recommendations && result.recommendations.length > 0) {
            html += `<div class="mt-3">
                <h6>à¤¸à¥à¤à¤¾à¤µà¤¹à¤°à¥‚:</h6>
                <ul style="font-size: 0.9rem;">`;
            result.recommendations.forEach(rec => {
                html += `<li>${rec}</li>`;
            });
            html += `</ul></div>`;
        }
        
        resultDiv.innerHTML = html;
        resultDiv.classList.remove('hidden');
        
        // Vibrate on mobile devices
        if (navigator.vibrate) {
            navigator.vibrate(200);
        }
    } else {
        showMobileAlert(result.message || 'à¤°à¥‹à¤— à¤ªà¤¹à¤¿à¤šà¤¾à¤¨ à¤—à¤°à¥à¤¨ à¤¸à¤•à¤¿à¤à¤¨', 'danger');
    }
}

// Calendar advice for mobile
async function getCalendarAdviceMobile() {
    const culture = document.getElementById('mobileCultureSelect').value;
    const crop = document.getElementById('mobileCropSelect').value;
    
    try {
        const response = await fetch(`${API_BASE_URL}/calendar/advice?culture=${culture}&crop=${crop}&language=${currentLanguage}`);
        const result = await response.json();
        displayMobileCalendarResult(result);
    } catch (error) {
        console.error('Error:', error);
        showMobileAlert('à¤ªà¤žà¥à¤šà¤¾à¤™à¥à¤— à¤œà¤¾à¤¨à¤•à¤¾à¤°à¥€ à¤ªà¥à¤°à¤¾à¤ªà¥à¤¤ à¤—à¤°à¥à¤¨ à¤¸à¤•à¤¿à¤à¤¨', 'warning');
    }
}

function displayMobileCalendarResult(result) {
    const resultDiv = document.getElementById('calendarResultMobile');
    
    let html = `
        <div class="alert-card">
            <strong>ðŸ“… ${result.culture} à¤ªà¤žà¥à¤šà¤¾à¤™à¥à¤—</strong>
            <br>
            <small>à¤¹à¤¾à¤²à¤•à¥‹ à¤®à¤¹à¤¿à¤¨à¤¾: ${result.current_month}</small>
            <br>
            <small>à¤¬à¤¾à¤²à¥€: ${result.crop}</small>
        </div>
    `;
    
    if (result.planting_advice) {
        const isCurrentSeason = result.planting_advice.is_current_season;
        const cardClass = isCurrentSeason ? 'success-card' : 'alert-card';
        
        html += `
            <div class="${cardClass}">
                <strong>ðŸŒ± ${result.planting_advice.description}</strong>
                <br>
                <small>à¤®à¥Œà¤¸à¤®: ${result.planting_advice.season}</small>
                ${isCurrentSeason ? '<br><small>âœ… à¤…à¤¹à¤¿à¤²à¥‡ à¤°à¥‹à¤ªà¥à¤¨à¤•à¥‹ à¤‰à¤¤à¥à¤¤à¤® à¤¸à¤®à¤¯!</small>' : ''}
            </div>
        `;
    }
    
    if (result.general_advice && result.general_advice.length > 0) {
        html += `<div class="mt-2">
            <strong>à¤¸à¤²à¥à¤²à¤¾à¤¹à¤¹à¤°à¥‚:</strong>
            <ul style="font-size: 0.85rem; margin: 5px 0;">`;
        result.general_advice.slice(0, 3).forEach(advice => {
            html += `<li>${advice}</li>`;
        });
        html += `</ul></div>`;
    }
    
    resultDiv.innerHTML = html;
}

// Weather for mobile
async function getWeatherMobile() {
    const location = document.getElementById('mobileLocationSelect').value;
    
    try {
        const response = await fetch(`${API_BASE_URL}/weather/alerts?location=${location}&language=${currentLanguage}`);
        const result = await response.json();
        displayMobileWeatherResult(result);
    } catch (error) {
        console.error('Error:', error);
        showMobileAlert('à¤®à¥Œà¤¸à¤® à¤œà¤¾à¤¨à¤•à¤¾à¤°à¥€ à¤ªà¥à¤°à¤¾à¤ªà¥à¤¤ à¤—à¤°à¥à¤¨ à¤¸à¤•à¤¿à¤à¤¨', 'warning');
    }
}

function displayMobileWeatherResult(result) {
    const resultDiv = document.getElementById('weatherResultMobile');
    
    let html = `
        <div class="weather-mini">
            <strong>ðŸŒ¤ï¸ ${result.location}</strong>
            <br>
            à¤¤à¤¾à¤ªà¤•à¥à¤°à¤®: ${result.current_weather.temperature}Â°C
            <br>
            à¤†à¤°à¥à¤¦à¥à¤°à¤¤à¤¾: ${result.current_weather.humidity}%
            <br>
            à¤…à¤µà¤¸à¥à¤¥à¤¾: ${result.current_weather.description}
        </div>
    `;
    
    // Weather alerts
    if (result.analysis && result.analysis.alerts.length > 0) {
        html += `<div class="danger-card">
            <strong>âš ï¸ à¤šà¥‡à¤¤à¤¾à¤µà¤¨à¥€</strong><br>`;
        result.analysis.alerts.slice(0, 2).forEach(alert => {
            html += `<small>â€¢ ${alert}</small><br>`;
        });
        html += `</div>`;
    }
    
    // Recommendations
    if (result.analysis && result.analysis.recommendations.length > 0) {
        html += `<div class="success-card">
            <strong>ðŸ’¡ à¤¸à¥à¤à¤¾à¤µ</strong><br>`;
        result.analysis.recommendations.slice(0, 2).forEach(rec => {
            html += `<small>â€¢ ${rec}</small><br>`;
        });
        html += `</div>`;
    }
    
    // 3-day forecast (simplified for mobile)
    if (result.forecast && result.forecast.length > 0) {
        html += `<div class="mt-3">
            <strong>à¤†à¤—à¤¾à¤®à¥€ à¤¦à¤¿à¤¨à¤¹à¤°à¥‚:</strong>
            <div class="row mt-2">`;
        
        result.forecast.slice(0, 3).forEach(day => {
            html += `
                <div class="col-4 text-center">
                    <div class="p-2 border rounded" style="font-size: 0.8rem;">
                        <strong>${day.date}</strong><br>
                        ${day.temp}Â°C<br>
                        ðŸŒ§ï¸ ${day.rain_chance}%
                    </div>
                </div>`;
        });
        
        html += `</div></div>`;
    }
    
    resultDiv.innerHTML = html;
}

async function loadWeatherSummary() {
    try {
        const response = await fetch(`${API_BASE_URL}/weather/alerts?location=Kathmandu&language=${currentLanguage}`);
        const result = await response.json();
        
        document.getElementById('currentTemp').textContent = `${result.current_weather.temperature}Â°C`;
        document.getElementById('currentCondition').textContent = result.current_weather.description;
    } catch (error) {
        console.error('Weather summary error:', error);
    }
}

// Profile management
function updateProfile() {
    const name = document.getElementById('profileName').value;
    const phone = document.getElementById('profilePhone').value;
    const location = document.getElementById('profileLocation').value;
    
    if (!name || !phone) {
        showMobileAlert('à¤•à¥ƒà¤ªà¤¯à¤¾ à¤¸à¤¬à¥ˆ à¤œà¤¾à¤¨à¤•à¤¾à¤°à¥€ à¤­à¤°à¥à¤¨à¥à¤¹à¥‹à¤¸à¥', 'warning');
        return;
    }
    
    // Save to localStorage for demo
    localStorage.setItem('agrisathi_profile', JSON.stringify({
        name, phone, location
    }));
    
    showMobileAlert('à¤ªà¥à¤°à¥‹à¤«à¤¾à¤‡à¤² à¤¸à¤«à¤²à¤¤à¤¾à¤ªà¥‚à¤°à¥à¤µà¤• à¤…à¤ªà¤¡à¥‡à¤Ÿ à¤­à¤¯à¥‹!', 'success');
}

// Notification management
function enableNotifications() {
    if ('Notification' in window) {
        Notification.requestPermission().then(function(permission) {
            if (permission === 'granted') {
                showMobileAlert('à¤¨à¥‹à¤Ÿà¤¿à¤«à¤¿à¤•à¥‡à¤¶à¤¨ à¤¸à¤•à¥à¤°à¤¿à¤¯ à¤­à¤¯à¥‹!', 'success');
                
                // Show sample notification
                setTimeout(() => {
                    new Notification('AgriSathi', {
                        body: 'à¤¤à¤ªà¤¾à¤ˆà¤‚à¤²à¥‡ à¤¸à¤«à¤²à¤¤à¤¾à¤ªà¥‚à¤°à¥à¤µà¤• à¤¨à¥‹à¤Ÿà¤¿à¤«à¤¿à¤•à¥‡à¤¶à¤¨ à¤¸à¤•à¥à¤°à¤¿à¤¯ à¤—à¤°à¥à¤¨à¥à¤­à¤¯à¥‹!',
                        icon: '/static/images/icon-192.png'
                    });
                }, 1000);
            } else {
                showMobileAlert('à¤¨à¥‹à¤Ÿà¤¿à¤«à¤¿à¤•à¥‡à¤¶à¤¨ à¤…à¤¨à¥à¤®à¤¤à¤¿ à¤†à¤µà¤¶à¥à¤¯à¤• à¤›', 'warning');
            }
        });
    }
}

// Location services
function requestLocationPermission() {
    if (navigator.geolocation) {
        navigator.geolocation.getCurrentPosition(
            function(position) {
                console.log('Location:', position.coords.latitude, position.coords.longitude);
                // Auto-select nearest weather station
                autoSelectLocation(position.coords.latitude, position.coords.longitude);
            },
            function(error) {
                console.log('Location error:', error);
            }
        );
    }
}

function autoSelectLocation(lat, lon) {
    // Simple location detection for Nepal
    if (lat > 27.5 && lat < 28.0 && lon > 85.0 && lon < 86.0) {
        document.getElementById('mobileLocationSelect').value = 'Kathmandu';
    } else if (lat > 28.1 && lat < 28.3) {
        document.getElementById('mobileLocationSelect').value = 'Pokhara';
    }
}

// Utility functions
function showLoading() {
    document.getElementById('loadingOverlay').style.display = 'flex';
}

function hideLoading() {
    document.getElementById('loadingOverlay').style.display = 'none';
}

function showMobileAlert(message, type = 'info') {
    const alertClass = {
        'success': 'success-card',
        'warning': 'alert-card',
        'danger': 'danger-card',
        'info': 'alert-card'
    }[type];
    
    const alertDiv = document.createElement('div');
    alertDiv.className = `${alertClass} position-fixed`;
    alertDiv.style.cssText = 'top: 100px; left: 15px; right: 15px; z-index: 1500;';
    alertDiv.innerHTML = `<strong>${message}</strong>`;
    
    document.body.appendChild(alertDiv);
    
    // Remove after 3 seconds
    setTimeout(() => {
        alertDiv.remove();
    }, 3000);
    
    // Vibrate on mobile
    if (navigator.vibrate) {
        navigator.vibrate(100);
    }
}

// Online/Offline status
function checkOnlineStatus() {
    const offlineIndicator = document.getElementById('offlineIndicator');
    
    window.addEventListener('online', function() {
        offlineIndicator.style.display = 'none';
        showMobileAlert('à¤‡à¤¨à¥à¤Ÿà¤°à¤¨à¥‡à¤Ÿ à¤œà¤¡à¤¾à¤¨ à¤­à¤¯à¥‹', 'success');
    });
    
    window.addEventListener('offline', function() {
        offlineIndicator.style.display = 'block';
        showMobileAlert('à¤‡à¤¨à¥à¤Ÿà¤°à¤¨à¥‡à¤Ÿ à¤œà¤¡à¤¾à¤¨ à¤›à¥ˆà¤¨', 'warning');
    });
    
    // Check initial status
    if (!navigator.onLine) {
        offlineIndicator.style.display = 'block';
    }
}

// Touch gestures (swipe between sections)
let touchStartX = 0;
let touchEndX = 0;

document.addEventListener('touchstart', function(event) {
    touchStartX = event.changedTouches[0].screenX;
});

document.addEventListener('touchend', function(event) {
    touchEndX = event.changedTouches[0].screenX;
    handleSwipe();
});

function handleSwipe() {
    const swipeThreshold = 100;
    const diff = touchStartX - touchEndX;
    
    if (Math.abs(diff) > swipeThreshold) {
        const sections = ['home', 'camera', 'calendar', 'weather', 'profile'];
        const currentIndex = sections.indexOf(currentSection);
        
        if (diff > 0 && currentIndex < sections.length - 1) {
            // Swipe left - next section
            showSection(sections[currentIndex + 1]);
        } else if (diff < 0 && currentIndex > 0) {
            // Swipe right - previous section
            showSection(sections[currentIndex - 1]);
        }
    }
}

// Share functionality
async function shareResult(title, text) {
    if (navigator.share) {
        try {
            await navigator.share({
                title: title,
                text: text,
                url: window.location.href
            });
        } catch (error) {
            console.log('Share error:', error);
        }
    } else {
        // Fallback - copy to clipboard
        navigator.clipboard.writeText(text).then(() => {
            showMobileAlert('à¤•à¥à¤²à¤¿à¤ªà¤¬à¥‹à¤°à¥à¤¡à¤®à¤¾ à¤•à¤ªà¥€ à¤­à¤¯à¥‹', 'success');
        });
    }
}

// Voice input (for future enhancement)
function startVoiceInput() {
    if ('webkitSpeechRecognition' in window) {
        const recognition = new webkitSpeechRecognition();
        recognition.lang = 'ne-NP';
        recognition.start();
        
        recognition.onresult = function(event) {
            const voiceText = event.results[0][0].transcript;
            showMobileAlert(`à¤¸à¥à¤¨à¤¿à¤¯à¥‹: ${voiceText}`, 'info');
        };
    } else {
        showMobileAlert('à¤†à¤µà¤¾à¤œ à¤¸à¥à¤µà¤¿à¤§à¤¾ à¤‰à¤ªà¤²à¤¬à¥à¤§ à¤›à¥ˆà¤¨', 'warning');
    }
}
