// AgriSathi Frontend JavaScript
const API_BASE_URL = 'http://localhost:5000/api';
let currentLanguage = 'nepali';

// Language translations
const translations = {
    nepali: {
        welcome: 'AgriSathi मा स्वागत छ',
        subtitle: 'तपाईंको खेती साथी - आधुनिक प्रविधि र पारम्परिक ज्ञानको मेल',
        home: 'घर',
        diagnose: 'रोग पहिचान',
        calendar: 'पञ्चाङ्ग',
        weather: 'मौसम',
        register: 'दर्ता'
    },
    gurung: {
        welcome: 'AgriSathi मा स्वागत',
        subtitle: 'खेती साथी - आधुनिक र पुरानो ज्ञान',
        home: 'घर',
        diagnose: 'रोग',
        calendar: 'समय',
        weather: 'मौसम',
        register: 'नाम'
    },
    magar: {
        welcome: 'AgriSathi स्वागत',
        subtitle: 'खेती मित्र - नयाँ र पुरानो ज्ञान',
        home: 'घर',
        diagnose: 'रोग',
        calendar: 'समय',
        weather: 'मौसम',
        register: 'दर्ता'
    }
};

// Initialize app
document.addEventListener('DOMContentLoaded', function() {
    setupEventListeners();
    loadInitialData();
});

function setupEventListeners() {
    // Image upload handling
    const imageInput = document.getElementById('imageInput');
    const uploadArea = document.getElementById('uploadArea');
    
    imageInput.addEventListener('change', handleImageSelect);
    
    // Drag and drop functionality
    uploadArea.addEventListener('dragover', handleDragOver);
    uploadArea.addEventListener('dragleave', handleDragLeave);
    uploadArea.addEventListener('drop', handleDrop);
    
    // Form submissions
    document.getElementById('farmerForm').addEventListener('submit', handleFarmerRegistration);
    
    // Smooth scrolling for navigation
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener('click', function (e) {
            e.preventDefault();
            const target = document.querySelector(this.getAttribute('href'));
            if (target) {
                target.scrollIntoView({
                    behavior: 'smooth'
                });
            }
        });
    });
}

function loadInitialData() {
    // Load default calendar advice
    getCalendarAdvice();
    
    // Load default weather data
    getWeatherAlerts();
}

// Language switching
function changeLanguage() {
    const selector = document.getElementById('languageSelector');
    currentLanguage = selector.value;
    updateUILanguage();
}

function updateUILanguage() {
    const t = translations[currentLanguage];
    if (!t) return;
    
    // Update navigation and other text elements
    // This is a simplified version - in production, you'd have more comprehensive translation
    document.querySelector('.hero-section h1').textContent = `🌾 ${t.welcome}`;
    document.querySelector('.hero-section p').textContent = t.subtitle;
}

// Image handling
function handleImageSelect(event) {
    const file = event.target.files[0];
    if (file) {
        displayImagePreview(file);
    }
}

function handleDragOver(event) {
    event.preventDefault();
    event.currentTarget.classList.add('dragover');
}

function handleDragLeave(event) {
    event.currentTarget.classList.remove('dragover');
}

function handleDrop(event) {
    event.preventDefault();
    event.currentTarget.classList.remove('dragover');
    
    const files = event.dataTransfer.files;
    if (files.length > 0) {
        const file = files[0];
        if (file.type.startsWith('image/')) {
            document.getElementById('imageInput').files = files;
            displayImagePreview(file);
        }
    }
}

function displayImagePreview(file) {
    const reader = new FileReader();
    reader.onload = function(e) {
        document.getElementById('previewImg').src = e.target.result;
        document.getElementById('imagePreview').classList.remove('hidden');
    };
    reader.readAsDataURL(file);
}

// Disease diagnosis
async function diagnoseCrop() {
    const fileInput = document.getElementById('imageInput');
    const file = fileInput.files[0];
    
    if (!file) {
        alert('कृपया पहिले फोटो छान्नुहोस्');
        return;
    }
    
    // Show loading
    document.getElementById('loading').style.display = 'block';
    document.getElementById('diagnosisResult').classList.add('hidden');
    
    try {
        const formData = new FormData();
        formData.append('image', file);
        formData.append('language', currentLanguage);
        
        const response = await fetch(`${API_BASE_URL}/diagnose`, {
            method: 'POST',
            body: formData
        });
        
        const result = await response.json();
        displayDiagnosisResult(result);
        
    } catch (error) {
        console.error('Error:', error);
        displayError('रोग पहिचान गर्न सकिएन। कृपया फेरि प्रयास गर्नुहोस्।');
    } finally {
        document.getElementById('loading').style.display = 'none';
    }
}

function displayDiagnosisResult(result) {
    const resultDiv = document.getElementById('diagnosisResult');
    
    if (result.success) {
        const isHealthy = result.is_healthy;
        const cardClass = isHealthy ? 'healthy-info' : 'disease-info';
        const icon = isHealthy ? '✅' : '⚠️';
        
        let html = `
            <div class="result-card">
                <div class="${cardClass}">
                    <h4>${icon} ${result.info.name}</h4>
                    <p><strong>लक्षणहरू:</strong> ${result.info.symptoms}</p>
                    <p><strong>उपचार:</strong> ${result.info.treatment}</p>
                    <p><strong>रोकथाम:</strong> ${result.info.prevention}</p>
                    <p><strong>विश्वसनीयता:</strong> ${(result.confidence * 100).toFixed(1)}%</p>
                </div>
                
                <div class="mt-3">
                    <h5>🔧 सुझावहरू:</h5>
                    <ul>`;
        
        result.recommendations.forEach(rec => {
            html += `<li>${rec}</li>`;
        });
        
        html += `</ul></div>`;
        
        if (result.demo_mode) {
            html += `<div class="alert alert-info mt-3">
                <i class="fas fa-info-circle"></i> यो डेमो मोडमा छ। वास्तविक AI मोडेल प्रयोगको लागि कृपया पूर्ण संस्करण प्रयोग गर्नुहोस्।
            </div>`;
        }
        
        html += `</div>`;
        resultDiv.innerHTML = html;
    } else {
        displayError(result.message || 'रोग पहिचान गर्न सकिएन');
    }
    
    resultDiv.classList.remove('hidden');
}

// Calendar advice
async function getCalendarAdvice() {
    try {
        // Get current month AI-enhanced calendar data
        const response = await fetch(`${API_BASE_URL}/calendar/current?language=${currentLanguage}`);
        const result = await response.json();
        displayEnhancedCalendarResult(result);
    } catch (error) {
        console.error('Error:', error);
        displayError('पञ्चाङ्ग जानकारी प्राप्त गर्न सकिएन');
    }
}

function displayEnhancedCalendarResult(result) {
    const resultDiv = document.getElementById('calendarResult');
    
    let html = `
        <div class="calendar-card">
            <h4>📅 ${result.month} (${result.english_name})</h4>
            <p><strong>AI-Enhanced Crop Calendar</strong></p>
        </div>
    `;
    
    // Display AI-supported crops with detailed information
    const aiCrops = ['धान', 'मकै', 'आलु', 'गोलभेंडा', 'गहुँ'];
    
    html += `<div class="ai-crops-section">`;
    html += `<h5>🤖 AI-Supported Crops:</h5>`;
    
    aiCrops.forEach(crop => {
        if (result.activities[crop] && typeof result.activities[crop] === 'object') {
            const cropData = result.activities[crop];
            const riskColor = getRiskColor(cropData.ai_disease_risk);
            
            html += `
                <div class="crop-card mb-3 p-3 border rounded">
                    <div class="crop-header">
                        <h6>🌱 ${crop}</h6>
                        <span class="risk-badge ${riskColor}">${cropData.ai_disease_risk} जोखिम</span>
                    </div>
                    <div class="crop-details mt-2">
                        <p><strong>📋 गतिविधि:</strong> ${cropData.activity}</p>
                        <p><strong>💡 सुझाव:</strong> ${cropData.care_tips}</p>
                        <p><strong>� रोग निगरानी:</strong> ${cropData.disease_watch}</p>
                    </div>
                </div>
            `;
        }
    });
    
    html += `</div>`;
    
    // Display other crops
    const otherCrops = Object.keys(result.activities).filter(crop => 
        !aiCrops.includes(crop) && typeof result.activities[crop] === 'string'
    );
    
    if (otherCrops.length > 0) {
        html += `
            <div class="other-crops-section mt-3">
                <h5>📋 अन्य बालीहरू:</h5>
                <ul>`;
        
        otherCrops.forEach(crop => {
            html += `<li><strong>${crop}:</strong> ${result.activities[crop]}</li>`;
        });
        
        html += `</ul></div>`;
    }
    
    resultDiv.innerHTML = html;
}

function getRiskColor(riskLevel) {
    switch(riskLevel) {
        case 'कम': return 'risk-low';
        case 'मध्यम': return 'risk-medium';
        case 'उच्च': return 'risk-high';
        default: return 'risk-low';
    }
}

// Weather alerts
async function getWeatherAlerts() {
    const location = document.getElementById('locationSelect').value;
    
    try {
        const response = await fetch(`${API_BASE_URL}/weather/alerts?location=${location}&language=${currentLanguage}`);
        const result = await response.json();
        displayWeatherResult(result);
    } catch (error) {
        console.error('Error:', error);
        displayError('मौसम जानकारी प्राप्त गर्न सकिएन');
    }
}

function displayWeatherResult(result) {
    const resultDiv = document.getElementById('weatherResult');
    
    let html = `
        <div class="weather-card">
            <h4>🌤️ ${result.location} को मौसम</h4>
            <div class="row">
                <div class="col-6">
                    <p><strong>तापक्रम:</strong> ${result.current_weather.temperature}°C</p>
                    <p><strong>आर्द्रता:</strong> ${result.current_weather.humidity}%</p>
                </div>
                <div class="col-6">
                    <p><strong>अवस्था:</strong> ${result.current_weather.description}</p>
                </div>
            </div>
        </div>
    `;
    
    // Weather analysis
    if (result.analysis && result.analysis.alerts.length > 0) {
        html += `
            <div class="alert alert-warning mt-3">
                <h5>⚠️ चेतावनीहरू:</h5>
                <ul>`;
        result.analysis.alerts.forEach(alert => {
            html += `<li>${alert}</li>`;
        });
        html += `</ul></div>`;
    }
    
    if (result.analysis && result.analysis.recommendations.length > 0) {
        html += `
            <div class="alert alert-info mt-3">
                <h5>💡 सुझावहरू:</h5>
                <ul>`;
        result.analysis.recommendations.forEach(rec => {
            html += `<li>${rec}</li>`;
        });
        html += `</ul></div>`;
    }
    
    // 3-day forecast
    if (result.forecast && result.forecast.length > 0) {
        html += `
            <div class="mt-3">
                <h5>📅 तीन दिनको पूर्वानुमान:</h5>
                <div class="row">`;
        
        result.forecast.slice(0, 3).forEach(day => {
            html += `
                <div class="col-4 text-center">
                    <div class="p-2 border rounded">
                        <strong>${day.date}</strong><br>
                        ${day.temp}°C<br>
                        <small>${day.description}</small><br>
                        <small>🌧️ ${day.rain_chance}%</small>
                    </div>
                </div>`;
        });
        
        html += `</div></div>`;
    }
    
    // Irrigation advice
    if (result.irrigation_advice) {
        html += `
            <div class="alert alert-success mt-3">
                <h5>💧 सिंचाइ सल्लाह:</h5>
                <p><strong>तुरुन्त:</strong> ${result.irrigation_advice.immediate}</p>
                <p><strong>अर्को ३ दिन:</strong> ${result.irrigation_advice.next_3_days}</p>
            </div>
        `;
    }
    
    if (result.demo_mode) {
        html += `<div class="alert alert-info mt-3">
            <i class="fas fa-info-circle"></i> यो डेमो डेटा हो। वास्तविक मौसम डेटाको लागि API key आवश्यक छ।
        </div>`;
    }
    
    resultDiv.innerHTML = html;
}

// Farmer registration
async function handleFarmerRegistration(event) {
    event.preventDefault();
    
    // Get form data
    const formData = {
        name: document.getElementById('farmerName').value,
        phone: document.getElementById('farmerPhone').value,
        location: document.getElementById('farmerLocation').value,
        culture: document.getElementById('farmerCulture').value,
        language: document.getElementById('farmerLanguage').value,
        crops: getSelectedCrops()
    };
    
    // Validate required fields
    if (!formData.name || !formData.phone) {
        displayError('कृपया सबै आवश्यक जानकारी भर्नुहोस्', 'registrationResult');
        return;
    }
    
    // Show loading state
    displayLoading('दर्ता गर्दै...', 'registrationResult');
    
    try {
        const response = await fetch(`${API_BASE_URL}/farmers/register`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(formData)
        });
        
        const result = await response.json();
        
        if (response.ok && result.success) {
            displaySuccess(`किसान सफलतापूर्वक दर्ता भयो! 🎉\\nकिसान ID: ${result.farmer_id}`, 'registrationResult');
            document.getElementById('farmerForm').reset();
        } else {
            let errorMessage = result.error || 'दर्ता गर्न सकिएन';
            if (response.status === 409) {
                errorMessage = 'यो फोन नम्बर पहिले नै दर्ता छ।';
            }
            displayError(errorMessage, 'registrationResult');
        }
        
    } catch (error) {
        console.error('Registration error:', error);
        displayError('दर्ता गर्न सकिएन। कृपया फेरि प्रयास गर्नुहोस्।', 'registrationResult');
    }
}

function getSelectedCrops() {
    const crops = [];
    const checkboxes = document.querySelectorAll('input[type="checkbox"]:checked');
    checkboxes.forEach(cb => crops.push(cb.value));
    return crops;
}

// Utility functions
function displayError(message, containerId = 'diagnosisResult') {
    const container = document.getElementById(containerId);
    container.innerHTML = `
        <div class="alert alert-danger">
            <i class="fas fa-exclamation-triangle"></i> ${message}
        </div>
    `;
    container.classList.remove('hidden');
}

function displaySuccess(message, containerId) {
    const container = document.getElementById(containerId);
    container.innerHTML = `
        <div class="alert alert-success">
            <i class="fas fa-check-circle"></i> ${message}
        </div>
    `;
    container.classList.remove('hidden');
}

function displayLoading(message, containerId) {
    const container = document.getElementById(containerId);
    container.innerHTML = `
        <div class="alert alert-info">
            <i class="fas fa-spinner fa-spin"></i> ${message}
        </div>
    `;
    container.classList.remove('hidden');
}

// SMS Alert functionality (for future enhancement)
async function sendSMSAlert(phoneNumber, message) {
    try {
        const response = await fetch(`${API_BASE_URL}/sms/send-alert`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                phone: phoneNumber,
                message: message,
                language: currentLanguage
            })
        });
        
        const result = await response.json();
        return result;
    } catch (error) {
        console.error('SMS Error:', error);
        return { success: false, error: 'SMS पठाउन सकिएन' };
    }
}

// Voice call functionality (for future enhancement)
function requestVoiceCall() {
    // This would integrate with Twilio for voice calls
    alert('आवाजको सुविधा छिट्टै आउँदै छ! 📞');
}

// Offline detection
window.addEventListener('online', function() {
    console.log('Online mode activated');
    document.body.classList.remove('offline-mode');
});

window.addEventListener('offline', function() {
    console.log('Offline mode activated');
    document.body.classList.add('offline-mode');
    alert('इन्टरनेट जडान छैन। केही सुविधाहरू काम नगर्न सक्छन्।');
});

// Geolocation for automatic location detection
function detectLocation() {
    if (navigator.geolocation) {
        navigator.geolocation.getCurrentPosition(function(position) {
            const lat = position.coords.latitude;
            const lon = position.coords.longitude;
            
            // In a real app, you'd convert coordinates to location name
            console.log(`Location detected: ${lat}, ${lon}`);
            
            // Update location selector based on coordinates
            // This is a simplified example
            if (lat > 27.5 && lat < 28.0) {
                document.getElementById('locationSelect').value = 'Kathmandu';
            }
        });
    }
}

// Initialize location detection on page load
detectLocation();
