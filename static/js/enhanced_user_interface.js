/**
 * Enhanced User Interface JavaScript
 * Handles API integration, real-time updates, and user interactions
 */

class AgriSathiApp {
    constructor() {
        this.apiUrl = '';
        this.authToken = localStorage.getItem('auth_token');
        this.currentTab = 'diagnose';
        this.diagnosisHistory = JSON.parse(localStorage.getItem('diagnosis_history') || '[]');
        this.currentDiagnosis = null;
        
        this.init();
    }

    init() {
        this.setupEventListeners();
        this.loadWeatherData();
        this.loadCalendarData();
        this.loadHistoryData();
        this.startAutoSync();
    }

    setupEventListeners() {
        // Form submission
        document.getElementById('diagnosisForm').addEventListener('submit', (e) => {
            e.preventDefault();
            this.submitDiagnosis();
        });

        // Image upload
        const imageUpload = document.getElementById('imageUpload');
        const imageFile = document.getElementById('imageFile');
        const imagePreview = document.getElementById('imagePreview');

        imageUpload.addEventListener('click', () => {
            imageFile.click();
        });

        imageFile.addEventListener('change', (e) => {
            this.handleImageUpload(e.target.files[0]);
        });

        // Drag and drop
        imageUpload.addEventListener('dragover', (e) => {
            e.preventDefault();
            imageUpload.classList.add('dragover');
        });

        imageUpload.addEventListener('dragleave', () => {
            imageUpload.classList.remove('dragover');
        });

        imageUpload.addEventListener('drop', (e) => {
            e.preventDefault();
            imageUpload.classList.remove('dragover');
            const file = e.dataTransfer.files[0];
            if (file && file.type.startsWith('image/')) {
                this.handleImageUpload(file);
            }
        });
    }

    handleImageUpload(file) {
        if (!file) return;

        const reader = new FileReader();
        reader.onload = (e) => {
            const imagePreview = document.getElementById('imagePreview');
            imagePreview.src = e.target.result;
            imagePreview.style.display = 'block';
            
            // Update upload area
            const uploadArea = document.getElementById('imageUpload');
            uploadArea.innerHTML = `
                <i class="fas fa-check-circle fa-2x mb-2 text-success"></i>
                <p class="text-success">Image uploaded successfully!</p>
                <p class="text-muted">Click to change image</p>
            `;
        };
        reader.readAsDataURL(file);
    }

    async submitDiagnosis() {
        const cropType = document.getElementById('cropType').value;
        const location = document.getElementById('location').value;
        const language = document.getElementById('language').value;
        const symptoms = document.getElementById('symptoms').value;
        const imageFile = document.getElementById('imageFile').files[0];

        if (!cropType) {
            this.showError('Please select a crop type');
            return;
        }

        this.showLoading();
        this.hideMessages();

        try {
            const formData = new FormData();
            formData.append('crop_type', cropType);
            formData.append('location', location);
            formData.append('language', language);
            formData.append('symptoms', symptoms);
            
            if (imageFile) {
                formData.append('image', imageFile);
                formData.append('symptom_only', 'false');
            } else {
                formData.append('symptom_only', 'true');
            }

            const response = await fetch('/api/v2/diagnose', {
                method: 'POST',
                headers: this.authToken ? { 'Authorization': `Bearer ${this.authToken}` } : {},
                body: formData
            });

            const result = await response.json();

            if (response.ok) {
                this.currentDiagnosis = result;
                this.displayDiagnosisResult(result);
                this.saveDiagnosisToHistory(result);
                this.showSuccess('Diagnosis completed successfully!');
            } else {
                this.showError(result.error || 'Diagnosis failed');
            }
        } catch (error) {
            console.error('Diagnosis error:', error);
            this.showError('Network error. Please try again.');
        } finally {
            this.hideLoading();
        }
    }

    displayDiagnosisResult(result) {
        const resultCard = document.getElementById('resultCard');
        const resultsDiv = document.getElementById('diagnosisResults');

        // Build result HTML
        let html = `
            <div class="row mb-3">
                <div class="col-md-6">
                    <h5><i class="fas fa-leaf"></i> Disease Detected</h5>
                    <p class="h6 text-primary">${result.disease}</p>
                </div>
                <div class="col-md-6">
                    <h5><i class="fas fa-tachometer-alt"></i> Confidence</h5>
                    <div class="confidence-bar">
                        <div class="confidence-fill" style="width: ${result.confidence * 100}%"></div>
                    </div>
                    <small class="text-muted">${(result.confidence * 100).toFixed(1)}% confidence</small>
                </div>
            </div>

            <div class="row mb-3">
                <div class="col-md-6">
                    <h5><i class="fas fa-exclamation-triangle"></i> Severity</h5>
                    <span class="severity-badge severity-${result.severity.toLowerCase()}">${result.severity}</span>
                </div>
                <div class="col-md-6">
                    <h5><i class="fas fa-robot"></i> AI Provider</h5>
                    <span class="badge bg-info">${result.provider || 'Local AI'}</span>
                </div>
            </div>
        `;

        // Add treatment information
        if (result.treatment) {
            html += `
                <div class="medication-card">
                    <h5><i class="fas fa-pills"></i> Treatment Recommendations</h5>
                    <div class="treatment-info">
            `;

            if (result.treatment.medications && result.treatment.medications.length > 0) {
                html += '<h6>Recommended Medications:</h6>';
                result.treatment.medications.forEach(med => {
                    html += `
                        <div class="mb-2">
                            <strong>${med.name}</strong> (${med.brand || 'Generic'})
                            <br><small class="text-muted">
                                Dosage: ${med.dosage || 'As directed'} | 
                                Usage: ${med.usage || 'Follow instructions'}
                                ${med.price ? ` | Price: NPR ${med.price}` : ''}
                            </small>
                        </div>
                    `;
                });
            }

            if (result.treatment.organic_alternatives) {
                html += '<h6>Organic Alternatives:</h6>';
                result.treatment.organic_alternatives.forEach(alt => {
                    html += `<div class="mb-1">• ${alt}</div>`;
                });
            }

            html += '</div></div>';
        }

        // Add weather impact
        if (result.weather_impact) {
            html += `
                <div class="weather-info">
                    <h5><i class="fas fa-cloud-rain"></i> Weather Impact</h5>
                    <p><strong>Risk Level:</strong> ${result.weather_impact.risk_level}</p>
                    <p><strong>Recommendation:</strong> ${result.weather_impact.recommendation}</p>
                </div>
            `;
        }

        // Add AI enhancement info
        if (result.enhanced_analysis) {
            html += `
                <div class="mt-3">
                    <h5><i class="fas fa-brain"></i> AI Enhanced Analysis</h5>
                    <div class="alert alert-info">
                        ${result.enhanced_analysis.substring(0, 200)}...
                    </div>
                </div>
            `;
        }

        // Add feedback section
        html += this.generateFeedbackSection(result.diagnosis_id);

        resultsDiv.innerHTML = html;
        resultCard.classList.add('show');

        // Setup feedback functionality
        this.setupFeedback(result.diagnosis_id);
    }

    generateFeedbackSection(diagnosisId) {
        return `
            <div class="feedback-section">
                <h5><i class="fas fa-comment"></i> Rate This Diagnosis</h5>
                <div class="row">
                    <div class="col-md-4">
                        <label class="form-label">Overall Rating</label>
                        <div class="star-rating" data-rating="overall">
                            ${this.generateStars('overall')}
                        </div>
                    </div>
                    <div class="col-md-4">
                        <label class="form-label">Accuracy</label>
                        <div class="star-rating" data-rating="accuracy">
                            ${this.generateStars('accuracy')}
                        </div>
                    </div>
                    <div class="col-md-4">
                        <label class="form-label">Usefulness</label>
                        <div class="star-rating" data-rating="usefulness">
                            ${this.generateStars('usefulness')}
                        </div>
                    </div>
                </div>
                <div class="form-group mt-3">
                    <label class="form-label">Comments</label>
                    <textarea class="form-control" id="feedbackComments" rows="2" placeholder="Share your feedback..."></textarea>
                </div>
                <button class="btn btn-success" onclick="app.submitFeedback(${diagnosisId})">
                    <i class="fas fa-paper-plane"></i> Submit Feedback
                </button>
            </div>
        `;
    }

    generateStars(type) {
        let stars = '';
        for (let i = 1; i <= 5; i++) {
            stars += `<i class="fas fa-star star" data-rating="${type}" data-value="${i}"></i>`;
        }
        return stars;
    }

    setupFeedback(diagnosisId) {
        const ratings = {
            overall: 0,
            accuracy: 0,
            usefulness: 0
        };

        document.querySelectorAll('.star').forEach(star => {
            star.addEventListener('click', () => {
                const ratingType = star.getAttribute('data-rating');
                const value = parseInt(star.getAttribute('data-value'));
                
                ratings[ratingType] = value;
                
                // Update visual state
                const container = star.parentElement;
                const stars = container.querySelectorAll('.star');
                stars.forEach((s, index) => {
                    if (index < value) {
                        s.classList.add('active');
                    } else {
                        s.classList.remove('active');
                    }
                });
            });
        });

        // Store ratings for later submission
        this.currentRatings = ratings;
    }

    async submitFeedback(diagnosisId) {
        const comments = document.getElementById('feedbackComments').value;
        
        if (!this.currentRatings || this.currentRatings.overall === 0) {
            this.showError('Please provide at least an overall rating');
            return;
        }

        try {
            const response = await fetch('/api/feedback', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                    ...(this.authToken ? { 'Authorization': `Bearer ${this.authToken}` } : {})
                },
                body: JSON.stringify({
                    diagnosis_id: diagnosisId,
                    rating: this.currentRatings.overall,
                    accuracy_rating: this.currentRatings.accuracy,
                    treatment_effectiveness: this.currentRatings.usefulness,
                    comments: comments
                })
            });

            const result = await response.json();

            if (response.ok) {
                this.showSuccess('Thank you for your feedback!');
                
                // Hide feedback section
                document.querySelector('.feedback-section').style.display = 'none';
            } else {
                this.showError(result.error || 'Failed to submit feedback');
            }
        } catch (error) {
            console.error('Feedback submission error:', error);
            this.showError('Network error. Please try again.');
        }
    }

    saveDiagnosisToHistory(diagnosis) {
        const historyItem = {
            id: diagnosis.diagnosis_id,
            timestamp: new Date().toISOString(),
            crop: diagnosis.crop_type,
            disease: diagnosis.disease,
            confidence: diagnosis.confidence,
            severity: diagnosis.severity,
            location: diagnosis.location || 'Unknown'
        };

        this.diagnosisHistory.unshift(historyItem);
        
        // Keep only last 50 diagnoses
        if (this.diagnosisHistory.length > 50) {
            this.diagnosisHistory = this.diagnosisHistory.slice(0, 50);
        }

        localStorage.setItem('diagnosis_history', JSON.stringify(this.diagnosisHistory));
        
        // Update history display if currently viewing
        if (this.currentTab === 'history') {
            this.loadHistoryData();
        }
    }

    async loadWeatherData() {
        try {
            const location = document.getElementById('location').value || 'Kathmandu';
            const language = document.getElementById('language').value || 'nepali';
            
            const response = await fetch(`/api/weather/current?location=${location}&language=${language}`);
            const data = await response.json();

            if (response.ok) {
                this.displayWeatherData(data);
            }
        } catch (error) {
            console.error('Weather loading error:', error);
        }
    }

    displayWeatherData(data) {
        const content = document.getElementById('weatherContent');
        content.innerHTML = `
            <div class="row">
                <div class="col-md-6">
                    <h5><i class="fas fa-thermometer-half"></i> Temperature</h5>
                    <p class="h4">${data.temperature}°C</p>
                </div>
                <div class="col-md-6">
                    <h5><i class="fas fa-tint"></i> Humidity</h5>
                    <p class="h4">${data.humidity}%</p>
                </div>
            </div>
            <div class="row mt-3">
                <div class="col-md-6">
                    <h5><i class="fas fa-eye"></i> Condition</h5>
                    <p>${data.condition}</p>
                </div>
                <div class="col-md-6">
                    <h5><i class="fas fa-wind"></i> Wind Speed</h5>
                    <p>${data.wind_speed} km/h</p>
                </div>
            </div>
            ${data.farming_alerts ? `
                <div class="alert alert-warning mt-3">
                    <h6><i class="fas fa-exclamation-triangle"></i> Farming Alerts</h6>
                    <p>${data.farming_alerts}</p>
                </div>
            ` : ''}
        `;
    }

    async loadCalendarData() {
        try {
            const language = document.getElementById('language').value || 'nepali';
            
            const response = await fetch(`/api/calendar/current?language=${language}`);
            const data = await response.json();

            if (response.ok) {
                this.displayCalendarData(data);
            }
        } catch (error) {
            console.error('Calendar loading error:', error);
        }
    }

    displayCalendarData(data) {
        const content = document.getElementById('calendarContent');
        content.innerHTML = `
            <div class="calendar-info">
                <h5><i class="fas fa-calendar-day"></i> Current Month: ${data.current_month}</h5>
                <h6><i class="fas fa-leaf"></i> Recommended Activities</h6>
                <ul>
                    ${data.activities ? data.activities.map(activity => `<li>${activity}</li>`).join('') : '<li>No specific activities for this time</li>'}
                </ul>
                ${data.seasonal_advice ? `
                    <div class="alert alert-info mt-3">
                        <h6><i class="fas fa-lightbulb"></i> Seasonal Advice</h6>
                        <p>${data.seasonal_advice}</p>
                    </div>
                ` : ''}
            </div>
        `;
    }

    loadHistoryData() {
        const content = document.getElementById('historyContent');
        
        if (this.diagnosisHistory.length === 0) {
            content.innerHTML = `
                <div class="text-center text-muted">
                    <i class="fas fa-history fa-3x mb-3"></i>
                    <p>No diagnosis history yet</p>
                    <p>Start by diagnosing your first plant!</p>
                </div>
            `;
            return;
        }

        let html = '';
        this.diagnosisHistory.forEach(item => {
            html += `
                <div class="history-item">
                    <div class="d-flex justify-content-between align-items-start">
                        <div>
                            <h6>${item.disease}</h6>
                            <p class="text-muted mb-1">
                                <i class="fas fa-seedling"></i> ${item.crop} | 
                                <i class="fas fa-map-marker-alt"></i> ${item.location}
                            </p>
                            <small class="text-muted">
                                ${new Date(item.timestamp).toLocaleDateString()} at 
                                ${new Date(item.timestamp).toLocaleTimeString()}
                            </small>
                        </div>
                        <div class="text-end">
                            <span class="severity-badge severity-${item.severity.toLowerCase()}">${item.severity}</span>
                            <div class="mt-1">
                                <small class="text-muted">${(item.confidence * 100).toFixed(1)}% confidence</small>
                            </div>
                        </div>
                    </div>
                </div>
            `;
        });

        content.innerHTML = html;
    }

    startAutoSync() {
        // Sync every 30 seconds
        setInterval(() => {
            this.syncWithServer();
        }, 30000);
    }

    syncWithServer() {
        const indicator = document.getElementById('syncIndicator');
        indicator.classList.add('active');
        
        // Simulate sync - in real app, this would sync with server
        setTimeout(() => {
            indicator.classList.remove('active');
        }, 2000);
    }

    showLoading() {
        document.getElementById('loadingIndicator').classList.add('show');
    }

    hideLoading() {
        document.getElementById('loadingIndicator').classList.remove('show');
    }

    showError(message) {
        const errorDiv = document.getElementById('errorMessage');
        errorDiv.textContent = message;
        errorDiv.style.display = 'block';
        
        setTimeout(() => {
            errorDiv.style.display = 'none';
        }, 5000);
    }

    showSuccess(message) {
        const successDiv = document.getElementById('successMessage');
        successDiv.textContent = message;
        successDiv.style.display = 'block';
        
        setTimeout(() => {
            successDiv.style.display = 'none';
        }, 3000);
    }

    hideMessages() {
        document.getElementById('errorMessage').style.display = 'none';
        document.getElementById('successMessage').style.display = 'none';
    }
}

// Global functions
function switchTab(tabName) {
    // Hide all tabs
    document.querySelectorAll('.tab-content').forEach(tab => {
        tab.classList.remove('active');
    });
    
    // Show selected tab
    document.getElementById(`${tabName}-tab`).classList.add('active');
    
    // Update tab buttons
    document.querySelectorAll('.tab-button').forEach(btn => {
        btn.classList.remove('active');
    });
    event.target.classList.add('active');
    
    // Update current tab
    app.currentTab = tabName;
    
    // Load tab-specific data
    if (tabName === 'weather') {
        app.loadWeatherData();
    } else if (tabName === 'calendar') {
        app.loadCalendarData();
    } else if (tabName === 'history') {
        app.loadHistoryData();
    }
}

// Initialize app when page loads
let app;
document.addEventListener('DOMContentLoaded', function() {
    app = new AgriSathiApp();
});
