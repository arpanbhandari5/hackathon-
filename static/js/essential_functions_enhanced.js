// Enhanced essential functions for RESTful API integration
// AgriSathi - Your Farming Companion

console.log('Loading enhanced essential functions...');

// Define enhanced variables
let currentLanguage = 'nepali';
let currentSection = 'home';
const API_BASE_URL = 'http://localhost:5000/api';

// Enhanced core functions
function showSection(section) {
    console.log('=== showSection called ===');
    console.log('Section requested:', section);
    
    currentSection = section;
    
    // Hide all sections
    const allSections = document.querySelectorAll('.section');
    allSections.forEach(sec => {
        sec.classList.add('hidden');
        sec.classList.remove('active');
    });
    
    // Show selected section
    const targetSectionId = section + 'Section';
    const targetSection = document.getElementById(targetSectionId);
    
    if (targetSection) {
        targetSection.classList.remove('hidden');
        targetSection.classList.add('active');
        
        // Load content for specific sections
        if (section === 'calendar') {
            loadEnhancedCalendar();
        } else if (section === 'weather') {
            loadEnhancedWeather();
        } else if (section === 'camera') {
            initializeCameraSection();
        }
    }
}

// Enhanced image upload with progress tracking
async function uploadImage() {
    const fileInput = document.getElementById('imageInput');
    const file = fileInput.files[0];
    
    if (!file) {
        showAlert('कृपया फोटो छान्नुहोस् - Please select a photo', 'warning');
        return;
    }
    
    // Show loading state
    showLoading('फोटो अपलोड गर्दै... - Uploading image...');
    
    try {
        const formData = new FormData();
        formData.append('image', file);
        formData.append('crop', document.getElementById('cropSelect')?.value || 'rice');
        formData.append('language', currentLanguage);
        
        // Add progress tracking
        const xhr = new XMLHttpRequest();
        
        xhr.upload.addEventListener('progress', (e) => {
            if (e.lengthComputable) {
                const percentComplete = (e.loaded / e.total) * 100;
                updateProgress(percentComplete);
            }
        });
        
        xhr.onload = function() {
            if (xhr.status === 200) {
                const result = JSON.parse(xhr.responseText);
                if (result.success) {
                    displayEnhancedDiagnosisResult(result.diagnosis);
                } else {
                    showAlert('निदान असफल - Diagnosis failed', 'danger');
                }
            } else {
                showAlert('सर्भर त्रुटि - Server error', 'danger');
            }
            hideLoading();
        };
        
        xhr.onerror = function() {
            showAlert('नेटवर्क त्रुटि - Network error', 'danger');
            hideLoading();
        };
        
        xhr.open('POST', `${API_BASE_URL}/diagnose`);
        xhr.send(formData);
        
    } catch (error) {
        console.error('Upload error:', error);
        showAlert('अपलोड असफल - Upload failed', 'danger');
        hideLoading();
    }
}

// Enhanced diagnosis result display with AI enhancements
function displayEnhancedDiagnosisResult(diagnosis) {
    const resultDiv = document.getElementById('diagnosisResult');
    
    if (!diagnosis) {
        resultDiv.innerHTML = '<div class="alert alert-danger">निदान डाटा उपलब्ध छैन</div>';
        return;
    }
    
    const diseaseText = diagnosis.disease === 'healthy' ? 
        'स्वस्थ बिरुवा - Healthy Plant' : 
        `रोग: ${diagnosis.disease} - Disease: ${diagnosis.disease}`;
    
    const confidenceColor = diagnosis.confidence > 0.8 ? 'success' : 
                           diagnosis.confidence > 0.6 ? 'warning' : 'danger';
    
    const severityColor = diagnosis.severity === 'mild' ? 'success' :
                         diagnosis.severity === 'moderate' ? 'warning' : 'danger';
    
    let resultHTML = `
        <div class="card border-0 shadow-sm">
            <div class="card-header bg-primary text-white">
                <h5 class="mb-0"><i class="fas fa-microscope"></i> निदान परिणाम - Diagnosis Result</h5>
            </div>
            <div class="card-body">
                <div class="row">
                    <div class="col-md-6">
                        <div class="mb-3">
                            <strong>रोग पहिचान:</strong>
                            <span class="badge bg-${diagnosis.disease === 'healthy' ? 'success' : 'warning'} ms-2">
                                ${diseaseText}
                            </span>
                        </div>
                        <div class="mb-3">
                            <strong>विश्वसनीयता - Confidence:</strong>
                            <div class="progress mt-2">
                                <div class="progress-bar bg-${confidenceColor}" 
                                     style="width: ${diagnosis.confidence * 100}%">
                                    ${(diagnosis.confidence * 100).toFixed(1)}%
                                </div>
                            </div>
                        </div>
                        <div class="mb-3">
                            <strong>गम्भीरता - Severity:</strong>
                            <span class="badge bg-${severityColor} ms-2">
                                ${diagnosis.severity}
                            </span>
                        </div>
                    </div>
                    <div class="col-md-6">
                        <div class="mb-3">
                            <strong>स्वास्थ्य स्थिति:</strong>
                            <span class="badge bg-${diagnosis.health_status === 'healthy' ? 'success' : 'warning'} ms-2">
                                ${diagnosis.health_status}
                            </span>
                        </div>
                        ${diagnosis.ai_enhanced ? `
                            <div class="mb-3">
                                <span class="badge bg-info">
                                    <i class="fas fa-robot"></i> AI Enhanced
                                </span>
                            </div>
                        ` : ''}
                        <div class="mb-3">
                            <small class="text-muted">
                                <i class="fas fa-clock"></i> ${new Date().toLocaleString()}
                            </small>
                        </div>
                    </div>
                </div>
                
                <!-- AI Enhancement Section -->
                ${diagnosis.ai_enhanced && diagnosis.enhancement ? `
                    <div class="mt-4">
                        <h6 class="text-primary"><i class="fas fa-brain"></i> AI Enhanced Analysis</h6>
                        <div class="row">
                            <div class="col-md-12">
                                <div class="alert alert-info">
                                    <strong>विस्तृत व्याख्या:</strong><br>
                                    ${diagnosis.enhancement.explanation}
                                </div>
                            </div>
                        </div>
                    </div>
                ` : ''}
                
                <!-- Medication Section -->
                ${diagnosis.medications && diagnosis.medications.length > 0 ? `
                    <div class="mt-4">
                        <h6 class="text-success"><i class="fas fa-pills"></i> सिफारिश गरिएका औषधिहरू - Recommended Medications</h6>
                        <div class="row">
                            ${diagnosis.medications.map(med => `
                                <div class="col-md-6 mb-3">
                                    <div class="card h-100">
                                        <div class="card-body">
                                            <h6 class="card-title">${med.name}</h6>
                                            <p class="card-text">
                                                <small class="text-muted">ब्रान्ड: ${med.brand}</small><br>
                                                <strong>मात्रा:</strong> ${med.dosage}<br>
                                                <strong>प्रयोग:</strong> ${med.usage}<br>
                                                <strong>मूल्य:</strong> NPR ${med.price}
                                            </p>
                                        </div>
                                    </div>
                                </div>
                            `).join('')}
                        </div>
                    </div>
                ` : ''}
                
                <!-- Treatment Section -->
                ${diagnosis.treatment ? `
                    <div class="mt-4">
                        <h6 class="text-warning"><i class="fas fa-prescription"></i> उपचार सुझाव - Treatment Suggestions</h6>
                        <div class="alert alert-warning">
                            ${diagnosis.treatment}
                        </div>
                    </div>
                ` : ''}
                
                <!-- Prevention Section -->
                ${diagnosis.ai_enhanced && diagnosis.enhancement && diagnosis.enhancement.prevention ? `
                    <div class="mt-4">
                        <h6 class="text-primary"><i class="fas fa-shield-alt"></i> बचाउने तरिकाहरू - Prevention Methods</h6>
                        <div class="alert alert-primary">
                            ${diagnosis.enhancement.prevention}
                        </div>
                    </div>
                ` : ''}
                
                <!-- Best Practices Section -->
                ${diagnosis.ai_enhanced && diagnosis.enhancement && diagnosis.enhancement.best_practices ? `
                    <div class="mt-4">
                        <h6 class="text-info"><i class="fas fa-lightbulb"></i> सर्वोत्तम अभ्यासहरू - Best Practices</h6>
                        <div class="alert alert-info">
                            ${diagnosis.enhancement.best_practices}
                        </div>
                    </div>
                ` : ''}
                
                <!-- Action Buttons -->
                <div class="mt-4 text-center">
                    <button class="btn btn-primary" onclick="getWeatherContext()">
                        <i class="fas fa-cloud-sun"></i> मौसम जाँच गर्नुहोस्
                    </button>
                    <button class="btn btn-success" onclick="shareResult()">
                        <i class="fas fa-share-alt"></i> साझा गर्नुहोस्
                    </button>
                    <button class="btn btn-info" onclick="saveResult()">
                        <i class="fas fa-save"></i> सेभ गर्नुहोस्
                    </button>
                </div>
            </div>
        </div>
    `;
    
    resultDiv.innerHTML = resultHTML;
    
    // Scroll to result
    resultDiv.scrollIntoView({ behavior: 'smooth' });
}

// Enhanced weather context
async function getWeatherContext() {
    try {
        showLoading('मौसम जानकारी ल्याउँदै... - Getting weather information...');
        
        const response = await fetch(`${API_BASE_URL}/weather/comprehensive?location=Kathmandu&language=${currentLanguage}`);
        const data = await response.json();
        
        if (data.success) {
            displayWeatherContext(data);
        } else {
            showAlert('मौसम जानकारी प्राप्त गर्न सकिएन', 'warning');
        }
    } catch (error) {
        console.error('Weather context error:', error);
        showAlert('मौसम सेवा उपलब्ध छैन', 'danger');
    } finally {
        hideLoading();
    }
}

// Display weather context
function displayWeatherContext(weatherData) {
    const modal = document.createElement('div');
    modal.innerHTML = `
        <div class="modal fade" id="weatherModal" tabindex="-1">
            <div class="modal-dialog modal-lg">
                <div class="modal-content">
                    <div class="modal-header bg-primary text-white">
                        <h5 class="modal-title">
                            <i class="fas fa-cloud-sun"></i> मौसम सन्दर्भ - Weather Context
                        </h5>
                        <button type="button" class="btn-close btn-close-white" data-bs-dismiss="modal"></button>
                    </div>
                    <div class="modal-body">
                        <div class="row">
                            <div class="col-md-6">
                                <h6>हालको मौसम:</h6>
                                <p><strong>तापमान:</strong> ${weatherData.current?.temperature || 'N/A'}°C</p>
                                <p><strong>आर्द्रता:</strong> ${weatherData.current?.humidity || 'N/A'}%</p>
                                <p><strong>विवरण:</strong> ${weatherData.current?.description || 'N/A'}</p>
                            </div>
                            <div class="col-md-6">
                                <h6>कृषि सल्लाह:</h6>
                                <div class="alert alert-info">
                                    ${weatherData.farming_advice?.recommendation || 'मौसम अनुसार उपयुक्त कृषि कार्य गर्नुहोस्।'}
                                </div>
                            </div>
                        </div>
                        
                        ${weatherData.alerts && weatherData.alerts.length > 0 ? `
                            <div class="mt-3">
                                <h6>चेतावनी:</h6>
                                ${weatherData.alerts.map(alert => `
                                    <div class="alert alert-warning">
                                        <strong>${alert.type || 'Alert'}:</strong> ${alert.message}
                                    </div>
                                `).join('')}
                            </div>
                        ` : ''}
                    </div>
                </div>
            </div>
        </div>
    `;
    
    document.body.appendChild(modal);
    const weatherModal = new bootstrap.Modal(document.getElementById('weatherModal'));
    weatherModal.show();
    
    // Clean up modal when closed
    document.getElementById('weatherModal').addEventListener('hidden.bs.modal', function() {
        document.body.removeChild(modal);
    });
}

// Enhanced calendar loading
async function loadEnhancedCalendar() {
    const calendarContainer = document.getElementById('calendarResult');
    if (!calendarContainer) {
        console.error('Calendar container not found!');
        return;
    }
    
    calendarContainer.innerHTML = '<div class="loading">📅 Loading enhanced calendar...</div>';
    
    try {
        const response = await fetch(`${API_BASE_URL}/calendar/enhanced?culture=gurung&crop=rice&language=${currentLanguage}`);
        const data = await response.json();
        
        if (data.success) {
            displayEnhancedCalendar(data.calendar);
        } else {
            calendarContainer.innerHTML = '<div class="alert alert-danger">Calendar data unavailable</div>';
        }
    } catch (error) {
        console.error('Calendar error:', error);
        calendarContainer.innerHTML = '<div class="alert alert-danger">Error loading calendar</div>';
    }
}

// Enhanced weather loading
async function loadEnhancedWeather() {
    const weatherSection = document.getElementById('weatherSection');
    if (!weatherSection) {
        console.error('Weather section not found!');
        return;
    }
    
    try {
        const response = await fetch(`${API_BASE_URL}/weather/comprehensive?location=Kathmandu&language=${currentLanguage}`);
        const data = await response.json();
        
        if (data.success) {
            displayEnhancedWeather(data);
        } else {
            weatherSection.innerHTML = '<div class="alert alert-danger">Weather data unavailable</div>';
        }
    } catch (error) {
        console.error('Weather error:', error);
        weatherSection.innerHTML = '<div class="alert alert-danger">Error loading weather</div>';
    }
}

// Display enhanced calendar
function displayEnhancedCalendar(calendar) {
    const calendarContainer = document.getElementById('calendarResult');
    
    let html = `
        <div class="card border-0 shadow-sm">
            <div class="card-header bg-success text-white">
                <h5 class="mb-0"><i class="fas fa-calendar-alt"></i> AI Enhanced Calendar</h5>
            </div>
            <div class="card-body">
                ${calendar.ai_enhanced ? `
                    <div class="alert alert-info">
                        <i class="fas fa-robot"></i> AI Enhanced recommendations based on current weather and conditions
                    </div>
                ` : ''}
                
                <div class="row">
                    <div class="col-md-6">
                        <h6>Current Month Activities:</h6>
                        <ul class="list-unstyled">
                            ${calendar.current_activities ? calendar.current_activities.map(activity => `
                                <li><i class="fas fa-check-circle text-success"></i> ${activity}</li>
                            `).join('') : '<li>No activities available</li>'}
                        </ul>
                    </div>
                    <div class="col-md-6">
                        <h6>Weather Recommendations:</h6>
                        <div class="alert alert-primary">
                            ${calendar.weather_advice || 'Follow standard seasonal practices.'}
                        </div>
                    </div>
                </div>
                
                ${calendar.ai_enhanced && calendar.ai_enhanced.enhancement ? `
                    <div class="mt-3">
                        <h6>AI Enhanced Advice:</h6>
                        <div class="alert alert-success">
                            ${calendar.ai_enhanced.enhancement}
                        </div>
                    </div>
                ` : ''}
            </div>
        </div>
    `;
    
    calendarContainer.innerHTML = html;
}

// Display enhanced weather
function displayEnhancedWeather(weather) {
    const weatherSection = document.getElementById('weatherSection');
    
    let html = `
        <div class="card border-0 shadow-sm">
            <div class="card-header bg-info text-white">
                <h5 class="mb-0"><i class="fas fa-cloud-sun"></i> Comprehensive Weather</h5>
            </div>
            <div class="card-body">
                <div class="row">
                    <div class="col-md-4">
                        <h6>Current Conditions:</h6>
                        <p><strong>Temperature:</strong> ${weather.current?.temperature || 'N/A'}°C</p>
                        <p><strong>Humidity:</strong> ${weather.current?.humidity || 'N/A'}%</p>
                        <p><strong>Conditions:</strong> ${weather.current?.description || 'N/A'}</p>
                    </div>
                    <div class="col-md-4">
                        <h6>Forecast:</h6>
                        ${weather.forecast ? weather.forecast.slice(0, 3).map(day => `
                            <p><strong>${day.day}:</strong> ${day.temperature}°C - ${day.description}</p>
                        `).join('') : '<p>No forecast available</p>'}
                    </div>
                    <div class="col-md-4">
                        <h6>Farming Advice:</h6>
                        <div class="alert alert-success">
                            ${weather.farming_advice?.recommendation || 'Continue regular farming activities.'}
                        </div>
                    </div>
                </div>
                
                ${weather.alerts && weather.alerts.length > 0 ? `
                    <div class="mt-3">
                        <h6>Active Alerts:</h6>
                        ${weather.alerts.map(alert => `
                            <div class="alert alert-warning">
                                <strong>${alert.type}:</strong> ${alert.message}
                            </div>
                        `).join('')}
                    </div>
                ` : ''}
            </div>
        </div>
    `;
    
    weatherSection.innerHTML = html;
}

// Enhanced symptom-based diagnosis
async function diagnoseBySymptoms() {
    const symptoms = getSelectedSymptoms();
    const crop = document.getElementById('cropSelect')?.value || 'rice';
    
    if (symptoms.length === 0) {
        showAlert('कृपया कम्तिमा एक लक्षण छान्नुहोस्', 'warning');
        return;
    }
    
    showLoading('लक्षणहरू विश्लेषण गर्दै... - Analyzing symptoms...');
    
    try {
        const formData = new FormData();
        formData.append('crop', crop);
        formData.append('language', currentLanguage);
        symptoms.forEach(symptom => {
            formData.append('symptoms', symptom);
        });
        
        const response = await fetch(`${API_BASE_URL}/diagnose`, {
            method: 'POST',
            body: formData
        });
        
        const data = await response.json();
        
        if (data.success) {
            displayEnhancedDiagnosisResult(data.diagnosis);
        } else {
            showAlert('निदान असफल - Diagnosis failed', 'danger');
        }
    } catch (error) {
        console.error('Symptom diagnosis error:', error);
        showAlert('निदान सेवा उपलब्ध छैन', 'danger');
    } finally {
        hideLoading();
    }
}

// Utility functions
function getSelectedSymptoms() {
    const checkboxes = document.querySelectorAll('input[name="symptoms"]:checked');
    return Array.from(checkboxes).map(cb => cb.value);
}

function showLoading(message) {
    const loadingDiv = document.getElementById('loadingIndicator') || createLoadingIndicator();
    loadingDiv.innerHTML = `
        <div class="text-center p-3">
            <div class="spinner-border text-primary" role="status">
                <span class="visually-hidden">Loading...</span>
            </div>
            <p class="mt-2 mb-0">${message}</p>
        </div>
    `;
    loadingDiv.style.display = 'block';
}

function hideLoading() {
    const loadingDiv = document.getElementById('loadingIndicator');
    if (loadingDiv) {
        loadingDiv.style.display = 'none';
    }
}

function createLoadingIndicator() {
    const loadingDiv = document.createElement('div');
    loadingDiv.id = 'loadingIndicator';
    loadingDiv.className = 'position-fixed top-50 start-50 translate-middle';
    loadingDiv.style.zIndex = '9999';
    loadingDiv.style.background = 'rgba(255, 255, 255, 0.9)';
    loadingDiv.style.padding = '20px';
    loadingDiv.style.borderRadius = '10px';
    loadingDiv.style.boxShadow = '0 5px 15px rgba(0, 0, 0, 0.2)';
    document.body.appendChild(loadingDiv);
    return loadingDiv;
}

function updateProgress(percent) {
    const progressBar = document.getElementById('uploadProgress');
    if (progressBar) {
        progressBar.style.width = `${percent}%`;
        progressBar.textContent = `${Math.round(percent)}%`;
    }
}

function showAlert(message, type = 'info') {
    const alertDiv = document.createElement('div');
    alertDiv.className = `alert alert-${type} alert-dismissible fade show position-fixed`;
    alertDiv.style.cssText = 'top: 20px; right: 20px; z-index: 9999; max-width: 400px;';
    alertDiv.innerHTML = `
        ${message}
        <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
    `;
    
    document.body.appendChild(alertDiv);
    
    // Auto-dismiss after 5 seconds
    setTimeout(() => {
        if (alertDiv.parentNode) {
            alertDiv.parentNode.removeChild(alertDiv);
        }
    }, 5000);
}

function shareResult() {
    if (navigator.share) {
        navigator.share({
            title: 'AgriSathi Disease Diagnosis',
            text: 'Check out my crop diagnosis result from AgriSathi',
            url: window.location.href
        });
    } else {
        const shareText = 'AgriSathi मा मेरो बालीको निदान परिणाम हेर्नुहोस्';
        navigator.clipboard.writeText(shareText);
        showAlert('लिङ्क कपी गरियो! - Link copied!', 'success');
    }
}

function saveResult() {
    const diagnosisData = {
        timestamp: new Date().toISOString(),
        result: document.getElementById('diagnosisResult').innerHTML
    };
    
    let savedResults = JSON.parse(localStorage.getItem('agrisathi_results') || '[]');
    savedResults.push(diagnosisData);
    
    if (savedResults.length > 10) {
        savedResults = savedResults.slice(-10);
    }
    
    localStorage.setItem('agrisathi_results', JSON.stringify(savedResults));
    showAlert('परिणाम सेभ गरियो! - Result saved!', 'success');
}

function initializeCameraSection() {
    const cameraSection = document.getElementById('cameraSection');
    if (!cameraSection) return;
    
    // Initialize file input handler
    const fileInput = document.getElementById('imageInput');
    if (fileInput) {
        fileInput.addEventListener('change', function() {
            if (this.files.length > 0) {
                const file = this.files[0];
                const preview = document.getElementById('imagePreview');
                if (preview) {
                    const reader = new FileReader();
                    reader.onload = function(e) {
                        preview.innerHTML = `<img src="${e.target.result}" class="img-fluid rounded" style="max-height: 200px;">`;
                    };
                    reader.readAsDataURL(file);
                }
            }
        });
    }
}

// Language toggle
function toggleLanguage() {
    currentLanguage = currentLanguage === 'english' ? 'nepali' : 'english';
    console.log('Language changed to:', currentLanguage);
    
    // Update UI language
    updateMobileUILanguage();
    
    // Refresh current section content
    if (currentSection === 'weather') {
        loadEnhancedWeather();
    } else if (currentSection === 'calendar') {
        loadEnhancedCalendar();
    }
}

function updateMobileUILanguage() {
    // Update navigation text based on language
    const navItems = document.querySelectorAll('.nav-item');
    navItems.forEach(item => {
        // Implementation for language switching
        console.log('Updating language for:', item);
    });
}

// Initialize enhanced functions
document.addEventListener('DOMContentLoaded', function() {
    console.log('Enhanced functions initialized');
    
    // Set up initial section
    showSection('home');
    
    // Initialize camera section if it exists
    initializeCameraSection();
});

// Legacy function mappings for compatibility
function loadDetailedWeather() {
    loadEnhancedWeather();
}

function loadFarmingCalendar() {
    loadEnhancedCalendar();
}

function showWeather() {
    showSection('weather');
}

// Export functions for global access
window.showSection = showSection;
window.uploadImage = uploadImage;
window.diagnoseBySymptoms = diagnoseBySymptoms;
window.getWeatherContext = getWeatherContext;
window.shareResult = shareResult;
window.saveResult = saveResult;
window.toggleLanguage = toggleLanguage;
window.showWeather = showWeather;
