// Critical functions for button functionality - minimal version
console.log('Loading essential functions...');

// Define basic variables
let currentLanguage = 'nepali';
let currentSection = 'home';
const API_BASE_URL = 'http://127.0.0.1:5000/api';

// Core showSection function
function showSection(section) {
    console.log('=== showSection called ===');
    console.log('Section requested:', section);
    
    currentSection = section;
    
    // Hide all sections
    const allSections = document.querySelectorAll('.section');
    console.log('Found sections:', allSections.length);
    
    allSections.forEach(sec => {
        sec.classList.add('hidden');
        sec.classList.remove('active');
    });
    
    // Show selected section
    const targetSectionId = section + 'Section';
    const targetSection = document.getElementById(targetSectionId);
    console.log('Looking for section:', targetSectionId);
    console.log('Found section:', targetSection);
    
    if (targetSection) {
        targetSection.classList.remove('hidden');
        targetSection.classList.add('active');
        console.log('Section shown successfully:', section);
        
        // Load content for specific sections
        if (section === 'calendar') {
            console.log('Loading calendar content...');
            loadFarmingCalendar();
        } else if (section === 'weather') {
            console.log('Loading weather content...');
            loadDetailedWeather();
        }
    } else {
        console.error('Section not found:', targetSectionId);
    }
}

// Weather mini function
function showWeather() {
    console.log('showWeather called');
    showSection('weather');
}

// Language toggle function
function toggleLanguage() {
    console.log('toggleLanguage called');
    currentLanguage = currentLanguage === 'english' ? 'nepali' : 'english';
    console.log('Language changed to:', currentLanguage);
    updateMobileUILanguage();
}

// Calendar loading function
function loadFarmingCalendar() {
    console.log('=== loadFarmingCalendar called ===');
    
    const calendarContainer = document.getElementById('calendarResult');
    if (!calendarContainer) {
        console.error('Calendar container not found!');
        return;
    }
    
    calendarContainer.innerHTML = '<div class="loading">📅 Loading dynamic calendar data...</div>';
    
    fetch(`${API_BASE_URL}/calendar/current?language=${currentLanguage}`)
        .then(response => response.json())
        .then(data => {
            console.log('Calendar data received:', data);
            displayCalendarData(data);
        })
        .catch(error => {
            console.error('Calendar error:', error);
            calendarContainer.innerHTML = '<div class="alert alert-danger">Error loading calendar</div>';
        });
}

// Weather loading function
function loadDetailedWeather() {
    console.log('=== loadDetailedWeather called ===');
    
    const weatherSection = document.getElementById('weatherSection');
    if (!weatherSection) {
        console.error('Weather section not found!');
        return;
    }
    
    // Create weather containers if they don't exist
    if (!document.getElementById('current-weather-display')) {
        const div = document.createElement('div');
        div.id = 'current-weather-display';
        weatherSection.appendChild(div);
    }
    
    if (!document.getElementById('gandaki-weather-display')) {
        const div = document.createElement('div');
        div.id = 'gandaki-weather-display';
        weatherSection.appendChild(div);
    }
    
    // Load weather data
    Promise.all([
        fetch(`${API_BASE_URL}/weather/current?language=${currentLanguage}`),
        fetch(`${API_BASE_URL}/weather/gandaki?language=${currentLanguage}`)
    ])
    .then(async responses => {
        const [currentResponse, gandakiResponse] = responses;
        const currentData = await currentResponse.json();
        const gandakiData = await gandakiResponse.json();
        
        console.log('Weather data received:', { currentData, gandakiData });
        displayWeatherData(currentData, gandakiData);
    })
    .catch(error => {
        console.error('Weather error:', error);
        const weatherDisplay = document.getElementById('current-weather-display');
        if (weatherDisplay) {
            weatherDisplay.innerHTML = '<div class="alert alert-danger">Error loading weather</div>';
        }
    });
}

// Display calendar data
function displayCalendarData(data) {
    const calendarContainer = document.getElementById('calendarResult');
    if (!calendarContainer) return;
    
    let html = `
        <div class="calendar-card">
            <h4>📅 ${data.month?.english_name || 'Current Month'}</h4>
            <p><strong>Dynamic Calendar System</strong></p>
            <div class="alert alert-info">
                <strong>Total Crops:</strong> ${data.total_crops || 0}<br>
                <strong>High Priority:</strong> ${data.high_priority_crops || 0}<br>
                <strong>Last Updated:</strong> ${data.last_updated || 'Unknown'}
            </div>
        </div>
    `;
    
    calendarContainer.innerHTML = html;
}

// Display weather data
function displayWeatherData(currentData, gandakiData) {
    const currentWeatherDisplay = document.getElementById('current-weather-display');
    const gandakiWeatherDisplay = document.getElementById('gandaki-weather-display');
    
    if (currentWeatherDisplay) {
        currentWeatherDisplay.innerHTML = `
            <div class="weather-card">
                <h5>🌤️ Current Weather</h5>
                <p><strong>Location:</strong> ${currentData.location || 'Unknown'}</p>
                <p><strong>Temperature:</strong> ${currentData.temperature || 'N/A'}°C</p>
                <p><strong>Humidity:</strong> ${currentData.humidity || 'N/A'}%</p>
                <p><strong>Description:</strong> ${currentData.description || 'N/A'}</p>
                <p><strong>Last Updated:</strong> ${currentData.last_updated || 'Unknown'}</p>
            </div>
        `;
    }
    
    if (gandakiWeatherDisplay && gandakiData.cities) {
        let html = '<div class="gandaki-weather"><h5>🏔️ Gandaki Province Weather</h5>';
        
        Object.entries(gandakiData.cities).forEach(([city, data]) => {
            if (data && data.name) {
                html += `
                    <div class="city-weather">
                        <h6>${data.name}</h6>
                        <p>Temperature: ${data.temperature || 'N/A'}°C</p>
                        <p>Humidity: ${data.humidity || 'N/A'}%</p>
                    </div>
                `;
            }
        });
        
        html += '</div>';
        gandakiWeatherDisplay.innerHTML = html;
    }
}

// Basic UI language update
function updateMobileUILanguage() {
    console.log('Updating UI language to:', currentLanguage);
    // Basic language update - can be enhanced later
    const currentLangSpan = document.getElementById('currentLang');
    if (currentLangSpan) {
        currentLangSpan.textContent = currentLanguage === 'english' ? 'English' : 'नेपाली';
    }
}

// Picture taking function
function takePicture() {
    console.log('takePicture called');
    const fileInput = document.getElementById('mobileImageInput');
    if (fileInput) {
        fileInput.setAttribute('capture', 'environment');
        fileInput.click();
    }
}

// Mobile diagnosis function
function diagnoseMobile() {
    console.log('diagnoseMobile called');
    const fileInput = document.getElementById('mobileImageInput');
    const cropSelect = document.getElementById('cropSelect');
    const symptomInput = document.getElementById('symptomInput');
    
    if (fileInput && fileInput.files && fileInput.files[0]) {
        handleImageUpload(fileInput.files[0], cropSelect.value, symptomInput.value);
    } else {
        alert('Please select an image first');
    }
}

// Diagnose without photo function
function diagnoseWithoutPhoto() {
    console.log('diagnoseWithoutPhoto called');
    const cropSelect = document.getElementById('cropSelect');
    const symptomInput = document.getElementById('symptomInput');
    
    if (!symptomInput.value.trim()) {
        alert('कृपया लक्षणहरू लेख्नुहोस् (Please describe symptoms)');
        return;
    }
    
    handleSymptomDiagnosis(cropSelect.value, symptomInput.value);
}

// Image upload handler
function handleImageUpload(file, cropType, symptoms) {
    console.log('handleImageUpload called with:', { file, cropType, symptoms });
    
    const resultsDiv = document.getElementById('diagnosisResultMobile');
    if (resultsDiv) {
        resultsDiv.innerHTML = '<div class="loading">🔍 Analyzing image...</div>';
        resultsDiv.classList.remove('hidden');
    }
    
    const formData = new FormData();
    formData.append('image', file);
    formData.append('language', currentLanguage);
    formData.append('crop_type', cropType);
    formData.append('symptoms', symptoms);
    
    fetch(`${API_BASE_URL}/diagnose`, {
        method: 'POST',
        body: formData
    })
    .then(response => response.json())
    .then(data => {
        console.log('Diagnosis result:', data);
        displayDiagnosisResult(data);
    })
    .catch(error => {
        console.error('Diagnosis error:', error);
        if (resultsDiv) {
            resultsDiv.innerHTML = '<div class="alert alert-danger">Error analyzing image</div>';
        }
    });
}

// Symptom diagnosis handler
function handleSymptomDiagnosis(cropType, symptoms) {
    console.log('handleSymptomDiagnosis called with:', { cropType, symptoms });
    
    const resultsDiv = document.getElementById('diagnosisResultMobile');
    if (resultsDiv) {
        resultsDiv.innerHTML = '<div class="loading">🔍 Analyzing symptoms...</div>';
        resultsDiv.classList.remove('hidden');
    }
    
    const formData = new FormData();
    formData.append('language', currentLanguage);
    formData.append('crop_type', cropType);
    formData.append('symptoms', symptoms);
    formData.append('symptom_only', 'true');
    
    fetch(`${API_BASE_URL}/diagnose`, {
        method: 'POST',
        body: formData
    })
    .then(response => response.json())
    .then(data => {
        console.log('Symptom diagnosis result:', data);
        displayDiagnosisResult(data);
    })
    .catch(error => {
        console.error('Symptom diagnosis error:', error);
        if (resultsDiv) {
            resultsDiv.innerHTML = '<div class="alert alert-danger">Error analyzing symptoms</div>';
        }
    });
}

// Display diagnosis result
function displayDiagnosisResult(data) {
    const resultsDiv = document.getElementById('diagnosisResultMobile');
    if (!resultsDiv) return;
    
    if (data.error) {
        resultsDiv.innerHTML = `<div class="alert alert-danger">${data.error}</div>`;
        return;
    }
    
    const isHealthy = data.is_healthy || (data.disease === 'healthy');
    const statusClass = isHealthy ? 'healthy' : 'disease';
    
    // Get disease name from the correct field
    const diseaseName = data.disease || data.predicted_class || 'Unknown';
    
    // Disease name translations
    const diseaseTranslations = {
        'brown_spot': 'खैरो दाग (Brown Spot)',
        'blast': 'ब्लास्ट रोग (Blast Disease)',
        'bacterial_leaf_blight': 'ब्याक्टेरियल पात झुलाउने (Bacterial Leaf Blight)',
        'healthy': 'स्वस्थ',
        'leaf_scald': 'पात जलाउने रोग (Leaf Scald)',
        'narrow_brown_spot': 'साँघुरो खैरो दाग (Narrow Brown Spot)'
    };
    
    const displayName = diseaseTranslations[diseaseName] || diseaseName;
    
    let html = `
        <div class="diagnosis-result ${statusClass}">
            <h4>${isHealthy ? '✅ स्वस्थ बाली' : '⚠️ ' + displayName}</h4>
            <p><strong>विश्वसनीयता:</strong> ${Math.round(data.confidence * 100)}%</p>
            ${data.dynamic_mode ? '<span class="badge bg-success">🎯 Dynamic AI</span>' : ''}
            ${data.last_updated ? `<span class="badge bg-info">🕒 ${data.last_updated}</span>` : ''}
        </div>
    `;
    
    // Show treatment information
    if (data.treatment) {
        html += `
            <div class="treatment-info">
                <h5>💊 उपचार:</h5>
                <p>${data.treatment}</p>
            </div>
        `;
    }
    
    // Show prevention tips
    if (data.prevention_tips && data.prevention_tips.length > 0) {
        html += `
            <div class="prevention-info">
                <h5>🛡️ रोकथाम:</h5>
                <ul>
                    ${data.prevention_tips.map(tip => `<li>${tip}</li>`).join('')}
                </ul>
            </div>
        `;
    }
    
    // Show weather impact
    if (data.weather_impact) {
        html += `
            <div class="weather-impact">
                <h5>🌤️ मौसमको प्रभाव:</h5>
                <p>${data.weather_impact}</p>
            </div>
        `;
    }
    
    // Show additional recommendations
    if (data.additional_recommendations && data.additional_recommendations.length > 0) {
        html += `
            <div class="recommendations">
                <h5>💡 अतिरिक्त सुझाव:</h5>
                <ul>
                    ${data.additional_recommendations.map(rec => `<li>${rec}</li>`).join('')}
                </ul>
            </div>
        `;
    }
    
    // Show medication information
    if (data.medications && data.medications.required) {
        html += `
            <div class="medication-info">
                <h5>💊 औषधि सिफारिस:</h5>
                <p class="urgency-message">${data.medications.urgency}</p>
                
                ${data.medications.chemical_medications && data.medications.chemical_medications.length > 0 ? `
                    <div class="chemical-medications">
                        <h6>🧪 रासायनिक औषधि:</h6>
                        ${data.medications.chemical_medications.map(med => `
                            <div class="medication-item">
                                <strong>${med.name} (${med.nepali_name})</strong>
                                <ul>
                                    <li><strong>मात्रा:</strong> ${med.dosage}</li>
                                    <li><strong>प्रयोग:</strong> ${med.usage_method}</li>
                                    <li><strong>आवृत्ति:</strong> ${med.frequency}</li>
                                    <li><strong>सुरक्षा अवधि:</strong> ${med.safety_period}</li>
                                    <li><strong>ब्रान्ड नाम:</strong> ${med.brand_names.join(', ')}</li>
                                    <li><strong>मूल्य:</strong> ${med.price_range}</li>
                                </ul>
                            </div>
                        `).join('')}
                    </div>
                ` : ''}
                
                ${data.medications.organic_alternatives && data.medications.organic_alternatives.length > 0 ? `
                    <div class="organic-alternatives">
                        <h6>🌿 जैविक विकल्प:</h6>
                        ${data.medications.organic_alternatives.map(med => `
                            <div class="medication-item">
                                <strong>${med.name} (${med.nepali_name})</strong>
                                <ul>
                                    <li><strong>मात्रा:</strong> ${med.dosage}</li>
                                    <li><strong>प्रयोग:</strong> ${med.usage_method}</li>
                                    <li><strong>आवृत्ति:</strong> ${med.frequency}</li>
                                    <li><strong>सुरक्षा अवधि:</strong> ${med.safety_period}</li>
                                    <li><strong>मूल्य:</strong> ${med.price_range}</li>
                                    ${med.preparation ? `<li><strong>तयारी:</strong> ${med.preparation}</li>` : ''}
                                </ul>
                            </div>
                        `).join('')}
                    </div>
                ` : ''}
                
                <div class="general-instructions">
                    <h6>⚠️ सामान्य निर्देशन:</h6>
                    <ul>
                        ${data.medications.general_instructions.map(instruction => `<li>${instruction}</li>`).join('')}
                    </ul>
                </div>
            </div>
        `;
    }
    
    // Show severity and urgency
    if (data.severity || data.urgency) {
        html += `
            <div class="severity-info">
                ${data.severity ? `<span class="badge bg-warning">गम्भीरता: ${data.severity}</span>` : ''}
                ${data.urgency ? `<span class="badge bg-danger">तत्कालता: ${data.urgency}</span>` : ''}
            </div>
        `;
    }
    
    resultsDiv.innerHTML = html;
}

// Weather mobile function
function getWeatherMobile() {
    console.log('getWeatherMobile called');
    const weatherSection = document.getElementById('weatherSection');
    if (weatherSection) {
        weatherSection.innerHTML = '<div class="loading">🌤️ Loading weather data...</div>';
    }
    
    // Load detailed weather
    loadDetailedWeather();
}

// Enable notifications function
function enableNotifications() {
    console.log('enableNotifications called');
    
    if ('Notification' in window) {
        if (Notification.permission === 'granted') {
            showNotification('सूचना सक्रिय', 'AgriSathi notifications are enabled!');
        } else if (Notification.permission !== 'denied') {
            Notification.requestPermission().then(permission => {
                if (permission === 'granted') {
                    showNotification('सूचना सक्रिय', 'AgriSathi notifications are now enabled!');
                }
            });
        }
    } else {
        alert('Your browser does not support notifications');
    }
}

// Show notification helper
function showNotification(title, message) {
    if (Notification.permission === 'granted') {
        new Notification(title, {
            body: message,
            icon: '/static/icon-192.png'
        });
    }
}

// Update profile function
function updateProfile() {
    console.log('updateProfile called');
    
    const nameInput = document.getElementById('farmerName');
    const locationInput = document.getElementById('farmerLocation');
    const phoneInput = document.getElementById('farmerPhone');
    const cultureInput = document.getElementById('farmerCulture');
    
    if (!nameInput || !locationInput) {
        alert('कृपया सबै जानकारी भर्नुहोस् (Please fill all information)');
        return;
    }
    
    const profileData = {
        name: nameInput.value,
        location: locationInput.value,
        phone: phoneInput ? phoneInput.value : '',
        culture: cultureInput ? cultureInput.value : 'general'
    };
    
    // Save to localStorage
    localStorage.setItem('agrisathi_profile', JSON.stringify(profileData));
    
    // Show success message
    alert('प्रोफाइल सफलतापूर्वक अपडेट भयो! (Profile updated successfully!)');
    
    console.log('Profile updated:', profileData);
}

// Load profile data
function loadProfileData() {
    const savedProfile = localStorage.getItem('agrisathi_profile');
    if (savedProfile) {
        const profileData = JSON.parse(savedProfile);
        
        const nameInput = document.getElementById('farmerName');
        const locationInput = document.getElementById('farmerLocation');
        const phoneInput = document.getElementById('farmerPhone');
        const cultureInput = document.getElementById('farmerCulture');
        
        if (nameInput) nameInput.value = profileData.name || '';
        if (locationInput) locationInput.value = profileData.location || '';
        if (phoneInput) phoneInput.value = profileData.phone || '';
        if (cultureInput) cultureInput.value = profileData.culture || 'general';
    }
}

// Initialize image preview functionality
function initializeImagePreview() {
    const fileInput = document.getElementById('mobileImageInput');
    const preview = document.getElementById('imagePreviewMobile');
    const previewImage = document.getElementById('previewImageMobile');
    
    if (fileInput && preview && previewImage) {
        fileInput.addEventListener('change', function(e) {
            const file = e.target.files[0];
            if (file) {
                const reader = new FileReader();
                reader.onload = function(e) {
                    previewImage.src = e.target.result;
                    preview.classList.remove('hidden');
                };
                reader.readAsDataURL(file);
            }
        });
    }
}

// Initialize on page load
function initializePage() {
    console.log('Initializing essential functions page...');
    initializeImagePreview();
    loadProfileData();
}

// Auto-initialize when DOM is ready
document.addEventListener('DOMContentLoaded', initializePage);

// Make functions globally available
window.showSection = showSection;
window.showWeather = showWeather;
window.toggleLanguage = toggleLanguage;
window.loadFarmingCalendar = loadFarmingCalendar;
window.loadDetailedWeather = loadDetailedWeather;
window.takePicture = takePicture;
window.updateMobileUILanguage = updateMobileUILanguage;
window.diagnoseMobile = diagnoseMobile;
window.diagnoseWithoutPhoto = diagnoseWithoutPhoto;
window.handleImageUpload = handleImageUpload;
window.handleSymptomDiagnosis = handleSymptomDiagnosis;
window.getWeatherMobile = getWeatherMobile;
window.enableNotifications = enableNotifications;
window.updateProfile = updateProfile;
window.loadProfileData = loadProfileData;

console.log('Essential functions loaded and registered globally');
