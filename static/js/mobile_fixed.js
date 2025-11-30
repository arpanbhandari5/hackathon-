// AgriSathi Mobile App JavaScript
const API_BASE_URL = 'http://localhost:5000/api';
let currentLanguage = 'english';
let currentSection = 'home';

// Language options (English, Nepali, Magar, Gurung)
const languages = {
    english: 'English',
    nepali: 'नेपाली',
    magar: 'मगर',
    gurung: 'गुरुङ'
};

// UI text translations
const translations = {
    english: {
        title: '🌾 AgriSathi',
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
        latestAlerts: '🔔 Latest Alerts',
        currentCondition: 'Partly Cloudy'
    },
    nepali: {
        title: '🌾 AgriSathi',
        subtitle: 'तपाईंको खेती साथी',
        photo: 'फोटो',
        calendar: 'पञ्चाङ्ग',
        weather: 'मौसम',
        profile: 'प्रोफाइल',
        diseaseDetection: 'रोग पहिचान',
        diseaseDetectionDesc: 'बालीको फोटो खिचेर रोग थाहा पाउनुहोस्',
        weatherAlerts: 'मौसम चेतावनी',
        weatherAlertsDesc: 'मौसम र खेती सम्बन्धी अपडेट',
        farmingCalendar: 'खेती पञ्चाङ्ग',
        farmingCalendarDesc: 'रोप्ने र काट्ने उत्तम समय जान्नुहोस्',
        quickActions: 'द्रुत कार्यहरू',
        takePicture: 'फोटो खिच्नुहोस्',
        selectImage: 'तस्विर छान्नुहोस्',
        analyzing: 'विश्लेषण गर्दै...',
        loading: 'लोड गर्दै...',
        healthy: 'स्वस्थ',
        disease: 'रोग',
        confidence: 'विश्वास',
        treatment: 'उपचार',
        prevention: 'रोकथाम',
        recommendations: 'सुझाव',
        latestAlerts: '🔔 ताजा सूचनाहरू',
        currentCondition: 'आंशिक बादल'
    },
    magar: {
        title: '🌾 AgriSathi',
        subtitle: 'तपाईंको खेती साथी',
        photo: 'फोटो',
        calendar: 'पञ्चाङ्ग',
        weather: 'मौसम',
        profile: 'प्रोफाइल',
        diseaseDetection: 'रोग पहिचान',
        diseaseDetectionDesc: 'बालीको फोटो खिचेर रोग थाहा पाउनुहोस्',
        weatherAlerts: 'मौसम चेतावनी',
        weatherAlertsDesc: 'मौसम र खेती सम्बन्धी अपडेट',
        farmingCalendar: 'खेती पञ्चाङ्ग',
        farmingCalendarDesc: 'रोप्ने र काट्ने उत्तम समय जान्नुहोस्',
        quickActions: 'द्रुत कार्यहरू',
        takePicture: 'फोटो खिच्नुहोस्',
        selectImage: 'तस्विर छान्नुहोस्',
        analyzing: 'विश्लेषण गर्दै...',
        loading: 'लोड गर्दै...',
        healthy: 'स्वस्थ',
        disease: 'रोग',
        confidence: 'विश्वास',
        treatment: 'उपचार',
        prevention: 'रोकथाम',
        recommendations: 'सुझाव',
        latestAlerts: '🔔 ताजा सूचनाहरू',
        currentCondition: 'आंशिक बादल'
    },
    gurung: {
        title: '🌾 AgriSathi',
        subtitle: 'तपाईंको खेती साथी',
        photo: 'फोटो',
        calendar: 'पञ्चाङ्ग',
        weather: 'मौसम',
        profile: 'प्रोफाइल',
        diseaseDetection: 'रोग पहिचान',
        diseaseDetectionDesc: 'बालीको फोटो खिचेर रोग थाहा पाउनुहोस्',
        weatherAlerts: 'मौसम चेतावनी',
        weatherAlertsDesc: 'मौसम र खेती सम्बन्धी अपडेट',
        farmingCalendar: 'खेती पञ्चाङ्ग',
        farmingCalendarDesc: 'रोप्ने र काट्ने उत्तम समय जान्नुहोस्',
        quickActions: 'द्रुत कार्यहरू',
        takePicture: 'फोटो खिच्नुहोस्',
        selectImage: 'तस्विर छान्नुहोस्',
        analyzing: 'विश्लेषण गर्दै...',
        loading: 'लोड गर्दै...',
        healthy: 'स्वस्थ',
        disease: 'रोग',
        confidence: 'विश्वास',
        treatment: 'उपचार',
        prevention: 'रोकथाम',
        recommendations: 'सुझाव',
        latestAlerts: '🔔 ताजा सूचनाहरू',
        currentCondition: 'आंशिक बादल'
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

    // Initialize navigation
    initializeNavigation();
    
    // Initialize photo capture
    initializePhotoCapture();
    
    // Initialize location services
    initializeLocationServices();
    
    // PWA install prompt
    initializePWAInstall();
}

function initializeNavigation() {
    // Navigation event listeners
    document.querySelectorAll('.nav-item').forEach(item => {
        item.addEventListener('click', function(e) {
            e.preventDefault();
            const section = this.getAttribute('data-section');
            showSection(section);
        });
    });
    
    // Language toggle
    const languageToggle = document.getElementById('language-toggle');
    if (languageToggle) {
        languageToggle.addEventListener('click', function() {
            toggleLanguage();
        });
    }
}

function toggleLanguage() {
    const languageOrder = ['english', 'nepali', 'magar', 'gurung'];
    const currentIndex = languageOrder.indexOf(currentLanguage);
    const nextIndex = (currentIndex + 1) % languageOrder.length;
    currentLanguage = languageOrder[nextIndex];
    
    // Update UI with new language
    updateMobileUILanguage();
    
    // Update language toggle button text
    const languageToggle = document.getElementById('language-toggle');
    if (languageToggle) {
        languageToggle.textContent = languages[currentLanguage];
    }
}

function updateMobileUILanguage() {
    const t = translations[currentLanguage] || translations.english;
    
    // Update navigation
    const elements = {
        'photo-nav': 'photo',
        'calendar-nav': 'calendar',
        'weather-nav': 'weather',
        'profile-nav': 'profile'
    };
    
    Object.keys(elements).forEach(id => {
        const element = document.getElementById(id);
        if (element) {
            element.textContent = t[elements[id]];
        }
    });
    
    // Update main content
    const contentElements = {
        'app-title': 'title',
        'app-subtitle': 'subtitle',
        'disease-detection-title': 'diseaseDetection',
        'disease-detection-desc': 'diseaseDetectionDesc',
        'weather-alerts-title': 'weatherAlerts',
        'weather-alerts-desc': 'weatherAlertsDesc',
        'farming-calendar-title': 'farmingCalendar',
        'farming-calendar-desc': 'farmingCalendarDesc',
        'quick-actions-title': 'quickActions',
        'take-picture-btn': 'takePicture',
        'select-image-btn': 'selectImage',
        'latest-alerts-title': 'latestAlerts',
        'current-condition': 'currentCondition'
    };
    
    Object.keys(contentElements).forEach(id => {
        const element = document.getElementById(id);
        if (element) {
            element.textContent = t[contentElements[id]];
        }
    });
    
    // Update language toggle button
    const languageToggle = document.getElementById('language-toggle');
    if (languageToggle) {
        languageToggle.textContent = languages[currentLanguage];
    }
}

function showSection(section) {
    currentSection = section;
    
    // Hide all sections
    document.querySelectorAll('.section').forEach(sec => {
        sec.classList.remove('active');
    });
    
    // Show selected section
    const targetSection = document.getElementById(section + '-section');
    if (targetSection) {
        targetSection.classList.add('active');
    }
    
    // Update navigation
    document.querySelectorAll('.nav-item').forEach(item => {
        item.classList.remove('active');
    });
    
    const activeNavItem = document.querySelector(`[data-section="${section}"]`);
    if (activeNavItem) {
        activeNavItem.classList.add('active');
    }
}

function initializePhotoCapture() {
    const takePictureBtn = document.getElementById('take-picture-btn');
    const selectImageBtn = document.getElementById('select-image-btn');
    const fileInput = document.getElementById('image-input');
    
    if (takePictureBtn) {
        takePictureBtn.addEventListener('click', function() {
            if (fileInput) {
                fileInput.setAttribute('capture', 'environment');
                fileInput.click();
            }
        });
    }
    
    if (selectImageBtn) {
        selectImageBtn.addEventListener('click', function() {
            if (fileInput) {
                fileInput.removeAttribute('capture');
                fileInput.click();
            }
        });
    }
    
    if (fileInput) {
        fileInput.addEventListener('change', function(e) {
            const file = e.target.files[0];
            if (file) {
                handleImageUpload(file);
            }
        });
    }
}

function handleImageUpload(file) {
    const t = translations[currentLanguage] || translations.english;
    
    // Show loading state
    const resultsDiv = document.getElementById('detection-results');
    if (resultsDiv) {
        resultsDiv.innerHTML = `<div class="loading">${t.analyzing}</div>`;
    }
    
    // Create FormData
    const formData = new FormData();
    formData.append('image', file);
    formData.append('language', currentLanguage);
    
    // Send to disease detection API
    fetch(`${API_BASE_URL}/detect-disease`, {
        method: 'POST',
        body: formData
    })
    .then(response => response.json())
    .then(data => {
        displayDetectionResults(data);
    })
    .catch(error => {
        console.error('Error:', error);
        if (resultsDiv) {
            resultsDiv.innerHTML = `<div class="error">Error detecting disease</div>`;
        }
    });
}

function displayDetectionResults(data) {
    const t = translations[currentLanguage] || translations.english;
    const resultsDiv = document.getElementById('detection-results');
    
    if (!resultsDiv) return;
    
    if (data.error) {
        resultsDiv.innerHTML = `<div class="error">${data.error}</div>`;
        return;
    }
    
    const isHealthy = data.disease === 'healthy' || data.disease === 'no disease detected';
    const statusClass = isHealthy ? 'healthy' : 'disease';
    
    let resultsHTML = `
        <div class="detection-result ${statusClass}">
            <h3>${isHealthy ? t.healthy : t.disease}</h3>
            <p><strong>${t.confidence}:</strong> ${Math.round(data.confidence * 100)}%</p>
        </div>
    `;
    
    if (!isHealthy && data.treatment) {
        resultsHTML += `
            <div class="treatment-info">
                <h4>${t.treatment}</h4>
                <p>${data.treatment}</p>
            </div>
        `;
    }
    
    if (data.prevention) {
        resultsHTML += `
            <div class="prevention-info">
                <h4>${t.prevention}</h4>
                <p>${data.prevention}</p>
            </div>
        `;
    }
    
    if (data.recommendations) {
        resultsHTML += `
            <div class="recommendations-info">
                <h4>${t.recommendations}</h4>
                <p>${data.recommendations}</p>
            </div>
        `;
    }
    
    resultsDiv.innerHTML = resultsHTML;
}

function loadWeatherSummary() {
    const t = translations[currentLanguage] || translations.english;
    
    fetch(`${API_BASE_URL}/weather/alerts?location=Kathmandu&language=${currentLanguage}`)
        .then(response => response.json())
        .then(data => {
            updateWeatherDisplay(data);
        })
        .catch(error => {
            console.error('Weather error:', error);
            // Show fallback weather info
            document.getElementById('current-condition').textContent = t.currentCondition;
        });
}

function updateWeatherDisplay(data) {
    if (data.alerts && data.alerts.length > 0) {
        const alertsContainer = document.getElementById('weather-alerts-container');
        if (alertsContainer) {
            alertsContainer.innerHTML = data.alerts.map(alert => 
                `<div class="alert-item">${alert}</div>`
            ).join('');
        }
    }
    
    if (data.current_condition) {
        const conditionElement = document.getElementById('current-condition');
        if (conditionElement) {
            conditionElement.textContent = data.current_condition;
        }
    }
}

function initializeLocationServices() {
    // Request location permission for better weather data
    if ('geolocation' in navigator) {
        navigator.geolocation.getCurrentPosition(
            function(position) {
                const lat = position.coords.latitude;
                const lon = position.coords.longitude;
                console.log('Location:', lat, lon);
                // Use location for weather updates
                loadWeatherForLocation(lat, lon);
            },
            function(error) {
                console.log('Location error:', error);
                // Fall back to default location
                loadWeatherSummary();
            }
        );
    }
}

function loadWeatherForLocation(lat, lon) {
    fetch(`${API_BASE_URL}/weather/alerts?lat=${lat}&lon=${lon}&language=${currentLanguage}`)
        .then(response => response.json())
        .then(data => {
            updateWeatherDisplay(data);
        })
        .catch(error => {
            console.error('Weather error:', error);
            loadWeatherSummary(); // Fallback
        });
}

function requestLocationPermission() {
    if ('geolocation' in navigator) {
        navigator.geolocation.getCurrentPosition(
            function(position) {
                console.log('Location permission granted');
            },
            function(error) {
                console.log('Location permission denied');
            }
        );
    }
}

function checkOnlineStatus() {
    function updateOnlineStatus() {
        const statusElement = document.getElementById('online-status');
        if (statusElement) {
            statusElement.textContent = navigator.onLine ? 'Online' : 'Offline';
            statusElement.className = navigator.onLine ? 'online' : 'offline';
        }
    }
    
    window.addEventListener('online', updateOnlineStatus);
    window.addEventListener('offline', updateOnlineStatus);
    updateOnlineStatus();
}

function initializePWAInstall() {
    let deferredPrompt;
    
    window.addEventListener('beforeinstallprompt', (e) => {
        // Prevent the mini-infobar from appearing
        e.preventDefault();
        // Save the event for later use
        deferredPrompt = e;
        // Show install button
        const installButton = document.getElementById('pwa-install-btn');
        if (installButton) {
            installButton.style.display = 'block';
            installButton.addEventListener('click', () => {
                // Hide the install button
                installButton.style.display = 'none';
                // Show the install prompt
                deferredPrompt.prompt();
                // Wait for the user to respond
                deferredPrompt.userChoice.then((choiceResult) => {
                    if (choiceResult.outcome === 'accepted') {
                        console.log('PWA install accepted');
                    } else {
                        console.log('PWA install dismissed');
                    }
                    deferredPrompt = null;
                });
            });
        }
    });
}

// Calendar functions
function loadFarmingCalendar() {
    fetch(`${API_BASE_URL}/calendar/advice?language=${currentLanguage}&crop=rice&culture=gurung`)
        .then(response => response.json())
        .then(data => {
            displayCalendarAdvice(data);
        })
        .catch(error => {
            console.error('Calendar error:', error);
        });
}

function displayCalendarAdvice(data) {
    const calendarContainer = document.getElementById('calendar-content');
    if (calendarContainer && data.advice) {
        calendarContainer.innerHTML = `
            <div class="calendar-advice">
                <h3>Farming Advice</h3>
                <p>${data.advice}</p>
            </div>
        `;
    }
}

// Weather functions
function loadDetailedWeather() {
    fetch(`${API_BASE_URL}/weather/alerts?location=Kathmandu&language=${currentLanguage}`)
        .then(response => response.json())
        .then(data => {
            displayDetailedWeather(data);
        })
        .catch(error => {
            console.error('Weather error:', error);
        });
}

function displayDetailedWeather(data) {
    const weatherContainer = document.getElementById('weather-content');
    if (weatherContainer) {
        let weatherHTML = `
            <div class="weather-summary">
                <h3>Current Weather</h3>
                <p>${data.current_condition || 'Partly Cloudy'}</p>
            </div>
        `;
        
        if (data.alerts && data.alerts.length > 0) {
            weatherHTML += `
                <div class="weather-alerts">
                    <h3>Weather Alerts</h3>
                    ${data.alerts.map(alert => `<div class="alert-item">${alert}</div>`).join('')}
                </div>
            `;
        }
        
        weatherContainer.innerHTML = weatherHTML;
    }
}

// Profile functions
function loadUserProfile() {
    const profileContainer = document.getElementById('profile-content');
    if (profileContainer) {
        profileContainer.innerHTML = `
            <div class="profile-info">
                <h3>User Profile</h3>
                <p>Language: ${languages[currentLanguage]}</p>
                <p>Location: Nepal</p>
            </div>
        `;
    }
}

// Export functions for testing
if (typeof module !== 'undefined' && module.exports) {
    module.exports = {
        toggleLanguage,
        updateMobileUILanguage,
        showSection,
        handleImageUpload,
        loadWeatherSummary
    };
}
