// AgriSathi Mobile App JavaScript
const API_BASE_URL = 'http://127.0.0.1:5000/api';
let currentLanguage = 'nepali';
let currentSection = 'home';

// Auto-refresh interval for dynamic data (5 minutes)
let refreshInterval = null;
const REFRESH_INTERVAL = 300000; // 5 minutes in milliseconds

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
        symptoms: 'Symptoms',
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
    
    // Load calendar data if calendar section is visible
    if (document.getElementById('calendarSection') && !document.getElementById('calendarSection').classList.contains('hidden')) {
        loadFarmingCalendar();
    }
    
    // Initialize auto-refresh for dynamic data
    initializeAutoRefresh();
});

// Auto-refresh mechanism for dynamic data
function initializeAutoRefresh() {
    console.log('Initializing auto-refresh mechanism...');
    
    // Refresh weather data every 5 minutes (300,000 ms)
    setInterval(() => {
        console.log('Auto-refreshing weather data...');
        loadWeatherSummary();
    }, 300000);
    
    // Refresh calendar data every 10 minutes (600,000 ms)
    setInterval(() => {
        console.log('Auto-refreshing calendar data...');
        if (document.getElementById('calendarResult')) {
            loadFarmingCalendar();
        }
    }, 600000);
    
    // Show last update time
    updateLastRefreshTime();
    setInterval(updateLastRefreshTime, 60000); // Update every minute
}

function updateLastRefreshTime() {
    const now = new Date();
    const timeString = now.toLocaleTimeString();
    
    const refreshIndicators = document.querySelectorAll('.last-refresh');
    refreshIndicators.forEach(indicator => {
        indicator.textContent = `Last refresh: ${timeString}`;
    });
}

// Missing functions for HTML onclick handlers
function takePicture() {
    const fileInput = document.getElementById('mobileImageInput');
    if (fileInput) {
        fileInput.setAttribute('capture', 'environment');
        fileInput.click();
    }
}

function diagnoseMobile() {
    const fileInput = document.getElementById('mobileImageInput');
    const cropSelect = document.getElementById('cropSelect');
    const symptomInput = document.getElementById('symptomInput');
    
    if (fileInput && fileInput.files && fileInput.files[0]) {
        handleImageUpload(fileInput.files[0], cropSelect.value, symptomInput.value);
    } else {
        alert('Please select an image first');
    }
}

function diagnoseWithoutPhoto() {
    const cropSelect = document.getElementById('cropSelect');
    const symptomInput = document.getElementById('symptomInput');
    
    if (!symptomInput.value.trim()) {
        alert('कृपया लक्षणहरू लेख्नुहोस् (Please describe symptoms)');
        return;
    }
    
    handleSymptomDiagnosis(cropSelect.value, symptomInput.value);
}

function getCalendarAdviceMobile() {
    const culture = document.getElementById('mobileCultureSelect').value;
    const crop = document.getElementById('mobileCropSelect').value;
    
    fetch(`${API_BASE_URL}/calendar/advice?language=${currentLanguage}&crop=${crop}&culture=${culture}`)
        .then(response => response.json())
        .then(data => {
            displayCalendarAdvice(data);
            document.getElementById('calendarResultMobile').innerHTML = 
                `<div class="alert alert-info">सल्लाह तलको खण्डमा देखाइएको छ।</div>`;
        })
        .catch(error => {
            console.error('Calendar error:', error);
            document.getElementById('calendarResultMobile').innerHTML = 
                `<div class="alert alert-danger">सल्लाह पाउन सकिएन।</div>`;
        });
}

function getWeatherMobile() {
    const location = document.getElementById('mobileLocationSelect').value;
    
    fetch(`${API_BASE_URL}/weather/alerts?location=${location}&language=${currentLanguage}`)
        .then(response => response.json())
        .then(data => {
            displayWeatherResults(data);
        })
        .catch(error => {
            console.error('Weather error:', error);
            document.getElementById('weatherResultMobile').innerHTML = 
                `<div class="alert alert-danger">मौसम जानकारी पाउन सकिएन।</div>`;
        });
}

function displayWeatherResults(data) {
    const weatherContainer = document.getElementById('weatherResultMobile');
    if (!weatherContainer) return;
    
    let weatherHTML = `
        <div class="weather-info">
            <h4>वर्तमान मौसम</h4>
            <p><strong>अवस्था:</strong> ${data.current_condition || 'आंशिक बादल'}</p>
    `;
    
    if (data.alerts && data.alerts.length > 0) {
        weatherHTML += `
            <div class="weather-alerts mt-3">
                <h5>चेतावनीहरू</h5>
                <div class="alert-items">
        `;
        
        data.alerts.forEach(alert => {
            weatherHTML += `
                <div class="alert alert-warning">
                    ${alert}
                </div>
            `;
        });
        
        weatherHTML += `
                </div>
            </div>
        `;
    }
    
    weatherHTML += `</div>`;
    weatherContainer.innerHTML = weatherHTML;
}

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
    // Navigation items already have onclick attributes in HTML
    // Just need to make sure the showSection function works properly
    
    // Language toggle already has onclick in HTML
    // The toggleLanguage function is already defined
}

function toggleLanguage() {
    const languageOrder = ['english', 'nepali', 'magar', 'gurung'];
    const currentIndex = languageOrder.indexOf(currentLanguage);
    const nextIndex = (currentIndex + 1) % languageOrder.length;
    currentLanguage = languageOrder[nextIndex];
    
    // Update UI with new language
    updateMobileUILanguage();
    
    // Update language toggle button text
    const currentLangSpan = document.getElementById('currentLang');
    if (currentLangSpan) {
        currentLangSpan.textContent = languages[currentLanguage];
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
    
    // Update main content with correct IDs from HTML
    const contentElements = {
        'headerTitle': 'title',
        'headerSubtitle': 'subtitle',
        'diseaseDetectionTitle': 'diseaseDetection',
        'diseaseDetectionDesc': 'diseaseDetectionDesc',
        'weatherAlertsTitle': 'weatherAlerts',
        'weatherAlertsDesc': 'weatherAlertsDesc',
        'farmingCalendarTitle': 'farmingCalendar',
        'farmingCalendarDesc': 'farmingCalendarDesc',
        'currentCondition': 'currentCondition'
    };
    
    Object.keys(contentElements).forEach(id => {
        const element = document.getElementById(id);
        if (element) {
            element.textContent = t[contentElements[id]];
        }
    });
    
    // Update language toggle button
    const currentLangSpan = document.getElementById('currentLang');
    if (currentLangSpan) {
        currentLangSpan.textContent = languages[currentLanguage];
    }
}

function showSection(section) {
    console.log('Showing section:', section);
    currentSection = section;
    
    // Hide all sections
    document.querySelectorAll('.section').forEach(sec => {
        sec.classList.add('hidden');
        sec.classList.remove('active');
    });
    
    // Show selected section - HTML uses camelCase IDs like homeSection, cameraSection
    const targetSection = document.getElementById(section + 'Section');
    console.log('Target section element:', targetSection);
    if (targetSection) {
        targetSection.classList.remove('hidden');
        targetSection.classList.add('active');
        console.log('Section shown:', section);
    } else {
        console.error('Section not found:', section + 'Section');
    }
    
    // Update navigation
    document.querySelectorAll('.nav-item').forEach(item => {
        item.classList.remove('active');
    });
    
    // Find the active nav item by its onclick attribute
    const activeNavItem = document.querySelector(`[onclick="showSection('${section}')"]`);
    if (activeNavItem) {
        activeNavItem.classList.add('active');
    }
    
    // Load content for specific sections
    if (section === 'calendar') {
        console.log('Loading calendar for section:', section);
        loadFarmingCalendar();
        // Also load the enhanced calendar advice
        setTimeout(() => {
            getCalendarAdvice();
        }, 500);
    } else if (section === 'weather') {
        loadDetailedWeather();
    } else if (section === 'profile') {
        loadUserProfile();
    } else if (section === 'myfarm') {
        // Load farm management content if needed
        console.log('Loading My Farm section');
    } else if (section === 'communication') {
        // Initialize communication section
        console.log('Loading Communication section');
    } else if (section === 'analytics') {
        // Auto-load dashboard stats when analytics section opens
        setTimeout(() => {
            getDashboardStats();
        }, 500);
    } else if (section === 'multilingual') {
        // Show current language status
        const resultDiv = document.getElementById('multilingualResult');
        if (resultDiv) {
            resultDiv.innerHTML = `
                <div class="alert-card">
                    <strong>हालको भाषा / Current Language:</strong><br>
                    <span class="badge bg-primary">${languages[currentLanguage]}</span>
                </div>
            `;
        }
    } else if (section === 'admin') {
        // Auto-load system info when admin section opens
        setTimeout(() => {
            getSystemInfo();
        }, 500);
    }
}

function showWeather() {
    console.log('showWeather called');
    showSection('weather');
}

function loadDetailedWeather() {
    console.log('Loading detailed weather information...');
    
    // Load the weather section content
    const weatherSection = document.getElementById('weatherSection');
    if (weatherSection) {
        // Initialize weather containers if they don't exist
        if (!document.getElementById('current-weather-display')) {
            const currentWeatherDiv = document.createElement('div');
            currentWeatherDiv.id = 'current-weather-display';
            currentWeatherDiv.className = 'weather-display-container';
            weatherSection.appendChild(currentWeatherDiv);
        }
        
        if (!document.getElementById('gandaki-weather-display')) {
            const gandakiWeatherDiv = document.createElement('div');
            gandakiWeatherDiv.id = 'gandaki-weather-display';
            gandakiWeatherDiv.className = 'weather-display-container';
            weatherSection.appendChild(gandakiWeatherDiv);
        }
        
        if (!document.getElementById('weather-alerts-display')) {
            const alertsDiv = document.createElement('div');
            alertsDiv.id = 'weather-alerts-display';
            alertsDiv.className = 'weather-alerts-container';
            weatherSection.appendChild(alertsDiv);
        }
    }
    
    // Load weather data
    loadWeatherSummary();
}

function loadUserProfile() {
    console.log('Loading user profile...');
    // This function can be implemented later
}

function initializePhotoCapture() {
    const takePictureBtn = document.getElementById('take-picture-btn');
    const selectImageBtn = document.getElementById('select-image-btn');
    const fileInput = document.getElementById('mobileImageInput'); // Use the actual ID from HTML
    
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
                // Show image preview
                const preview = document.getElementById('previewImageMobile');
                const previewContainer = document.getElementById('imagePreviewMobile');
                
                if (preview && previewContainer) {
                    const reader = new FileReader();
                    reader.onload = function(e) {
                        preview.src = e.target.result;
                        previewContainer.classList.remove('hidden');
                    };
                    reader.readAsDataURL(file);
                }
            }
        });
    }
}

function handleImageUpload(file, cropType = 'rice', symptoms = '') {
    const t = translations[currentLanguage] || translations.english;
    
    // Show loading state
    const resultsDiv = document.getElementById('diagnosisResultMobile');
    if (resultsDiv) {
        resultsDiv.innerHTML = `<div class="loading">${t.analyzing}</div>`;
        resultsDiv.classList.remove('hidden');
    }
    
    // Create FormData
    const formData = new FormData();
    formData.append('image', file);
    formData.append('language', currentLanguage);
    formData.append('crop_type', cropType);
    formData.append('symptoms', symptoms);
    
    // Send to dynamic disease detection API
    fetch(`${API_BASE_URL}/diagnose`, {
        method: 'POST',
        body: formData
    })
    .then(response => response.json())
    .then(data => {
        console.log('Dynamic AI detection result:', data);
        displayDiagnosisResult(data);
    })
    .catch(error => {
        console.error('Error:', error);
        if (resultsDiv) {
            resultsDiv.innerHTML = `<div class="error">Error detecting disease</div>`;
        }
    });
}

function handleSymptomDiagnosis(cropType, symptoms) {
    const t = translations[currentLanguage] || translations.english;
    
    // Show loading state
    const resultsDiv = document.getElementById('diagnosisResultMobile');
    if (resultsDiv) {
        resultsDiv.innerHTML = `<div class="loading">${t.analyzing}</div>`;
        resultsDiv.classList.remove('hidden');
    }
    
    // Create FormData for symptom-only diagnosis
    const formData = new FormData();
    formData.append('language', currentLanguage);
    formData.append('crop_type', cropType);
    formData.append('symptoms', symptoms);
    formData.append('symptom_only', 'true');
    
    // Send to disease detection API
    fetch(`${API_BASE_URL}/diagnose`, {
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
            resultsDiv.innerHTML = `<div class="error">Error analyzing symptoms</div>`;
        }
    });
}

function displayDynamicDetectionResults(data) {
    console.log('=== displayDynamicDetectionResults called ===');
    console.log('Data received:', data);
    
    const t = translations[currentLanguage] || translations.english;
    const resultsDiv = document.getElementById('diagnosisResultMobile'); // Use the actual ID from HTML
    
    if (!resultsDiv) {
        console.error('Results div not found!');
        return;
    }
    
    if (data.error) {
        resultsDiv.innerHTML = `<div class="error">${data.error}</div>`;
        return;
    }
    
    const isHealthy = data.is_healthy || (data.info && data.info.disease === 'healthy');
    const statusClass = isHealthy ? 'healthy' : 'disease';
    
    // Get disease name from the API response
    const diseaseName = data.info ? data.info.name : data.predicted_class;
    const diseaseType = data.info ? data.info.disease : null;
    
    let resultsHTML = `
        <div class="detection-result ${statusClass}">
            <h3>${isHealthy ? t.healthy : diseaseName || t.disease}</h3>
            <div class="dynamic-indicators">
                <span class="badge ${data.dynamic_mode ? 'bg-success' : 'bg-warning'}">
                    ${data.dynamic_mode ? '🎯 Dynamic AI' : '⚠️ Static AI'}
                </span>
                <span class="badge bg-info">🕒 ${data.last_updated || 'Unknown'}</span>
            </div>
            <p><strong>${t.confidence}:</strong> ${Math.round(data.confidence * 100)}%</p>
            ${!isHealthy && diseaseType && diseaseType !== 'undefined' ? `<p><strong>Disease:</strong> ${diseaseType}</p>` : ''}
        </div>
    `;
    
    // Show weather influence if available
    if (data.weather_influence) {
        const influence = data.weather_influence;
        resultsHTML += `
            <div class="weather-influence">
                <h4>🌤️ Weather Influence</h4>
                <p><strong>Temperature Impact:</strong> ${influence.temperature_impact || 'N/A'}</p>
                <p><strong>Humidity Impact:</strong> ${influence.humidity_impact || 'N/A'}</p>
                <p><strong>Overall Risk:</strong> 
                    <span class="badge bg-${influence.risk_level === 'high' ? 'danger' : influence.risk_level === 'medium' ? 'warning' : 'success'}">
                        ${influence.risk_level || 'unknown'}
                    </span>
                </p>
            </div>
        `;
    }
    
    // Show symptoms if available
    if (data.info && data.info.symptoms) {
        resultsHTML += `
            <div class="symptoms-info">
                <h4>${t.symptoms || 'Symptoms'}</h4>
                <p>${data.info.symptoms}</p>
            </div>
        `;
    }
    
    // Show treatment if available
    if (data.info && data.info.treatment) {
        resultsHTML += `
            <div class="treatment-info">
                <h4>${t.treatment || 'Treatment'}</h4>
                <p>${data.info.treatment}</p>
            </div>
        `;
    }
    
    // Show dynamic recommendations if available
    if (data.dynamic_recommendations && data.dynamic_recommendations.length > 0) {
        resultsHTML += `
            <div class="dynamic-recommendations">
                <h4>💡 Dynamic Recommendations</h4>
                <ul>
                    ${data.dynamic_recommendations.map(rec => `<li>${rec}</li>`).join('')}
                </ul>
            </div>
        `;
    }
    
    resultsDiv.innerHTML = resultsHTML;
}

function displayDetectionResults(data) {
    const t = translations[currentLanguage] || translations.english;
    const resultsDiv = document.getElementById('diagnosisResultMobile'); // Use the actual ID from HTML
    
    if (!resultsDiv) return;
    
    if (data.error) {
        resultsDiv.innerHTML = `<div class="error">${data.error}</div>`;
        return;
    }
    
    const isHealthy = data.is_healthy || (data.info && data.info.disease === 'healthy');
    const statusClass = isHealthy ? 'healthy' : 'disease';
    
    // Get disease name from the API response
    const diseaseName = data.info ? data.info.name : data.predicted_class;
    const diseaseType = data.info ? data.info.disease : null;
    
    let resultsHTML = `
        <div class="detection-result ${statusClass}">
            <h3>${isHealthy ? t.healthy : diseaseName || t.disease}</h3>
            <p><strong>${t.confidence}:</strong> ${Math.round(data.confidence * 100)}%</p>
            ${!isHealthy && diseaseType && diseaseType !== 'undefined' ? `<p><strong>Disease:</strong> ${diseaseType}</p>` : ''}
        </div>
    `;
    
    // Show symptoms if available
    if (data.info && data.info.symptoms) {
        resultsHTML += `
            <div class="symptoms-info">
                <h4>${t.symptoms || 'Symptoms'}</h4>
                <p>${data.info.symptoms}</p>
            </div>
        `;
    }
    
    // Show treatment if available
    if (data.info && data.info.treatment) {
        resultsHTML += `
            <div class="treatment-info">
                <h4>${t.treatment}</h4>
                <p>${data.info.treatment}</p>
            </div>
        `;
    }
    
    // Show prevention if available
    if (data.info && data.info.prevention) {
        resultsHTML += `
            <div class="prevention-info">
                <h4>${t.prevention}</h4>
                <p>${data.info.prevention}</p>
            </div>
        `;
    }
    
    // Show recommendations if available
    if (data.recommendations && data.recommendations.length > 0) {
        resultsHTML += `
            <div class="recommendations-info">
                <h4>${t.recommendations}</h4>
                <ul>
                    ${data.recommendations.map(rec => `<li>${rec}</li>`).join('')}
                </ul>
            </div>
        `;
    }
    
    resultsDiv.innerHTML = resultsHTML;
}

function loadWeatherSummary() {
    console.log('=== loadWeatherSummary called ===');
    
    const t = translations[currentLanguage] || translations.english;
    
    // Load both current weather and Gandaki weather
    Promise.all([
        fetch(`${API_BASE_URL}/weather/current?language=${currentLanguage}`),
        fetch(`${API_BASE_URL}/weather/gandaki?language=${currentLanguage}`),
        fetch(`${API_BASE_URL}/weather/alerts?location=Kathmandu&language=${currentLanguage}`)
    ])
    .then(async responses => {
        const [currentResponse, gandakiResponse, alertsResponse] = responses;
        
        const currentData = currentResponse.ok ? await currentResponse.json() : null;
        const gandakiData = gandakiResponse.ok ? await gandakiResponse.json() : null;
        const alertsData = alertsResponse.ok ? await alertsResponse.json() : null;
        
        console.log('Current weather data:', currentData);
        console.log('Gandaki weather data:', gandakiData);
        console.log('Alerts data:', alertsData);
        
        // Combine data for display
        const combinedData = {
            weather: {
                current: currentData,
                gandaki: gandakiData
            },
            alerts: alertsData?.alerts || [],
            current_condition: currentData?.description || t.currentCondition,
            dynamic_mode: currentData?.dynamic_mode || false,
            last_updated: currentData?.last_updated || 'Unknown'
        };
        
        updateWeatherDisplay(combinedData);
    })
    .catch(error => {
        console.error('Weather error:', error);
        // Show fallback weather info
        const conditionElement = document.getElementById('current-condition');
        if (conditionElement) {
            conditionElement.textContent = t.currentCondition;
        }
        
        // Show error message
        const weatherContainer = document.getElementById('current-weather-display');
        if (weatherContainer) {
            weatherContainer.innerHTML = `
                <div class="alert alert-danger">
                    मौसम जानकारी लोड गर्न सकिएन - ${error.message}
                </div>
            `;
        }
    });
}

function updateWeatherDisplay(data) {
    console.log('=== updateWeatherDisplay called ===');
    console.log('Weather data received:', data);
    
    // Handle dynamic weather data structure
    if (data.dynamic_mode !== undefined) {
        console.log('Dynamic mode:', data.dynamic_mode);
        
        // Update status indicators
        const statusIndicators = document.querySelectorAll('.weather-status');
        statusIndicators.forEach(indicator => {
            indicator.innerHTML = `
                <span class="badge ${data.dynamic_mode ? 'bg-success' : 'bg-warning'}">
                    ${data.dynamic_mode ? '🎯 Dynamic Mode' : '⚠️ Static Mode'}
                </span>
                <span class="badge bg-info">🕒 Updated: ${data.last_updated || 'Unknown'}</span>
            `;
        });
    }
    
    // Handle alerts
    if (data.alerts && data.alerts.length > 0) {
        const alertsContainer = document.getElementById('weather-alerts-container');
        if (alertsContainer) {
            alertsContainer.innerHTML = data.alerts.map(alert => 
                `<div class="alert-item alert alert-warning">${alert}</div>`
            ).join('');
        }
    }
    
    // Handle current condition
    if (data.current_condition) {
        const conditionElement = document.getElementById('current-condition');
        if (conditionElement) {
            conditionElement.textContent = data.current_condition;
        }
    }
    
    // Handle current weather data
    if (data.weather && data.weather.current) {
        const currentWeather = data.weather.current;
        updateCurrentWeatherDisplay(currentWeather);
    }
    
    // Handle Gandaki weather data
    if (data.weather && data.weather.gandaki) {
        const gandakiWeather = data.weather.gandaki;
        updateGandakiWeatherDisplay(gandakiWeather);
    }
}

function updateCurrentWeatherDisplay(weatherData) {
    console.log('Updating current weather display:', weatherData);
    
    const weatherContainer = document.getElementById('current-weather-display');
    if (weatherContainer && weatherData) {
        weatherContainer.innerHTML = `
            <div class="weather-card">
                <h5>🌤️ Current Weather</h5>
                <div class="weather-info">
                    <p><strong>Temperature:</strong> ${weatherData.temperature || 'N/A'}°C</p>
                    <p><strong>Humidity:</strong> ${weatherData.humidity || 'N/A'}%</p>
                    <p><strong>Wind Speed:</strong> ${weatherData.wind_speed || 'N/A'} km/h</p>
                    <p><strong>Condition:</strong> ${weatherData.description || 'N/A'}</p>
                </div>
            </div>
        `;
    }
}

function updateGandakiWeatherDisplay(gandakiData) {
    console.log('Updating Gandaki weather display:', gandakiData);
    
    const gandakiContainer = document.getElementById('gandaki-weather-display');
    if (gandakiContainer && gandakiData && gandakiData.cities) {
        let html = '<div class="gandaki-weather-section"><h5>🏔️ Gandaki Province Weather</h5>';
        
        Object.entries(gandakiData.cities).forEach(([cityKey, cityData]) => {
            html += `
                <div class="city-weather-card mb-3">
                    <div class="card">
                        <div class="card-body">
                            <h6 class="card-title">${cityData.name || cityKey}</h6>
                            <p class="card-text">
                                <strong>Temperature:</strong> ${cityData.temperature || 'N/A'}°C<br>
                                <strong>Humidity:</strong> ${cityData.humidity || 'N/A'}%<br>
                                <strong>Wind Speed:</strong> ${cityData.wind_speed || 'N/A'} km/h<br>
                                <strong>Condition:</strong> ${cityData.description || 'N/A'}
                            </p>
                        </div>
                    </div>
                </div>
            `;
        });
        
        html += '</div>';
        gandakiContainer.innerHTML = html;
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
    console.log('=== loadFarmingCalendar called ===');
    
    const calendarContainer = document.getElementById('calendarResult');
    console.log('Calendar container found:', calendarContainer);
    
    if (!calendarContainer) {
        console.error('Calendar container not found!');
        return;
    }
    
    // Show loading message
    calendarContainer.innerHTML = '<div class="loading">📅 Loading dynamic calendar data...</div>';
    console.log('Loading message displayed');
    
    const apiUrl = `${API_BASE_URL}/calendar/current?language=${currentLanguage}`;
    console.log('API URL:', apiUrl);
    console.log('API_BASE_URL:', API_BASE_URL);
    console.log('currentLanguage:', currentLanguage);
    
    fetch(apiUrl)
        .then(response => {
            console.log('Calendar API response status:', response.status);
            console.log('Calendar API response ok:', response.ok);
            if (!response.ok) {
                throw new Error(`HTTP error! status: ${response.status}`);
            }
            return response.json();
        })
        .then(data => {
            console.log('Dynamic calendar data received:', data);
            displayDynamicCalendar(data);
        })
        .catch(error => {
            console.error('Calendar error:', error);
            calendarContainer.innerHTML = 
                '<div class="alert alert-danger">पञ्चाङ्ग जानकारी लोड गर्न सकिएन - ' + error.message + '</div>';
        });
}

function displayDynamicCalendar(data) {
    console.log('=== displayDynamicCalendar called ===');
    console.log('Data received:', data);
    
    const calendarContainer = document.getElementById('calendarResult');
    console.log('Calendar container in display function:', calendarContainer);
    
    if (!calendarContainer) {
        console.error('Calendar container not found in displayDynamicCalendar!');
        return;
    }
    
    const month = data.month || {};
    const crops = data.crops || {};
    const dynamicMode = data.dynamic_mode || false;
    const lastUpdated = data.last_updated || 'Unknown';
    
    let html = `
        <div class="calendar-card">
            <h4>📅 ${month.english_name || 'Current Month'} (${month.name || 'असार'})</h4>
            <p><strong>AI-Enhanced Dynamic Calendar</strong></p>
            <div class="status-bar">
                <span class="badge ${dynamicMode ? 'bg-success' : 'bg-warning'}">
                    ${dynamicMode ? '🎯 Dynamic Mode' : '⚠️ Static Mode'}
                </span>
                <span class="badge bg-info">🕒 Updated: ${lastUpdated}</span>
            </div>
            <div class="alert alert-info">
                <strong>Month:</strong> ${month.description || 'Monsoon season'}<br>
                <strong>Total Crops:</strong> ${data.total_crops || 0}<br>
                <strong>High Priority:</strong> ${data.high_priority_crops || 0}
            </div>
        </div>
    `;
    
    console.log('Basic HTML created:', html);
    
    // Add crop information
    if (Object.keys(crops).length > 0) {
        html += '<div class="crops-section"><h5>🌾 Current Crops:</h5>';
        
        Object.entries(crops).forEach(([cropKey, cropData]) => {
            const diseaseRisk = cropData.disease_risk || {};
            const weatherImpact = cropData.weather_impact || {};
            
            html += `
                <div class="crop-card mb-3">
                    <div class="card">
                        <div class="card-body">
                            <h6 class="card-title">
                                ${cropData.english_name || cropKey} (${cropData.name || cropKey})
                                <span class="badge bg-${cropData.priority === 'high' ? 'danger' : cropData.priority === 'medium' ? 'warning' : 'secondary'}">
                                    ${cropData.priority || 'normal'} priority
                                </span>
                            </h6>
                            <p class="card-text">
                                <strong>Stage:</strong> ${cropData.stage || 'Unknown'}<br>
                                <strong>Disease Risk:</strong> 
                                <span class="badge bg-${diseaseRisk.risk_level === 'high' ? 'danger' : diseaseRisk.risk_level === 'medium' ? 'warning' : 'success'}">
                                    ${diseaseRisk.risk_level || 'low'}
                                </span>
                                <br>
                                <strong>Weather Impact:</strong> 
                                <span class="badge bg-${weatherImpact.impact === 'positive' ? 'success' : weatherImpact.impact === 'negative' ? 'danger' : 'secondary'}">
                                    ${weatherImpact.impact || 'neutral'}
                                </span>
                            </p>
                            
                            <div class="activities-section">
                                <strong>🎯 Current Activities:</strong>
                                <ul class="mt-2">
            `;
            
            (cropData.activities || []).forEach(activity => {
                html += `<li>${activity}</li>`;
            });
            
            html += `
                                </ul>
                            </div>
                            
                            ${diseaseRisk.risk_factors && diseaseRisk.risk_factors.length > 0 ? `
                                <div class="risk-factors mt-2">
                                    <strong>⚠️ Risk Factors:</strong>
                                    <ul class="mt-1">
                                        ${diseaseRisk.risk_factors.map(factor => `<li>${factor}</li>`).join('')}
                                    </ul>
                                </div>
                            ` : ''}
                            
                            ${weatherImpact.recommendations && weatherImpact.recommendations.length > 0 ? `
                                <div class="weather-recommendations mt-2">
                                    <strong>🌤️ Weather Recommendations:</strong>
                                    <ul class="mt-1">
                                        ${weatherImpact.recommendations.map(rec => `<li>${rec}</li>`).join('')}
                                    </ul>
                                </div>
                            ` : ''}
                        </div>
                    </div>
                </div>
            `;
        });
        
        html += '</div>';
    }
    
    // Add general advice
    if (data.general_advice && data.general_advice.length > 0) {
        html += `
            <div class="general-advice mt-3">
                <h5>💡 General Advice:</h5>
                <ul>
                    ${data.general_advice.map(advice => `<li>${advice}</li>`).join('')}
                </ul>
            </div>
        `;
    }
    
    // Add weather conditions
    if (data.weather_conditions) {
        const weather = data.weather_conditions;
        html += `
            <div class="weather-conditions mt-3">
                <h5>🌤️ Current Weather Conditions:</h5>
                <div class="alert alert-primary">
                    <strong>Temperature:</strong> ${weather.temperature || 'N/A'}°C<br>
                    <strong>Humidity:</strong> ${weather.humidity || 'N/A'}%<br>
                    <strong>Wind Speed:</strong> ${weather.wind_speed || 'N/A'} km/h<br>
                    <strong>Description:</strong> ${weather.description || 'N/A'}
                </div>
            </div>
        `;
    }
    
    console.log('Final HTML:', html);
    calendarContainer.innerHTML = html;
}
    
    // Display AI-supported crops with detailed information
    const aiCrops = ['धान', 'मकै', 'आलु', 'गोलभेंडा', 'गहुँ'];
    console.log('AI crops to process:', aiCrops);
    
    html += `<div class="ai-crops-section">`;
    html += `<h5>🤖 AI-Supported Crops:</h5>`;
    
    aiCrops.forEach(crop => {
        console.log(`Processing crop: ${crop}`);
        console.log(`Crop data:`, data.activities[crop]);
        
        if (data.activities[crop] && typeof data.activities[crop] === 'object') {
            const cropData = data.activities[crop];
            const riskColor = getRiskColor(cropData.ai_disease_risk);
            console.log(`Risk color for ${crop}:`, riskColor);
            
            html += `
                <div class="crop-card mb-3 p-3 border rounded">
                    <div class="crop-header">
                        <h6>🌱 ${crop}</h6>
                        <span class="risk-badge ${riskColor}">${cropData.ai_disease_risk} जोखिम</span>
                    </div>
                    <div class="crop-details mt-2">
                        <p><strong>📋 गतिविधि:</strong> ${cropData.activity}</p>
                        <p><strong>💡 सुझाव:</strong> ${cropData.care_tips}</p>
                        <p><strong>🔍 रोग निगरानी:</strong> ${cropData.disease_watch}</p>
                    </div>
                </div>
            `;
        } else {
            console.log(`No data found for crop: ${crop}`);
        }
    });
    
    html += `</div>`;
    
    // Display other crops
    const otherCrops = Object.keys(data.activities).filter(crop => 
        !aiCrops.includes(crop) && typeof data.activities[crop] === 'string'
    );
    
    console.log('Other crops found:', otherCrops);
    
    if (otherCrops.length > 0) {
        html += `
            <div class="other-crops-section mt-3">
                <h5>📋 अन्य बालीहरू:</h5>
                <ul>`;
        
        otherCrops.forEach(crop => {
            html += `<li><strong>${crop}:</strong> ${data.activities[crop]}</li>`;
        });
        
        html += `</ul></div>`;
    }
    
    console.log('Final HTML:', html);
    calendarContainer.innerHTML = html;
    console.log('Calendar HTML set successfully');
}

function getRiskColor(riskLevel) {
    switch(riskLevel) {
        case 'कम': return 'risk-low';
        case 'मध्यम': return 'risk-medium';
        case 'उच्च': return 'risk-high';
        default: return 'risk-low';
    }
}

function displayCalendarAdvice(data) {
    const t = translations[currentLanguage] || translations.english;
    const calendarContainer = document.getElementById('calendar-content');
    
    if (!calendarContainer) return;
    
    let calendarHTML = `
        <div class="calendar-advice">
            <h3>${t.farmingCalendar}</h3>
            <div class="current-month-info">
                <h4>${data.current_month || 'Current Month'}</h4>
            </div>
    `;
    
    // Display monthly activities
    if (data.monthly_activities && Object.keys(data.monthly_activities).length > 0) {
        calendarHTML += `
            <div class="monthly-activities">
                <h5>Monthly Activities</h5>
                <div class="activities-grid">
        `;
        
        Object.entries(data.monthly_activities).forEach(([crop, activity]) => {
            if (activity !== '-') {
                calendarHTML += `
                    <div class="activity-item">
                        <strong>${crop}:</strong> ${activity}
                    </div>
                `;
            }
        });
        
        calendarHTML += `
                </div>
            </div>
        `;
    }
    
    // Display planting advice
    if (data.planting_advice && data.planting_advice.description) {
        calendarHTML += `
            <div class="planting-advice">
                <h5>Planting Advice</h5>
                <p>${data.planting_advice.description}</p>
            </div>
        `;
    }
    
    // Display recommendations
    if (data.recommendations && data.recommendations.length > 0) {
        calendarHTML += `
            <div class="recommendations">
                <h5>Recommendations</h5>
                <ul>
        `;
        
        data.recommendations.forEach(rec => {
            calendarHTML += `<li>${rec}</li>`;
        });
        
        calendarHTML += `
                </ul>
            </div>
        `;
    }
    
    // Display traditional wisdom
    if (data.traditional_wisdom && data.traditional_wisdom.length > 0) {
        calendarHTML += `
            <div class="traditional-wisdom">
                <h5>Traditional Wisdom</h5>
                <div class="wisdom-items">
        `;
        
        data.traditional_wisdom.forEach(wisdom => {
            calendarHTML += `
                <div class="wisdom-item">
                    <p>${wisdom}</p>
                </div>
            `;
        });
        
        calendarHTML += `
                </div>
            </div>
        `;
    }
    
    calendarHTML += `
        </div>
    `;
    
    calendarContainer.innerHTML = calendarHTML;
}

// Weather functions
function loadDetailedWeather() {
    console.log('Loading detailed weather...');
    
    // Load current weather
    fetch(`${API_BASE_URL}/weather/current?location=Pokhara`)
        .then(response => response.json())
        .then(data => {
            displayCurrentWeather(data);
        })
        .catch(error => {
            console.error('Current weather error:', error);
        });
    
    // Load comprehensive alerts
    fetch(`${API_BASE_URL}/weather/alerts/comprehensive?location=Pokhara&language=${currentLanguage}`)
        .then(response => response.json())
        .then(data => {
            displayWeatherAlerts(data);
        })
        .catch(error => {
            console.error('Weather alerts error:', error);
        });
    
    // Load Gandaki Province weather
    fetch(`${API_BASE_URL}/weather/gandaki?language=${currentLanguage}`)
        .then(response => response.json())
        .then(data => {
            displayGandakiWeather(data);
        })
        .catch(error => {
            console.error('Gandaki weather error:', error);
        });
}

function displayCurrentWeather(data) {
    const weatherContainer = document.getElementById('current-weather-display');
    if (!weatherContainer) return;
    
    const t = translations[currentLanguage] || translations.english;
    
    let weatherHTML = `
        <div class="weather-card">
            <div class="weather-header">
                <h4>📍 ${data.location}</h4>
                <span class="weather-time">${new Date().toLocaleTimeString()}</span>
            </div>
            <div class="weather-main">
                <div class="temperature">${data.temperature}°C</div>
                <div class="weather-desc">${data.description}</div>
            </div>
            <div class="weather-details">
                <div class="weather-item">
                    <i class="fas fa-tint"></i>
                    <span>Humidity: ${data.humidity}%</span>
                </div>
                <div class="weather-item">
                    <i class="fas fa-wind"></i>
                    <span>Wind: ${data.wind_speed} km/h</span>
                </div>
                <div class="weather-item">
                    <i class="fas fa-compress-arrows-alt"></i>
                    <span>Pressure: ${data.pressure} hPa</span>
                </div>
                <div class="weather-item">
                    <i class="fas fa-eye"></i>
                    <span>Visibility: ${data.visibility} km</span>
                </div>
            </div>
        </div>
    `;
    
    weatherContainer.innerHTML = weatherHTML;
}

function displayWeatherAlerts(data) {
    const alertsContainer = document.getElementById('weather-alerts-display');
    if (!alertsContainer) return;
    
    const t = translations[currentLanguage] || translations.english;
    
    let alertsHTML = `
        <div class="alerts-section">
            <h5>🚨 Weather Alerts (${data.alert_count})</h5>
    `;
    
    if (data.alerts && data.alerts.length > 0) {
        alertsHTML += '<div class="alerts-grid">';
        
        data.alerts.forEach(alert => {
            const severityClass = `alert-${alert.severity}`;
            alertsHTML += `
                <div class="alert-card ${severityClass}">
                    <div class="alert-header">
                        <span class="alert-type">${alert.type.replace('_', ' ').toUpperCase()}</span>
                        <span class="alert-severity">${alert.severity}</span>
                    </div>
                    <div class="alert-message">${alert.message}</div>
                    <div class="alert-impact">
                        <strong>Impact:</strong> ${alert.farming_impact}
                    </div>
                    <div class="alert-recommendations">
                        <strong>Actions:</strong>
                        <ul>
                            ${alert.recommendations.map(rec => `<li>${rec}</li>`).join('')}
                        </ul>
                    </div>
                </div>
            `;
        });
        
        alertsHTML += '</div>';
    } else {
        alertsHTML += '<div class="no-alerts">✅ No weather alerts currently</div>';
    }
    
    alertsHTML += '</div>';
    alertsContainer.innerHTML = alertsHTML;
}

function displayGandakiWeather(data) {
    const gandakiContainer = document.getElementById('gandaki-weather-display');
    if (!gandakiContainer) return;
    
    const t = translations[currentLanguage] || translations.english;
    
    let gandakiHTML = `
        <div class="gandaki-weather-section">
            <h5>🏔️ Gandaki Province Weather</h5>
            <div class="province-summary">
                <div class="summary-card">
                    <div class="summary-stat">
                        <span class="stat-label">Average Temperature</span>
                        <span class="stat-value">${data.summary.average_temperature}°C</span>
                    </div>
                    <div class="summary-stat">
                        <span class="stat-label">Average Humidity</span>
                        <span class="stat-value">${data.summary.average_humidity}%</span>
                    </div>
                    <div class="summary-stat">
                        <span class="stat-label">Cities</span>
                        <span class="stat-value">${data.summary.cities_count}</span>
                    </div>
                </div>
                <div class="summary-text">${data.summary.summary_text}</div>
            </div>
            <div class="cities-grid">
    `;
    
    // Display city weather cards
    Object.entries(data.cities).forEach(([city, weather]) => {
        if (weather.error) {
            gandakiHTML += `
                <div class="city-card error">
                    <h6>${city}</h6>
                    <div class="error-message">Weather data unavailable</div>
                </div>
            `;
        } else {
            gandakiHTML += `
                <div class="city-card">
                    <div class="city-header">
                        <h6>${city}</h6>
                        <span class="city-temp">${weather.temperature}°C</span>
                    </div>
                    <div class="city-details">
                        <div class="city-desc">${weather.description}</div>
                        <div class="city-humidity">💧 ${weather.humidity}%</div>
                        <div class="city-wind">💨 ${weather.wind_speed} km/h</div>
                    </div>
                    ${weather.farming_advice ? `
                        <div class="farming-advice">
                            <strong>Farming Advice:</strong>
                            <div class="advice-item">
                                <strong>Suitable:</strong> ${weather.farming_advice.suitable_activities.join(', ')}
                            </div>
                            <div class="advice-item">
                                <strong>Avoid:</strong> ${weather.farming_advice.avoid_activities.join(', ')}
                            </div>
                        </div>
                    ` : ''}
                </div>
            `;
        }
    });
    
    gandakiHTML += `
            </div>
        </div>
    `;
    
    gandakiContainer.innerHTML = gandakiHTML;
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

// Make functions available globally for HTML onclick handlers
window.toggleLanguage = toggleLanguage;
window.updateMobileUILanguage = updateMobileUILanguage;
window.showSection = showSection;
window.handleImageUpload = handleImageUpload;
window.loadWeatherSummary = loadWeatherSummary;
window.showWeather = showWeather;
window.takePicture = takePicture;
window.loadDetailedWeather = loadDetailedWeather;
window.loadUserProfile = loadUserProfile;
window.diagnoseMobile = diagnoseMobile;
window.diagnoseWithoutPhoto = diagnoseWithoutPhoto;

// ========================================
// COMPREHENSIVE FEATURES - NEW FUNCTIONS
// ========================================

// Extended Bottom Menu Functions
function showBottomMenu() {
    const menu = document.getElementById('extendedBottomMenu');
    if (menu) {
        menu.classList.remove('hidden');
    }
}

function hideBottomMenu() {
    const menu = document.getElementById('extendedBottomMenu');
    if (menu) {
        menu.classList.add('hidden');
    }
}

// ========================================
// MY FARM MANAGEMENT FUNCTIONS
// ========================================

// Farmer Registration
async function registerFarmer() {
    const name = document.getElementById('farmerName').value;
    const phone = document.getElementById('farmerPhone').value;
    const location = document.getElementById('farmerLocation').value;
    
    if (!name || !phone) {
        alert('कृपया नाम र फोन नम्बर भर्नुहोस्');
        return;
    }
    
    try {
        const response = await fetch(`${API_BASE_URL}/farmers/register`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                name: name,
                phone: phone,
                location: location,
                language: currentLanguage
            })
        });
        
        const data = await response.json();
        
        if (data.status === 'success') {
            alert('किसान सफलतापूर्वक दर्ता भयो!');
            // Clear form
            document.getElementById('farmerName').value = '';
            document.getElementById('farmerPhone').value = '';
            document.getElementById('farmerLocation').value = '';
        } else {
            alert('दर्ता गर्न समस्या भयो: ' + data.message);
        }
    } catch (error) {
        alert('सर्भर जडान समस्या: ' + error.message);
    }
}

// Crop Lifecycle
async function getCropLifecycle() {
    const crop = document.getElementById('cropLifecycleSelect').value;
    const resultDiv = document.getElementById('cropLifecycleResult');
    
    if (!crop) {
        alert('कृपया बाली छान्नुहोस्');
        return;
    }
    
    resultDiv.innerHTML = '<div class="text-center"><i class="fas fa-spinner fa-spin"></i> लोड हुँदै...</div>';
    
    try {
        const response = await fetch(`${API_BASE_URL}/crop-lifecycle/${crop}?language=${currentLanguage}`);
        const data = await response.json();
        
        if (data.status === 'success') {
            resultDiv.innerHTML = `
                <div class="success-card">
                    <h6>🌾 ${data.crop_info.name} जीवनचक्र</h6>
                    <div class="mb-3">
                        <strong>अवधि:</strong> ${data.crop_info.duration}<br>
                        <strong>मौसम:</strong> ${data.crop_info.season}<br>
                        <strong>मिति:</strong> ${data.crop_info.planting_date}
                    </div>
                    <div class="mb-3">
                        <strong>चरणहरू:</strong>
                        <ul class="mt-2">
                            ${data.lifecycle_stages.map(stage => `
                                <li><strong>${stage.stage}:</strong> ${stage.description} (${stage.duration})</li>
                            `).join('')}
                        </ul>
                    </div>
                    <div class="alert alert-info">
                        <strong>सुझावहरू:</strong><br>
                        ${data.recommendations.join('<br>')}
                    </div>
                </div>
            `;
        } else {
            resultDiv.innerHTML = `<div class="danger-card">त्रुटि: ${data.message}</div>`;
        }
    } catch (error) {
        resultDiv.innerHTML = `<div class="danger-card">जडान समस्या: ${error.message}</div>`;
    }
}

// ========================================
// COMMUNICATION FUNCTIONS
// ========================================

// WhatsApp Service
async function sendWhatsApp() {
    const number = document.getElementById('whatsappNumber').value;
    const message = document.getElementById('whatsappMessage').value;
    const resultDiv = document.getElementById('communicationResult');
    
    if (!number || !message) {
        alert('कृपया फोन नम्बर र सन्देश भर्नुहोस्');
        return;
    }
    
    resultDiv.innerHTML = '<div class="text-center"><i class="fas fa-spinner fa-spin"></i> पठाउँदै...</div>';
    
    try {
        const response = await fetch(`${API_BASE_URL}/whatsapp/send`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                phone: number,
                message: message,
                language: currentLanguage
            })
        });
        
        const data = await response.json();
        
        if (data.status === 'success') {
            resultDiv.innerHTML = `
                <div class="success-card">
                    <strong>✅ WhatsApp सफलतापूर्वक पठाइयो!</strong><br>
                    <small>Message ID: ${data.message_id}</small>
                </div>
            `;
            // Clear form
            document.getElementById('whatsappMessage').value = '';
        } else {
            resultDiv.innerHTML = `<div class="danger-card">त्रुटि: ${data.message}</div>`;
        }
    } catch (error) {
        resultDiv.innerHTML = `<div class="danger-card">जडान समस्या: ${error.message}</div>`;
    }
}

async function getWhatsAppStatus() {
    const resultDiv = document.getElementById('communicationResult');
    
    resultDiv.innerHTML = '<div class="text-center"><i class="fas fa-spinner fa-spin"></i> जाँच गर्दै...</div>';
    
    try {
        const response = await fetch(`${API_BASE_URL}/whatsapp/status`);
        const data = await response.json();
        
        if (data.status === 'success') {
            resultDiv.innerHTML = `
                <div class="alert-card">
                    <strong>📱 WhatsApp स्थिति</strong><br>
                    <small>Status: ${data.service_status}<br>
                    Connected: ${data.is_connected ? 'हो' : 'छैन'}<br>
                    Last Check: ${data.last_check}</small>
                </div>
            `;
        } else {
            resultDiv.innerHTML = `<div class="danger-card">स्थिति प्राप्त गर्न सकिएन: ${data.message}</div>`;
        }
    } catch (error) {
        resultDiv.innerHTML = `<div class="danger-card">जडान समस्या: ${error.message}</div>`;
    }
}

// SMS Service
async function sendSMS() {
    const number = document.getElementById('smsNumber').value;
    const message = document.getElementById('smsMessage').value;
    const resultDiv = document.getElementById('communicationResult');
    
    if (!number || !message) {
        alert('कृपया फोन नम्बर र सन्देश भर्नुहोस्');
        return;
    }
    
    resultDiv.innerHTML = '<div class="text-center"><i class="fas fa-spinner fa-spin"></i> पठाउँदै...</div>';
    
    try {
        const response = await fetch(`${API_BASE_URL}/sms/send`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                phone: number,
                message: message,
                language: currentLanguage
            })
        });
        
        const data = await response.json();
        
        if (data.status === 'success') {
            resultDiv.innerHTML = `
                <div class="success-card">
                    <strong>✅ SMS सफलतापूर्वक पठाइयो!</strong><br>
                    <small>Message ID: ${data.message_id}</small>
                </div>
            `;
            // Clear form
            document.getElementById('smsMessage').value = '';
        } else {
            resultDiv.innerHTML = `<div class="danger-card">त्रुटि: ${data.message}</div>`;
        }
    } catch (error) {
        resultDiv.innerHTML = `<div class="danger-card">जडान समस्या: ${error.message}</div>`;
    }
}

// ========================================
// ANALYTICS FUNCTIONS
// ========================================

async function getDashboardStats() {
    const resultDiv = document.getElementById('analyticsResult');
    
    resultDiv.innerHTML = '<div class="text-center"><i class="fas fa-spinner fa-spin"></i> लोड हुँदै...</div>';
    
    try {
        const response = await fetch(`${API_BASE_URL}/stats/dashboard?language=${currentLanguage}`);
        const data = await response.json();
        
        if (data.status === 'success') {
            const stats = data.stats;
            resultDiv.innerHTML = `
                <div class="success-card">
                    <h6>📊 Dashboard Statistics</h6>
                    <div class="row text-center">
                        <div class="col-6 mb-3">
                            <strong>${stats.total_farmers}</strong><br>
                            <small>कुल किसानहरू</small>
                        </div>
                        <div class="col-6 mb-3">
                            <strong>${stats.total_diagnoses}</strong><br>
                            <small>कुल निदानहरू</small>
                        </div>
                        <div class="col-6 mb-3">
                            <strong>${stats.active_crops}</strong><br>
                            <small>सक्रिय बालीहरू</small>
                        </div>
                        <div class="col-6 mb-3">
                            <strong>${stats.weather_alerts}</strong><br>
                            <small>मौसम चेतावनीहरू</small>
                        </div>
                    </div>
                    <div class="alert alert-info">
                        <small>Last Updated: ${stats.last_updated}</small>
                    </div>
                </div>
            `;
        } else {
            resultDiv.innerHTML = `<div class="danger-card">त्रुटि: ${data.message}</div>`;
        }
    } catch (error) {
        resultDiv.innerHTML = `<div class="danger-card">जडान समस्या: ${error.message}</div>`;
    }
}

async function getFarmAnalytics() {
    const resultDiv = document.getElementById('analyticsResult');
    
    resultDiv.innerHTML = '<div class="text-center"><i class="fas fa-spinner fa-spin"></i> विश्लेषण गर्दै...</div>';
    
    try {
        const response = await fetch(`${API_BASE_URL}/analytics/farm?language=${currentLanguage}`);
        const data = await response.json();
        
        if (data.status === 'success') {
            const analytics = data.analytics;
            resultDiv.innerHTML = `
                <div class="success-card">
                    <h6>🌾 Farm Analytics</h6>
                    <div class="mb-3">
                        <strong>मुख्य बालीहरू:</strong><br>
                        ${analytics.top_crops.map(crop => `
                            <span class="badge bg-success me-1">${crop.name} (${crop.count})</span>
                        `).join('')}
                    </div>
                    <div class="mb-3">
                        <strong>रोग पत्ता लगाउने दर:</strong><br>
                        <div class="progress mb-2">
                            <div class="progress-bar bg-success" style="width: ${analytics.detection_accuracy}%">
                                ${analytics.detection_accuracy}%
                            </div>
                        </div>
                    </div>
                    <div class="alert alert-info">
                        <strong>सुझावहरू:</strong><br>
                        ${analytics.recommendations.join('<br>')}
                    </div>
                </div>
            `;
        } else {
            resultDiv.innerHTML = `<div class="danger-card">त्रुटि: ${data.message}</div>`;
        }
    } catch (error) {
        resultDiv.innerHTML = `<div class="danger-card">जडान समस्या: ${error.message}</div>`;
    }
}

async function getSystemHealth() {
    const resultDiv = document.getElementById('analyticsResult');
    
    resultDiv.innerHTML = '<div class="text-center"><i class="fas fa-spinner fa-spin"></i> जाँच गर्दै...</div>';
    
    try {
        const response = await fetch(`${API_BASE_URL}/system/health`);
        const data = await response.json();
        
        if (data.status === 'success') {
            const health = data.health;
            resultDiv.innerHTML = `
                <div class="success-card">
                    <h6>🔧 System Health</h6>
                    <div class="mb-3">
                        <strong>API Status:</strong> 
                        <span class="badge ${health.api_status === 'healthy' ? 'bg-success' : 'bg-danger'}">
                            ${health.api_status}
                        </span><br>
                        <strong>Database:</strong> 
                        <span class="badge ${health.database_status === 'connected' ? 'bg-success' : 'bg-danger'}">
                            ${health.database_status}
                        </span><br>
                        <strong>AI Models:</strong> 
                        <span class="badge ${health.ai_models_status === 'loaded' ? 'bg-success' : 'bg-warning'}">
                            ${health.ai_models_status}
                        </span>
                    </div>
                    <div class="alert alert-info">
                        <small>System Uptime: ${health.uptime}<br>
                        Memory Usage: ${health.memory_usage}<br>
                        Last Check: ${health.last_check}</small>
                    </div>
                </div>
            `;
        } else {
            resultDiv.innerHTML = `<div class="danger-card">स्वास्थ्य जानकारी प्राप्त गर्न सकिएन</div>`;
        }
    } catch (error) {
        resultDiv.innerHTML = `<div class="danger-card">जडान समस्या: ${error.message}</div>`;
    }
}

async function exportData() {
    try {
        const response = await fetch(`${API_BASE_URL}/export/data?format=json&language=${currentLanguage}`);
        const data = await response.json();
        
        if (data.status === 'success') {
            // Create and download file
            const dataStr = "data:text/json;charset=utf-8," + encodeURIComponent(JSON.stringify(data.export_data, null, 2));
            const downloadAnchorNode = document.createElement('a');
            downloadAnchorNode.setAttribute("href", dataStr);
            downloadAnchorNode.setAttribute("download", `agrisathi_export_${new Date().toISOString().split('T')[0]}.json`);
            document.body.appendChild(downloadAnchorNode);
            downloadAnchorNode.click();
            downloadAnchorNode.remove();
            
            alert('डेटा सफलतापूर्वक export भयो!');
        } else {
            alert('Export गर्न समस्या भयो: ' + data.message);
        }
    } catch (error) {
        alert('Export समस्या: ' + error.message);
    }
}

// ========================================
// MULTILINGUAL FUNCTIONS
// ========================================

async function setLanguage(language) {
    currentLanguage = language;
    localStorage.setItem('selectedLanguage', language);
    
    const resultDiv = document.getElementById('multilingualResult');
    resultDiv.innerHTML = `
        <div class="success-card">
            <strong>✅ भाषा सफलतापूर्वक परिवर्तन भयो!</strong><br>
            <small>Selected Language: ${languages[language]}</small>
        </div>
    `;
    
    // Update UI language
    updateMobileUILanguage();
    
    // Show current language selection
    setTimeout(() => {
        resultDiv.innerHTML = `
            <div class="alert-card">
                <strong>हालको भाषा / Current Language:</strong><br>
                <span class="badge bg-primary">${languages[language]}</span>
            </div>
        `;
    }, 2000);
}

async function translateContent() {
    const text = document.getElementById('translateText').value;
    const targetLang = document.getElementById('translateLang').value;
    const resultDiv = document.getElementById('multilingualResult');
    
    if (!text) {
        alert('कृपया अनुवाद गर्नका लागि text लेख्नुहोस्');
        return;
    }
    
    resultDiv.innerHTML = '<div class="text-center"><i class="fas fa-spinner fa-spin"></i> अनुवाद गर्दै...</div>';
    
    try {
        const response = await fetch(`${API_BASE_URL}/translate`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                text: text,
                target_language: targetLang,
                source_language: currentLanguage
            })
        });
        
        const data = await response.json();
        
        if (data.status === 'success') {
            resultDiv.innerHTML = `
                <div class="success-card">
                    <h6>🌐 Translation Result</h6>
                    <div class="mb-2">
                        <strong>Original (${currentLanguage}):</strong><br>
                        <em>"${text}"</em>
                    </div>
                    <div class="mb-2">
                        <strong>Translated (${targetLang}):</strong><br>
                        <strong>"${data.translated_text}"</strong>
                    </div>
                    <div class="alert alert-info">
                        <small>Confidence: ${data.confidence}%</small>
                    </div>
                </div>
            `;
        } else {
            resultDiv.innerHTML = `<div class="danger-card">अनुवाद त्रुटि: ${data.message}</div>`;
        }
    } catch (error) {
        resultDiv.innerHTML = `<div class="danger-card">जडान समस्या: ${error.message}</div>`;
    }
}

// ========================================
// ADMIN FUNCTIONS
// ========================================

async function getSystemInfo() {
    const resultDiv = document.getElementById('adminResult');
    
    resultDiv.innerHTML = '<div class="text-center"><i class="fas fa-spinner fa-spin"></i> लोड हुँदै...</div>';
    
    try {
        const response = await fetch(`${API_BASE_URL}/admin/system-info`);
        const data = await response.json();
        
        if (data.status === 'success') {
            const info = data.system_info;
            resultDiv.innerHTML = `
                <div class="success-card">
                    <h6>🖥️ System Information</h6>
                    <div class="mb-3">
                        <strong>Version:</strong> ${info.version}<br>
                        <strong>Python:</strong> ${info.python_version}<br>
                        <strong>Flask:</strong> ${info.flask_version}<br>
                        <strong>Platform:</strong> ${info.platform}
                    </div>
                    <div class="mb-3">
                        <strong>Server:</strong><br>
                        Host: ${info.host}<br>
                        Port: ${info.port}<br>
                        Debug: ${info.debug ? 'On' : 'Off'}
                    </div>
                    <div class="alert alert-info">
                        <small>Started: ${info.start_time}<br>
                        Uptime: ${info.uptime}</small>
                    </div>
                </div>
            `;
        } else {
            resultDiv.innerHTML = `<div class="danger-card">जानकारी प्राप्त गर्न सकिएन</div>`;
        }
    } catch (error) {
        resultDiv.innerHTML = `<div class="danger-card">जडान समस्या: ${error.message}</div>`;
    }
}

async function getUserStats() {
    const resultDiv = document.getElementById('adminResult');
    
    resultDiv.innerHTML = '<div class="text-center"><i class="fas fa-spinner fa-spin"></i> गणना गर्दै...</div>';
    
    try {
        const response = await fetch(`${API_BASE_URL}/admin/user-stats`);
        const data = await response.json();
        
        if (data.status === 'success') {
            const stats = data.user_stats;
            resultDiv.innerHTML = `
                <div class="success-card">
                    <h6>👥 User Statistics</h6>
                    <div class="row text-center mb-3">
                        <div class="col-6">
                            <strong>${stats.total_users}</strong><br>
                            <small>कुल प्रयोगकर्ता</small>
                        </div>
                        <div class="col-6">
                            <strong>${stats.active_today}</strong><br>
                            <small>आज सक्रिय</small>
                        </div>
                        <div class="col-6">
                            <strong>${stats.new_this_week}</strong><br>
                            <small>यो हप्ता नयाँ</small>
                        </div>
                        <div class="col-6">
                            <strong>${stats.total_sessions}</strong><br>
                            <small>कुल सेसनहरू</small>
                        </div>
                    </div>
                    <div class="mb-3">
                        <strong>प्रिय भाषाहरू:</strong><br>
                        ${Object.entries(stats.language_distribution).map(([lang, count]) => `
                            <span class="badge bg-secondary me-1">${lang}: ${count}</span>
                        `).join('')}
                    </div>
                </div>
            `;
        } else {
            resultDiv.innerHTML = `<div class="danger-card">तथ्याङ्क प्राप्त गर्न सकिएन</div>`;
        }
    } catch (error) {
        resultDiv.innerHTML = `<div class="danger-card">जडान समस्या: ${error.message}</div>`;
    }
}

async function getAPIStatus() {
    const resultDiv = document.getElementById('adminResult');
    
    resultDiv.innerHTML = '<div class="text-center"><i class="fas fa-spinner fa-spin"></i> जाँच गर्दै...</div>';
    
    try {
        const response = await fetch(`${API_BASE_URL}/admin/api-status`);
        const data = await response.json();
        
        if (data.status === 'success') {
            const apiStatus = data.api_status;
            resultDiv.innerHTML = `
                <div class="success-card">
                    <h6>🔗 API Status</h6>
                    <div class="mb-3">
                        ${apiStatus.endpoints.map(endpoint => `
                            <div class="d-flex justify-content-between align-items-center mb-2">
                                <span>${endpoint.path}</span>
                                <span class="badge ${endpoint.status === 'active' ? 'bg-success' : 'bg-danger'}">
                                    ${endpoint.status}
                                </span>
                            </div>
                        `).join('')}
                    </div>
                    <div class="alert alert-info">
                        <strong>Total Endpoints:</strong> ${apiStatus.total_endpoints}<br>
                        <strong>Active:</strong> ${apiStatus.active_endpoints}<br>
                        <strong>Response Time:</strong> ${apiStatus.avg_response_time}ms
                    </div>
                </div>
            `;
        } else {
            resultDiv.innerHTML = `<div class="danger-card">API स्थिति प्राप्त गर्न सकिएन</div>`;
        }
    } catch (error) {
        resultDiv.innerHTML = `<div class="danger-card">जडान समस्या: ${error.message}</div>`;
    }
}

async function getDBStatus() {
    const resultDiv = document.getElementById('adminResult');
    
    resultDiv.innerHTML = '<div class="text-center"><i class="fas fa-spinner fa-spin"></i> जाँच गर्दै...</div>';
    
    try {
        const response = await fetch(`${API_BASE_URL}/admin/database-status`);
        const data = await response.json();
        
        if (data.status === 'success') {
            const dbStatus = data.database_status;
            resultDiv.innerHTML = `
                <div class="success-card">
                    <h6>🗄️ Database Status</h6>
                    <div class="mb-3">
                        <strong>Connection:</strong> 
                        <span class="badge ${dbStatus.connection === 'connected' ? 'bg-success' : 'bg-danger'}">
                            ${dbStatus.connection}
                        </span><br>
                        <strong>Database:</strong> ${dbStatus.database_name}<br>
                        <strong>Tables:</strong> ${dbStatus.total_tables}
                    </div>
                    <div class="mb-3">
                        <strong>Record Counts:</strong><br>
                        ${Object.entries(dbStatus.table_counts).map(([table, count]) => `
                            ${table}: <strong>${count}</strong><br>
                        `).join('')}
                    </div>
                    <div class="alert alert-info">
                        <small>Last Backup: ${dbStatus.last_backup}<br>
                        Database Size: ${dbStatus.size}</small>
                    </div>
                </div>
            `;
        } else {
            resultDiv.innerHTML = `<div class="danger-card">Database स्थिति प्राप्त गर्न सकिएन</div>`;
        }
    } catch (error) {
        resultDiv.innerHTML = `<div class="danger-card">जडान समस्या: ${error.message}</div>`;
    }
}

async function clearCache() {
    if (!confirm('के तपाईं cache clear गर्न चाहनुहुन्छ?')) {
        return;
    }
    
    const resultDiv = document.getElementById('adminResult');
    
    try {
        const response = await fetch(`${API_BASE_URL}/admin/clear-cache`, {
            method: 'POST'
        });
        const data = await response.json();
        
        if (data.status === 'success') {
            resultDiv.innerHTML = `
                <div class="success-card">
                    <strong>✅ Cache सफलतापूर्वक clear भयो!</strong><br>
                    <small>Cleared: ${data.cleared_items} items</small>
                </div>
            `;
        } else {
            resultDiv.innerHTML = `<div class="danger-card">Cache clear गर्न समस्या भयो</div>`;
        }
    } catch (error) {
        resultDiv.innerHTML = `<div class="danger-card">जडान समस्या: ${error.message}</div>`;
    }
}

async function resetSystem() {
    if (!confirm('के तपाईं system reset गर्न चाहनुहुन्छ? यो सबै data delete गर्नेछ!')) {
        return;
    }
    
    const resultDiv = document.getElementById('adminResult');
    
    try {
        const response = await fetch(`${API_BASE_URL}/admin/reset-system`, {
            method: 'POST'
        });
        const data = await response.json();
        
        if (data.status === 'success') {
            resultDiv.innerHTML = `
                <div class="alert-card">
                    <strong>⚠️ System reset हुँदै...</strong><br>
                    <small>कृपया केही समय पर्खनुहोस्</small>
                </div>
            `;
            
            // Reload page after 3 seconds
            setTimeout(() => {
                window.location.reload();
            }, 3000);
        } else {
            resultDiv.innerHTML = `<div class="danger-card">Reset गर्न समस्या भयो</div>`;
        }
    } catch (error) {
        resultDiv.innerHTML = `<div class="danger-card">जडान समस्या: ${error.message}</div>`;
    }
}

// ========================================
// ENHANCED CALENDAR FUNCTION
// ========================================

async function getCalendarAdvice() {
    const calendarResult = document.getElementById('calendarResult');
    
    if (!calendarResult) {
        console.error('Calendar result element not found');
        return;
    }
    
    calendarResult.innerHTML = '<div class="text-center"><i class="fas fa-spinner fa-spin"></i> Loading calendar...</div>';
    
    try {
        const response = await fetch(`${API_BASE_URL}/calendar/advice?language=${currentLanguage}&location=Nepal`);
        const data = await response.json();
        
        if (data.status === 'success') {
            calendarResult.innerHTML = `
                <div class="success-card">
                    <h6>📅 ${data.month_info.month} ${data.month_info.year}</h6>
                    <div class="mb-3">
                        <strong>मुख्य गतिविधिहरू:</strong>
                        <ul class="mt-2">
                            ${data.activities.map(activity => `
                                <li><strong>${activity.activity}:</strong> ${activity.description}</li>
                            `).join('')}
                        </ul>
                    </div>
                    <div class="alert alert-warning">
                        <strong>⚠️ AI Risk Assessment:</strong><br>
                        ${data.risk_assessment.diseases.map(risk => `
                            <span class="badge bg-warning me-1">${risk.disease} (${risk.probability}%)</span>
                        `).join('')}
                    </div>
                    <div class="alert alert-info">
                        <strong>सुझावहरू:</strong><br>
                        ${data.recommendations.join('<br>')}
                    </div>
                </div>
            `;
        } else {
            calendarResult.innerHTML = `<div class="danger-card">Calendar डेटा लोड गर्न सकिएन: ${data.message}</div>`;
        }
    } catch (error) {
        calendarResult.innerHTML = `<div class="danger-card">जडान समस्या: ${error.message}</div>`;
    }
}

// Expose all new functions to global scope
window.showBottomMenu = showBottomMenu;
window.hideBottomMenu = hideBottomMenu;
window.registerFarmer = registerFarmer;
window.getCropLifecycle = getCropLifecycle;
window.sendWhatsApp = sendWhatsApp;
window.getWhatsAppStatus = getWhatsAppStatus;
window.sendSMS = sendSMS;
window.getDashboardStats = getDashboardStats;
window.getFarmAnalytics = getFarmAnalytics;
window.getSystemHealth = getSystemHealth;
window.exportData = exportData;
window.setLanguage = setLanguage;
window.translateContent = translateContent;
window.getSystemInfo = getSystemInfo;
window.getUserStats = getUserStats;
window.getAPIStatus = getAPIStatus;
window.getDBStatus = getDBStatus;
window.clearCache = clearCache;
window.resetSystem = resetSystem;
window.getCalendarAdvice = getCalendarAdvice;
