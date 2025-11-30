// AgriSathi Admin Dashboard JavaScript
// RESTful API integration with real-time synchronization

const API_BASE_URL = 'http://localhost:5000/api';
let authToken = null;
let refreshInterval = null;

// Initialize dashboard
document.addEventListener('DOMContentLoaded', function() {
    initializeDashboard();
    setupEventListeners();
    checkAuthStatus();
});

// Check authentication status
function checkAuthStatus() {
    authToken = localStorage.getItem('agrisathi_admin_token');
    
    if (!authToken) {
        showLoginModal();
    } else {
        // Verify token is still valid
        fetch(`${API_BASE_URL}/admin/system/status`, {
            headers: {
                'Authorization': `Bearer ${authToken}`
            }
        })
        .then(response => {
            if (response.ok) {
                showMainContent();
                loadDashboardData();
                startRealTimeUpdates();
            } else {
                showLoginModal();
            }
        })
        .catch(error => {
            console.error('Auth check failed:', error);
            showLoginModal();
        });
    }
}

// Show login modal
function showLoginModal() {
    const loginModal = new bootstrap.Modal(document.getElementById('loginModal'));
    loginModal.show();
    document.getElementById('mainContent').style.display = 'none';
}

// Show main content
function showMainContent() {
    document.getElementById('mainContent').style.display = 'block';
    const loginModal = bootstrap.Modal.getInstance(document.getElementById('loginModal'));
    if (loginModal) {
        loginModal.hide();
    }
}

// Setup event listeners
function setupEventListeners() {
    // Login form
    document.getElementById('loginForm').addEventListener('submit', handleLogin);
    
    // SMS form
    document.getElementById('smsForm').addEventListener('submit', handleSMSSubmit);
    
    // SMS character counter
    document.getElementById('smsMessage').addEventListener('input', function() {
        const charCount = this.value.length;
        document.getElementById('charCount').textContent = charCount;
    });
    
    // Tab switching
    document.querySelectorAll('button[data-bs-toggle="tab"]').forEach(button => {
        button.addEventListener('shown.bs.tab', function(e) {
            const targetTab = e.target.getAttribute('data-bs-target');
            handleTabSwitch(targetTab);
        });
    });
}

// Handle login
async function handleLogin(event) {
    event.preventDefault();
    
    const username = document.getElementById('username').value;
    const password = document.getElementById('password').value;
    
    // Show loading spinner
    document.getElementById('loginSpinner').style.display = 'inline-block';
    
    try {
        const response = await fetch(`${API_BASE_URL}/auth/login`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ username, password })
        });
        
        const data = await response.json();
        
        if (response.ok && data.success) {
            authToken = data.token;
            localStorage.setItem('agrisathi_admin_token', authToken);
            showMainContent();
            loadDashboardData();
            startRealTimeUpdates();
            
            // Clear form
            document.getElementById('loginForm').reset();
        } else {
            showLoginError(data.error || 'Login failed');
        }
    } catch (error) {
        console.error('Login error:', error);
        showLoginError('Login failed. Please try again.');
    } finally {
        document.getElementById('loginSpinner').style.display = 'none';
    }
}

// Show login error
function showLoginError(message) {
    const errorDiv = document.getElementById('loginError');
    errorDiv.textContent = message;
    errorDiv.style.display = 'block';
    
    setTimeout(() => {
        errorDiv.style.display = 'none';
    }, 5000);
}

// Logout
function logout() {
    authToken = null;
    localStorage.removeItem('agrisathi_admin_token');
    stopRealTimeUpdates();
    showLoginModal();
}

// Initialize dashboard
function initializeDashboard() {
    // Initialize charts
    initializeCharts();
}

// Load dashboard data
async function loadDashboardData() {
    try {
        // Load analytics data
        const analyticsResponse = await fetch(`${API_BASE_URL}/analytics/dashboard`, {
            headers: {
                'Authorization': `Bearer ${authToken}`
            }
        });
        
        if (analyticsResponse.ok) {
            const analyticsData = await analyticsResponse.json();
            updateDashboardMetrics(analyticsData.analytics);
            updateCharts(analyticsData.analytics);
        }
        
        // Load farmers data
        loadFarmersData();
        
        // Load SMS statistics
        loadSMSStatistics();
        
        // Load system status
        loadSystemStatus();
        
    } catch (error) {
        console.error('Failed to load dashboard data:', error);
        showAlert('Failed to load dashboard data', 'danger');
    }
}

// Update dashboard metrics
function updateDashboardMetrics(data) {
    document.getElementById('totalFarmers').textContent = formatNumber(data.total_farmers || 0);
    document.getElementById('totalDiagnoses').textContent = formatNumber(data.total_diagnoses || 0);
    document.getElementById('smsAlerts').textContent = formatNumber(data.sms_sent || 0);
    document.getElementById('systemHealth').textContent = '98%';
}

// Load farmers data
async function loadFarmersData() {
    try {
        const response = await fetch(`${API_BASE_URL}/farmers?page=1&per_page=50`, {
            headers: {
                'Authorization': `Bearer ${authToken}`
            }
        });
        
        if (response.ok) {
            const data = await response.json();
            updateFarmersTable(data.farmers);
        }
    } catch (error) {
        console.error('Failed to load farmers:', error);
    }
}

// Update farmers table
function updateFarmersTable(farmers) {
    const tbody = document.getElementById('farmersTableBody');
    
    if (farmers.length === 0) {
        tbody.innerHTML = '<tr><td colspan="7" class="text-center">No farmers found</td></tr>';
        return;
    }
    
    tbody.innerHTML = farmers.map(farmer => `
        <tr>
            <td>${farmer.id}</td>
            <td>${farmer.name}</td>
            <td>${farmer.phone}</td>
            <td>${farmer.location || 'N/A'}</td>
            <td>${farmer.culture || 'N/A'}</td>
            <td>${formatDate(farmer.registration_date)}</td>
            <td>
                <button class="btn btn-sm btn-primary" onclick="editFarmer(${farmer.id})">
                    <i class="fas fa-edit"></i>
                </button>
                <button class="btn btn-sm btn-danger" onclick="deleteFarmer(${farmer.id})">
                    <i class="fas fa-trash"></i>
                </button>
            </td>
        </tr>
    `).join('');
}

// Load SMS statistics
async function loadSMSStatistics() {
    try {
        const response = await fetch(`${API_BASE_URL}/analytics/dashboard`, {
            headers: {
                'Authorization': `Bearer ${authToken}`
            }
        });
        
        if (response.ok) {
            const data = await response.json();
            const smsStats = data.analytics.sms_statistics || {};
            
            document.getElementById('smsTotal').textContent = formatNumber(smsStats.total_sent || 0);
            document.getElementById('smsToday').textContent = formatNumber(smsStats.today_sent || 0);
            document.getElementById('smsDelivery').textContent = `${smsStats.delivery_rate || 0}%`;
            document.getElementById('smsResponse').textContent = `${smsStats.response_rate || 0}%`;
            
            // Update SMS table with recent alerts
            updateSMSTable([
                { time: '2 hours ago', type: 'Weather', message: 'Heavy rain expected...', recipients: 450, status: 'Delivered' },
                { time: '1 day ago', type: 'Planting', message: 'Rice planting season...', recipients: 280, status: 'Delivered' },
                { time: '2 days ago', type: 'Pest', message: 'Brown planthopper alert...', recipients: 350, status: 'Delivered' }
            ]);
        }
    } catch (error) {
        console.error('Failed to load SMS statistics:', error);
    }
}

// Update SMS table
function updateSMSTable(alerts) {
    const tbody = document.getElementById('smsTableBody');
    
    tbody.innerHTML = alerts.map(alert => `
        <tr>
            <td>${alert.time}</td>
            <td>
                <span class="badge bg-primary">${alert.type}</span>
            </td>
            <td>${alert.message}</td>
            <td>${alert.recipients}</td>
            <td>
                <span class="badge bg-success">${alert.status}</span>
            </td>
        </tr>
    `).join('');
}

// Load system status
async function loadSystemStatus() {
    try {
        const response = await fetch(`${API_BASE_URL}/admin/system/status`, {
            headers: {
                'Authorization': `Bearer ${authToken}`
            }
        });
        
        if (response.ok) {
            const data = await response.json();
            updateSystemStatus(data.system_status);
        }
    } catch (error) {
        console.error('Failed to load system status:', error);
    }
}

// Update system status
function updateSystemStatus(status) {
    // Database status
    document.getElementById('dbFarmers').textContent = formatNumber(status.database.total_farmers || 0);
    document.getElementById('dbDiagnoses').textContent = formatNumber(status.database.total_diagnoses || 0);
    
    // AI status
    const openaiStatus = status.external_apis.openai === 'available' ? 
        '<span class="status-indicator status-healthy"></span>Available' : 
        '<span class="status-indicator status-warning"></span>Demo';
    document.getElementById('openaiStatus').innerHTML = openaiStatus;
}

// Initialize charts
function initializeCharts() {
    // Disease trends chart
    const diseaseCtx = document.getElementById('diseaseChart').getContext('2d');
    window.diseaseChart = new Chart(diseaseCtx, {
        type: 'line',
        data: {
            labels: ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun'],
            datasets: [{
                label: 'Disease Cases',
                data: [120, 150, 180, 200, 160, 140],
                borderColor: '#667eea',
                backgroundColor: 'rgba(102, 126, 234, 0.1)',
                tension: 0.4
            }]
        },
        options: {
            responsive: true,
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
    
    // Farmer distribution chart
    const farmerCtx = document.getElementById('farmerChart').getContext('2d');
    window.farmerChart = new Chart(farmerCtx, {
        type: 'doughnut',
        data: {
            labels: ['Gurung', 'Magar', 'Tharu', 'Others'],
            datasets: [{
                data: [500, 400, 350, 300],
                backgroundColor: ['#667eea', '#764ba2', '#f093fb', '#f5f7fa']
            }]
        },
        options: {
            responsive: true,
            plugins: {
                legend: {
                    position: 'bottom'
                }
            }
        }
    });
    
    // Disease analytics chart
    const analyticsCtx = document.getElementById('diseaseAnalyticsChart').getContext('2d');
    window.analyticsChart = new Chart(analyticsCtx, {
        type: 'bar',
        data: {
            labels: ['Brown Spot', 'Leaf Blight', 'Blast', 'Bacterial Blight', 'Sheath Rot'],
            datasets: [{
                label: 'Cases',
                data: [450, 320, 280, 150, 120],
                backgroundColor: '#667eea'
            }]
        },
        options: {
            responsive: true,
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

// Update charts
function updateCharts(data) {
    // Update disease trends
    if (data.disease_trends && window.diseaseChart) {
        const trendData = processDiseaseTrends(data.disease_trends);
        window.diseaseChart.data.datasets[0].data = trendData;
        window.diseaseChart.update();
    }
    
    // Update farmer distribution
    if (data.culture_distribution && window.farmerChart) {
        const cultureData = data.culture_distribution.map(item => item.count);
        window.farmerChart.data.datasets[0].data = cultureData;
        window.farmerChart.update();
    }
    
    // Update disease analytics
    if (data.common_diseases && window.analyticsChart) {
        const diseaseData = data.common_diseases.map(item => item.count);
        window.analyticsChart.data.datasets[0].data = diseaseData;
        window.analyticsChart.update();
    }
}

// Process disease trends data
function processDiseaseTrends(trends) {
    // Group by month and sum cases
    const monthlyTrends = {};
    trends.forEach(trend => {
        const month = new Date(trend.date).getMonth();
        monthlyTrends[month] = (monthlyTrends[month] || 0) + trend.count;
    });
    
    // Convert to array for chart
    const months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'];
    return months.map((_, index) => monthlyTrends[index] || 0);
}

// Handle tab switching
function handleTabSwitch(targetTab) {
    switch (targetTab) {
        case '#farmers':
            loadFarmersData();
            break;
        case '#sms':
            loadSMSStatistics();
            break;
        case '#system':
            loadSystemStatus();
            break;
    }
}

// Handle SMS form submission
async function handleSMSSubmit(event) {
    event.preventDefault();
    
    const formData = {
        message: document.getElementById('smsMessage').value,
        message_type: document.getElementById('alertType').value,
        target_group: document.getElementById('targetGroup').value,
        language: document.getElementById('language').value
    };
    
    try {
        const response = await fetch(`${API_BASE_URL}/sms/send`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
                'Authorization': `Bearer ${authToken}`
            },
            body: JSON.stringify(formData)
        });
        
        const data = await response.json();
        
        if (response.ok && data.success) {
            showAlert(`SMS sent to ${data.sent_count} farmers`, 'success');
            document.getElementById('smsForm').reset();
            document.getElementById('charCount').textContent = '0';
            
            // Close modal
            const modal = bootstrap.Modal.getInstance(document.getElementById('smsModal'));
            modal.hide();
            
            // Refresh SMS statistics
            loadSMSStatistics();
        } else {
            showAlert(data.error || 'Failed to send SMS', 'danger');
        }
    } catch (error) {
        console.error('SMS send error:', error);
        showAlert('Failed to send SMS', 'danger');
    }
}

// Start real-time updates
function startRealTimeUpdates() {
    // Update every 30 seconds
    refreshInterval = setInterval(() => {
        loadDashboardData();
    }, 30000);
}

// Stop real-time updates
function stopRealTimeUpdates() {
    if (refreshInterval) {
        clearInterval(refreshInterval);
        refreshInterval = null;
    }
}

// Refresh farmers data
function refreshFarmers() {
    loadFarmersData();
}

// Edit farmer
function editFarmer(farmerId) {
    // Implement farmer editing functionality
    console.log('Edit farmer:', farmerId);
    showAlert('Edit farmer functionality coming soon', 'info');
}

// Delete farmer
function deleteFarmer(farmerId) {
    if (confirm('Are you sure you want to delete this farmer?')) {
        fetch(`${API_BASE_URL}/farmers/${farmerId}`, {
            method: 'DELETE',
            headers: {
                'Authorization': `Bearer ${authToken}`
            }
        })
        .then(response => response.json())
        .then(data => {
            if (data.success) {
                showAlert('Farmer deleted successfully', 'success');
                loadFarmersData();
            } else {
                showAlert('Failed to delete farmer', 'danger');
            }
        })
        .catch(error => {
            console.error('Delete error:', error);
            showAlert('Failed to delete farmer', 'danger');
        });
    }
}

// Utility functions
function formatNumber(num) {
    if (num >= 1000000) {
        return (num / 1000000).toFixed(1) + 'M';
    } else if (num >= 1000) {
        return (num / 1000).toFixed(1) + 'K';
    }
    return num.toString();
}

function formatDate(dateString) {
    const date = new Date(dateString);
    return date.toLocaleDateString('en-US', {
        year: 'numeric',
        month: 'short',
        day: 'numeric'
    });
}

function showAlert(message, type = 'info') {
    const alertDiv = document.createElement('div');
    alertDiv.className = `alert alert-${type} alert-dismissible fade show`;
    alertDiv.innerHTML = `
        ${message}
        <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
    `;
    
    // Insert at top of main content
    const mainContent = document.getElementById('mainContent');
    mainContent.insertBefore(alertDiv, mainContent.firstChild);
    
    // Auto-dismiss after 5 seconds
    setTimeout(() => {
        if (alertDiv.parentNode) {
            alertDiv.parentNode.removeChild(alertDiv);
        }
    }, 5000);
}

// Export functions for global access
window.logout = logout;
window.refreshFarmers = refreshFarmers;
window.editFarmer = editFarmer;
window.deleteFarmer = deleteFarmer;
