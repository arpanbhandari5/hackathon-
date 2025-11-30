/**
 * Enhanced Admin Dashboard JavaScript
 * Handles real-time data updates, charts, and user interactions
 */

class AdminDashboard {
    constructor() {
        this.authToken = localStorage.getItem('admin_token');
        this.currentSection = 'dashboard';
        this.charts = {};
        this.refreshInterval = 30000; // 30 seconds
        this.syncInterval = null;
        
        this.init();
    }

    init() {
        this.setupEventListeners();
        this.startAutoRefresh();
        this.loadDashboard();
    }

    setupEventListeners() {
        // Navigation
        document.querySelectorAll('.nav-link').forEach(link => {
            link.addEventListener('click', (e) => {
                e.preventDefault();
                const section = link.getAttribute('data-section');
                this.switchSection(section);
            });
        });

        // Filter events
        document.getElementById('crop-filter')?.addEventListener('change', () => {
            this.filterDiagnoses();
        });
    }

    startAutoRefresh() {
        this.syncInterval = setInterval(() => {
            this.refreshCurrentSection();
            this.updateSyncStatus();
        }, this.refreshInterval);
    }

    updateSyncStatus() {
        const syncStatus = document.getElementById('sync-status');
        if (syncStatus) {
            syncStatus.textContent = `Last sync: ${new Date().toLocaleTimeString()}`;
        }
    }

    switchSection(section) {
        // Hide all sections
        document.querySelectorAll('.content-section').forEach(sec => {
            sec.style.display = 'none';
        });

        // Show selected section
        document.getElementById(`${section}-section`).style.display = 'block';

        // Update navigation
        document.querySelectorAll('.nav-link').forEach(link => {
            link.classList.remove('active');
        });
        document.querySelector(`[data-section="${section}"]`).classList.add('active');

        this.currentSection = section;
        this.loadSectionData(section);
    }

    loadSectionData(section) {
        switch(section) {
            case 'dashboard':
                this.loadDashboard();
                break;
            case 'users':
                this.loadUsers();
                break;
            case 'diagnoses':
                this.loadDiagnoses();
                break;
            case 'analytics':
                this.loadAnalytics();
                break;
            case 'feedback':
                this.loadFeedback();
                break;
            case 'settings':
                this.loadSettings();
                break;
        }
    }

    refreshCurrentSection() {
        this.loadSectionData(this.currentSection);
    }

    async makeAPICall(endpoint, method = 'GET', data = null) {
        const options = {
            method: method,
            headers: {
                'Content-Type': 'application/json',
                'Authorization': `Bearer ${this.authToken}`
            }
        };

        if (data) {
            options.body = JSON.stringify(data);
        }

        try {
            const response = await fetch(`/api/${endpoint}`, options);
            if (!response.ok) {
                throw new Error(`HTTP error! status: ${response.status}`);
            }
            return await response.json();
        } catch (error) {
            console.error('API call failed:', error);
            this.showError('Failed to fetch data from server');
            return null;
        }
    }

    showLoading() {
        document.getElementById('loading').style.display = 'block';
    }

    hideLoading() {
        document.getElementById('loading').style.display = 'none';
    }

    showError(message) {
        // Create and show error alert
        const alertDiv = document.createElement('div');
        alertDiv.className = 'alert alert-danger alert-dismissible fade show';
        alertDiv.innerHTML = `
            ${message}
            <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
        `;
        
        const container = document.querySelector('.col-md-9.col-lg-10');
        container.insertBefore(alertDiv, container.firstChild);

        // Auto-dismiss after 5 seconds
        setTimeout(() => {
            alertDiv.remove();
        }, 5000);
    }

    async loadDashboard() {
        this.showLoading();
        
        try {
            const data = await this.makeAPICall('admin/dashboard');
            if (data) {
                this.updateDashboardStats(data.overview);
                this.updateDiseaseChart(data.disease_distribution);
                this.updateCropChart(data.crop_distribution);
                this.updateRecentDiagnoses(data.recent_diagnoses);
            }
        } catch (error) {
            console.error('Dashboard load failed:', error);
        } finally {
            this.hideLoading();
        }
    }

    updateDashboardStats(stats) {
        document.getElementById('total-users').textContent = stats.total_users;
        document.getElementById('total-diagnoses').textContent = stats.total_diagnoses;
        document.getElementById('today-diagnoses').textContent = stats.today_diagnoses;
        document.getElementById('avg-rating').textContent = stats.avg_rating.toFixed(1);
    }

    updateDiseaseChart(data) {
        const ctx = document.getElementById('diseaseChart').getContext('2d');
        
        if (this.charts.diseaseChart) {
            this.charts.diseaseChart.destroy();
        }

        this.charts.diseaseChart = new Chart(ctx, {
            type: 'doughnut',
            data: {
                labels: data.map(item => item.disease),
                datasets: [{
                    data: data.map(item => item.count),
                    backgroundColor: [
                        '#FF6384',
                        '#36A2EB',
                        '#FFCE56',
                        '#4BC0C0',
                        '#9966FF',
                        '#FF9F40'
                    ]
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                plugins: {
                    legend: {
                        position: 'bottom'
                    }
                }
            }
        });
    }

    updateCropChart(data) {
        const ctx = document.getElementById('cropChart').getContext('2d');
        
        if (this.charts.cropChart) {
            this.charts.cropChart.destroy();
        }

        this.charts.cropChart = new Chart(ctx, {
            type: 'bar',
            data: {
                labels: data.map(item => item.crop),
                datasets: [{
                    label: 'Diagnoses',
                    data: data.map(item => item.count),
                    backgroundColor: [
                        '#667eea',
                        '#764ba2',
                        '#f093fb',
                        '#f5576c',
                        '#4facfe',
                        '#00f2fe'
                    ]
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                plugins: {
                    legend: {
                        display: false
                    }
                },
                scales: {
                    y: {
                        beginAtZero: true
                    }
                }
            }
        });
    }

    updateRecentDiagnoses(diagnoses) {
        const tbody = document.getElementById('recent-diagnoses');
        tbody.innerHTML = '';

        diagnoses.forEach(diagnosis => {
            const row = document.createElement('tr');
            row.innerHTML = `
                <td>${diagnosis.id}</td>
                <td>${diagnosis.user}</td>
                <td>${diagnosis.crop}</td>
                <td>${diagnosis.disease}</td>
                <td><span class="badge bg-${this.getConfidenceBadgeColor(diagnosis.confidence)}">${(diagnosis.confidence * 100).toFixed(1)}%</span></td>
                <td><span class="badge bg-${this.getSeverityBadgeColor(diagnosis.severity)}">${diagnosis.severity}</span></td>
                <td>${diagnosis.location}</td>
                <td>${new Date(diagnosis.timestamp).toLocaleString()}</td>
            `;
            tbody.appendChild(row);
        });
    }

    getConfidenceBadgeColor(confidence) {
        if (confidence >= 0.8) return 'success';
        if (confidence >= 0.6) return 'warning';
        return 'danger';
    }

    getSeverityBadgeColor(severity) {
        switch(severity.toLowerCase()) {
            case 'mild': return 'success';
            case 'moderate': return 'warning';
            case 'severe': return 'danger';
            default: return 'secondary';
        }
    }

    async loadUsers(page = 1) {
        this.showLoading();
        
        try {
            const data = await this.makeAPICall(`admin/users?page=${page}`);
            if (data) {
                this.updateUsersTable(data.users);
                this.updatePagination('users', data.pagination);
            }
        } catch (error) {
            console.error('Users load failed:', error);
        } finally {
            this.hideLoading();
        }
    }

    updateUsersTable(users) {
        const tbody = document.getElementById('users-table');
        tbody.innerHTML = '';

        users.forEach(user => {
            const row = document.createElement('tr');
            row.innerHTML = `
                <td>${user.id}</td>
                <td>${user.username}</td>
                <td>${user.email}</td>
                <td>${user.location || 'N/A'}</td>
                <td><span class="badge bg-${user.user_type === 'admin' ? 'primary' : 'secondary'}">${user.user_type}</span></td>
                <td><span class="badge bg-${user.is_active ? 'success' : 'danger'}">${user.is_active ? 'Active' : 'Inactive'}</span></td>
                <td>${user.total_diagnoses}</td>
                <td>
                    <button class="btn btn-sm btn-outline-primary" onclick="editUser(${user.id})">
                        <i class="fas fa-edit"></i>
                    </button>
                    <button class="btn btn-sm btn-outline-danger" onclick="toggleUser(${user.id})">
                        <i class="fas fa-power-off"></i>
                    </button>
                </td>
            `;
            tbody.appendChild(row);
        });
    }

    async loadDiagnoses(page = 1, crop = '', disease = '') {
        this.showLoading();
        
        try {
            let url = `admin/diagnoses?page=${page}`;
            if (crop) url += `&crop=${crop}`;
            if (disease) url += `&disease=${disease}`;
            
            const data = await this.makeAPICall(url);
            if (data) {
                this.updateDiagnosesTable(data.diagnoses);
                this.updatePagination('diagnoses', data.pagination);
            }
        } catch (error) {
            console.error('Diagnoses load failed:', error);
        } finally {
            this.hideLoading();
        }
    }

    updateDiagnosesTable(diagnoses) {
        const tbody = document.getElementById('diagnoses-table');
        tbody.innerHTML = '';

        diagnoses.forEach(diagnosis => {
            const row = document.createElement('tr');
            row.innerHTML = `
                <td>${diagnosis.id}</td>
                <td>${diagnosis.user}</td>
                <td>${diagnosis.crop_type}</td>
                <td>${diagnosis.disease}</td>
                <td><span class="badge bg-${this.getConfidenceBadgeColor(diagnosis.confidence)}">${(diagnosis.confidence * 100).toFixed(1)}%</span></td>
                <td><span class="badge bg-${this.getSeverityBadgeColor(diagnosis.severity)}">${diagnosis.severity}</span></td>
                <td><span class="badge bg-info">${diagnosis.ai_provider}</span></td>
                <td>${new Date(diagnosis.diagnosis_time).toLocaleString()}</td>
                <td>
                    <button class="btn btn-sm btn-outline-primary" onclick="viewDiagnosis(${diagnosis.id})">
                        <i class="fas fa-eye"></i>
                    </button>
                    ${diagnosis.follow_up_needed ? '<i class="fas fa-exclamation-triangle text-warning" title="Follow-up needed"></i>' : ''}
                </td>
            `;
            tbody.appendChild(row);
        });
    }

    async loadAnalytics() {
        this.showLoading();
        
        try {
            const data = await this.makeAPICall('admin/analytics');
            if (data) {
                this.updateAnalyticsCharts(data);
            }
        } catch (error) {
            console.error('Analytics load failed:', error);
        } finally {
            this.hideLoading();
        }
    }

    updateAnalyticsCharts(data) {
        this.updateDailyTrendChart(data.time_series.daily_diagnoses);
        this.updateAIProviderChart(data.ai_provider_usage);
        this.updateConfidenceChart(data.confidence_distribution);
        this.updateLocationChart(data.location_distribution);
    }

    updateDailyTrendChart(data) {
        const ctx = document.getElementById('dailyTrendChart').getContext('2d');
        
        if (this.charts.dailyTrendChart) {
            this.charts.dailyTrendChart.destroy();
        }

        const dates = Object.keys(data).sort();
        const values = dates.map(date => data[date]);

        this.charts.dailyTrendChart = new Chart(ctx, {
            type: 'line',
            data: {
                labels: dates,
                datasets: [{
                    label: 'Daily Diagnoses',
                    data: values,
                    borderColor: '#667eea',
                    backgroundColor: 'rgba(102, 126, 234, 0.1)',
                    tension: 0.4
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                plugins: {
                    legend: {
                        display: false
                    }
                },
                scales: {
                    y: {
                        beginAtZero: true
                    }
                }
            }
        });
    }

    updateAIProviderChart(data) {
        const ctx = document.getElementById('aiProviderChart').getContext('2d');
        
        if (this.charts.aiProviderChart) {
            this.charts.aiProviderChart.destroy();
        }

        this.charts.aiProviderChart = new Chart(ctx, {
            type: 'pie',
            data: {
                labels: data.map(item => item.provider),
                datasets: [{
                    data: data.map(item => item.count),
                    backgroundColor: ['#FF6384', '#36A2EB', '#FFCE56']
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                plugins: {
                    legend: {
                        position: 'bottom'
                    }
                }
            }
        });
    }

    updateConfidenceChart(data) {
        const ctx = document.getElementById('confidenceChart').getContext('2d');
        
        if (this.charts.confidenceChart) {
            this.charts.confidenceChart.destroy();
        }

        this.charts.confidenceChart = new Chart(ctx, {
            type: 'bar',
            data: {
                labels: ['High (80%+)', 'Medium (50-80%)', 'Low (<50%)'],
                datasets: [{
                    label: 'Confidence Distribution',
                    data: [data.high, data.medium, data.low],
                    backgroundColor: ['#28a745', '#ffc107', '#dc3545']
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                plugins: {
                    legend: {
                        display: false
                    }
                },
                scales: {
                    y: {
                        beginAtZero: true
                    }
                }
            }
        });
    }

    updateLocationChart(data) {
        const ctx = document.getElementById('locationChart').getContext('2d');
        
        if (this.charts.locationChart) {
            this.charts.locationChart.destroy();
        }

        this.charts.locationChart = new Chart(ctx, {
            type: 'doughnut',
            data: {
                labels: data.map(item => item.location),
                datasets: [{
                    data: data.map(item => item.count),
                    backgroundColor: [
                        '#667eea',
                        '#764ba2',
                        '#f093fb',
                        '#f5576c',
                        '#4facfe',
                        '#00f2fe'
                    ]
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                plugins: {
                    legend: {
                        position: 'bottom'
                    }
                }
            }
        });
    }

    updatePagination(type, pagination) {
        const paginationContainer = document.getElementById(`${type}-pagination`);
        paginationContainer.innerHTML = '';

        if (pagination.pages > 1) {
            const nav = document.createElement('nav');
            const ul = document.createElement('ul');
            ul.className = 'pagination justify-content-center';

            // Previous button
            const prevLi = document.createElement('li');
            prevLi.className = `page-item ${pagination.page === 1 ? 'disabled' : ''}`;
            prevLi.innerHTML = `<a class="page-link" href="#" onclick="dashboard.load${type.charAt(0).toUpperCase() + type.slice(1)}(${pagination.page - 1})">Previous</a>`;
            ul.appendChild(prevLi);

            // Page numbers
            for (let i = 1; i <= pagination.pages; i++) {
                const li = document.createElement('li');
                li.className = `page-item ${i === pagination.page ? 'active' : ''}`;
                li.innerHTML = `<a class="page-link" href="#" onclick="dashboard.load${type.charAt(0).toUpperCase() + type.slice(1)}(${i})">${i}</a>`;
                ul.appendChild(li);
            }

            // Next button
            const nextLi = document.createElement('li');
            nextLi.className = `page-item ${pagination.page === pagination.pages ? 'disabled' : ''}`;
            nextLi.innerHTML = `<a class="page-link" href="#" onclick="dashboard.load${type.charAt(0).toUpperCase() + type.slice(1)}(${pagination.page + 1})">Next</a>`;
            ul.appendChild(nextLi);

            nav.appendChild(ul);
            paginationContainer.appendChild(nav);
        }
    }

    filterDiagnoses() {
        const crop = document.getElementById('crop-filter').value;
        this.loadDiagnoses(1, crop);
    }

    loadFeedback() {
        // TODO: Implement feedback loading
        console.log('Loading feedback...');
    }

    loadSettings() {
        // TODO: Implement settings loading
        console.log('Loading settings...');
    }
}

// Global functions for onclick events
function refreshDashboard() {
    dashboard.loadDashboard();
}

function refreshUsers() {
    dashboard.loadUsers();
}

function editUser(userId) {
    // TODO: Implement user editing
    console.log('Editing user:', userId);
}

function toggleUser(userId) {
    // TODO: Implement user toggle
    console.log('Toggling user:', userId);
}

function viewDiagnosis(diagnosisId) {
    // TODO: Implement diagnosis viewing
    console.log('Viewing diagnosis:', diagnosisId);
}

function addUser() {
    // TODO: Implement user addition
    console.log('Adding new user...');
}

function logout() {
    localStorage.removeItem('admin_token');
    window.location.href = '/admin/login';
}

// Initialize dashboard when page loads
let dashboard;
document.addEventListener('DOMContentLoaded', function() {
    dashboard = new AdminDashboard();
});
