// Enhanced JavaScript with real backend integration
class TradingDashboard {
    constructor() {
        this.apiBase = 'http://localhost:5000/api';
        this.simulationData = null;
        this.charts = {};
        this.isSimulationRunning = false;
        
        this.init();
    }
    
    async init() {
        // Initialize AOS
        AOS.init({
            duration: 800,
            easing: 'ease-in-out',
            once: true
        });
        
        // Initialize charts
        this.initHeroChart();
        this.initPortfolioChart();
        
        // Load demo data initially
        await this.loadDemoData();
        
        // Add event listeners
        this.addEventListeners();
        
        // Add interactive effects
        this.addInteractiveEffects();
        
        // Start real-time updates
        this.startRealTimeUpdates();
    }
    
    // API Methods
    async makeAPICall(endpoint, options = {}) {
        try {
            const response = await fetch(`${this.apiBase}${endpoint}`, {
                headers: {
                    'Content-Type': 'application/json',
                    ...options.headers
                },
                ...options
            });
            
            if (!response.ok) {
                throw new Error(`HTTP error! status: ${response.status}`);
            }
            
            return await response.json();
        } catch (error) {
            console.error('API call failed:', error);
            this.showNotification('API Error: ' + error.message, 'error');
            return null;
        }
    }
    
    async loadDemoData() {
        const data = await this.makeAPICall('/demo-data');
        if (data) {
            this.simulationData = data;
            this.updateDashboard();
        }
    }
    
    async startSimulation() {
        const investment = document.getElementById('investment').value;
        const duration = document.getElementById('duration').value;
        
        this.isSimulationRunning = true;
        this.showNotification('Starting AI simulation...', 'info');
        
        // Start simulation
        const result = await this.makeAPICall('/start-simulation', {
            method: 'POST',
            body: JSON.stringify({
                investment: parseInt(investment),
                duration: parseInt(duration)
            })
        });
        
        if (result && result.success) {
            this.showProgressIndicator();
            this.startLiveUpdates();
            this.monitorSimulation();
        } else {
            this.isSimulationRunning = false;
            this.showNotification('Failed to start simulation', 'error');
        }
    }
    
    async monitorSimulation() {
        const checkStatus = async () => {
            if (!this.isSimulationRunning) return;
            
            const status = await this.makeAPICall('/simulation-status');
            if (status) {
                this.updateSimulationProgress(status);
                
                if (status.status === 'completed') {
                    this.isSimulationRunning = false;
                    this.onSimulationComplete(status);
                } else if (status.status === 'error') {
                    this.isSimulationRunning = false;
                    this.showNotification(`Simulation error: ${status.error}`, 'error');
                    this.hideProgressIndicator();
                } else {
                    setTimeout(checkStatus, 1000); // Check every second
                }
            }
        };
        
        checkStatus();
    }
    
    updateSimulationProgress(status) {
        // Update progress bar
        const progressBar = document.querySelector('.simulation-progress');
        if (progressBar) {
            progressBar.style.width = `${status.progress}%`;
        }
        
        // Update progress steps
        const steps = document.querySelectorAll('.progress-step');
        const progressStage = this.getProgressStage(status.progress);
        
        steps.forEach((step, index) => {
            step.classList.remove('active', 'completed');
            if (index < progressStage) {
                step.classList.add('completed');
            } else if (index === progressStage) {
                step.classList.add('active');
            }
        });
        
        // Add live updates
        this.addLiveUpdate(this.getStatusMessage(status.status, status.progress));
        
        // Update daily data if available
        if (status.daily_data && status.daily_data.length > 0) {
            this.updateDailyData(status.daily_data);
        }
    }
    
    getProgressStage(progress) {
        if (progress <= 25) return 0; // Discovering assets
        if (progress <= 50) return 1; // AI Analysis
        if (progress <= 75) return 2; // Trading simulation
        return 3; // Results
    }
    
    getStatusMessage(status, progress) {
        const messages = {
            'discovering_assets': '🔍 Discovering top-performing assets from real-time market data...',
            'analyzing_data': '🧠 AI analyzing asset performance with advanced metrics...',
            'running_simulation': `⚡ Executing intelligent trading decisions... (${Math.round(progress)}% complete)`,
            'completed': '🏆 Simulation completed successfully!'
        };
        return messages[status] || `📊 Processing... ${Math.round(progress)}%`;
    }
    
    onSimulationComplete(status) {
        this.showNotification('Simulation completed successfully!', 'success');
        this.hideProgressIndicator();
        
        // Update with real results
        if (status.daily_data) {
            this.simulationData.daily_performance = status.daily_data;
        }
        if (status.ai_summary) {
            this.simulationData.ai_summary = status.ai_summary;
        }
        
        this.updateDashboard();
        this.generateCelebrationEffect();
    }
    
    // Chart Methods
    initHeroChart() {
        const ctx = document.getElementById('heroChart').getContext('2d');
        const gradient = ctx.createLinearGradient(0, 0, 0, 400);
        gradient.addColorStop(0, 'rgba(255, 215, 0, 0.8)');
        gradient.addColorStop(1, 'rgba(255, 215, 0, 0.1)');

        this.charts.hero = new Chart(ctx, {
            type: 'line',
            data: {
                labels: ['Day 1', 'Day 2', 'Day 3', 'Day 4', 'Day 5', 'Day 6', 'Day 7', 'Day 8', 'Day 9', 'Day 10'],
                datasets: [{
                    label: 'Portfolio Value',
                    data: [50000, 51200, 52800, 51900, 53500, 54200, 55100, 54800, 56200, 57500],
                    borderColor: '#ffd700',
                    backgroundColor: gradient,
                    borderWidth: 3,
                    fill: true,
                    tension: 0.4,
                    pointBackgroundColor: '#ffd700',
                    pointBorderColor: '#fff',
                    pointBorderWidth: 2,
                    pointRadius: 6
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                plugins: {
                    legend: { display: false }
                },
                scales: {
                    x: {
                        grid: { display: false },
                        ticks: { color: '#fff' }
                    },
                    y: {
                        grid: { color: 'rgba(255, 255, 255, 0.1)' },
                        ticks: {
                            color: '#fff',
                            callback: value => '₹' + (value / 1000) + 'K'
                        }
                    }
                }
            }
        });
    }
    
    initPortfolioChart() {
        const ctx = document.getElementById('portfolioChart').getContext('2d');
        
        this.charts.portfolio = new Chart(ctx, {
            type: 'line',
            data: {
                labels: [],
                datasets: [{
                    label: 'Portfolio Value (₹)',
                    data: [],
                    borderColor: '#667eea',
                    backgroundColor: 'rgba(102, 126, 234, 0.1)',
                    borderWidth: 3,
                    fill: true,
                    tension: 0.4,
                    pointBackgroundColor: '#667eea',
                    pointBorderColor: '#fff',
                    pointBorderWidth: 2,
                    pointRadius: 5
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                plugins: { legend: { display: false } },
                scales: {
                    x: { grid: { display: false } },
                    y: {
                        grid: { color: 'rgba(0, 0, 0, 0.1)' },
                        ticks: {
                            callback: value => '₹' + (value / 1000) + 'K'
                        }
                    }
                },
                animation: {
                    duration: 2000,
                    easing: 'easeInOutQuart'
                }
            }
        });
    }
    
    switchChart(type) {
        const buttons = document.querySelectorAll('.chart-btn');
        buttons.forEach(btn => btn.classList.remove('active'));
        event.target.classList.add('active');

        if (this.simulationData && this.simulationData.daily_performance) {
            if (type === 'return') {
                this.charts.portfolio.data.datasets[0].data = this.simulationData.daily_performance.map(d => d.profitPct || 0);
                this.charts.portfolio.data.datasets[0].label = 'Return (%)';
                this.charts.portfolio.options.scales.y.ticks.callback = value => value + '%';
            } else {
                this.charts.portfolio.data.datasets[0].data = this.simulationData.daily_performance.map(d => d.value || d.portfolio_value);
                this.charts.portfolio.data.datasets[0].label = 'Portfolio Value (₹)';
                this.charts.portfolio.options.scales.y.ticks.callback = value => '₹' + (value / 1000) + 'K';
            }
            this.charts.portfolio.update('active');
        }
    }
    
    // UI Update Methods
    updateDashboard() {
        if (!this.simulationData) return;
        
        this.updatePortfolioSummary();
        this.updatePortfolioChart();
        this.updateHoldings();
        this.updateAISummary();
    }
    
    updatePortfolioSummary() {
        const data = this.simulationData.daily_performance;
        if (!data || data.length === 0) return;
        
        const latestData = data[data.length - 1];
        const initialValue = data[0].value || data[0].portfolio_value;
        const currentValue = latestData.value || latestData.portfolio_value;
        const totalReturn = currentValue - initialValue;
        const returnPct = (totalReturn / initialValue) * 100;
        
        document.getElementById('initialInvestment').textContent = `₹${initialValue.toLocaleString()}`;
        document.getElementById('currentValue').textContent = `₹${Math.round(currentValue).toLocaleString()}`;
        
        const returnElement = document.getElementById('totalReturn');
        const sign = totalReturn >= 0 ? '+' : '';
        returnElement.textContent = `${sign}₹${Math.abs(totalReturn).toLocaleString()} (${sign}${returnPct.toFixed(1)}%)`;
        returnElement.className = totalReturn >= 0 ? 'stat-value positive' : 'stat-value negative';
    }
    
    updatePortfolioChart() {
        const data = this.simulationData.daily_performance;
        if (!data || data.length === 0) return;
        
        this.charts.portfolio.data.labels = data.map(d => `Day ${d.day}`);
        this.charts.portfolio.data.datasets[0].data = data.map(d => d.value || d.portfolio_value);
        this.charts.portfolio.update('active');
    }
    
    updateHoldings() {
        const holdingsList = document.getElementById('holdingsList');
        if (!holdingsList) return;
        
        holdingsList.innerHTML = '';
        
        const holdings = this.simulationData.top_holdings || [];
        holdings.forEach(holding => {
            const holdingItem = document.createElement('div');
            holdingItem.className = 'holding-item';
            holdingItem.innerHTML = `
                <div class="holding-info">
                    <div class="holding-name">${holding.name}</div>
                    <div class="holding-symbol">${holding.symbol}</div>
                </div>
                <div class="holding-value">
                    <div class="holding-amount">${holding.amount}</div>
                    <div class="holding-change ${holding.positive ? 'positive' : 'negative'}">${holding.change}</div>
                </div>
            `;
            holdingsList.appendChild(holdingItem);
        });
    }
    
    updateAISummary() {
        const summary = this.simulationData.ai_summary || {};
        
        // Update AI summary content
        const summaryContent = document.getElementById('aiSummaryContent');
        if (summaryContent && summary.insights) {
            summaryContent.innerHTML = summary.insights.map(insight => `
                <div class="summary-item">
                    <div class="summary-icon">
                        <i class="fas fa-lightbulb"></i>
                    </div>
                    <div class="summary-text">
                        <div class="summary-title">${insight.title}</div>
                        <div class="summary-value">${insight.description}</div>
                    </div>
                </div>
            `).join('');
        }
        
        // Update insights content
        const insightsContent = document.getElementById('insightsContent');
        if (insightsContent && summary.insights) {
            insightsContent.innerHTML = summary.insights.map(insight => `
                <div class="insight-item">
                    <div class="insight-title">${insight.title}</div>
                    <div class="insight-description">${insight.description}</div>
                </div>
            `).join('');
        }
    }
    
    updateDailyData(dailyData) {
        if (this.simulationData) {
            this.simulationData.daily_performance = dailyData;
            this.updatePortfolioChart();
            this.updatePortfolioSummary();
        }
    }
    
    // Progress and Live Updates
    showProgressIndicator() {
        document.getElementById('progressContainer').style.display = 'flex';
        document.getElementById('liveUpdates').style.display = 'block';
    }
    
    hideProgressIndicator() {
        setTimeout(() => {
            document.getElementById('progressContainer').style.display = 'none';
            document.getElementById('liveUpdates').style.display = 'none';
        }, 2000);
    }
    
    startLiveUpdates() {
        const updatesFeed = document.getElementById('updatesFeed');
        updatesFeed.innerHTML = '';
    }
    
    addLiveUpdate(message) {
        const updatesFeed = document.getElementById('updatesFeed');
        const updateItem = document.createElement('div');
        updateItem.className = 'update-item';
        updateItem.innerHTML = `
            <div style="display: flex; align-items: center; gap: 10px;">
                <span style="color: #667eea;">⚡</span>
                <span>${message}</span>
                <small style="margin-left: auto; color: #666;">${new Date().toLocaleTimeString()}</small>
            </div>
        `;
        updatesFeed.appendChild(updateItem);
        updatesFeed.scrollTop = updatesFeed.scrollHeight;
    }
    
    // Table Generation
    generateDetailedTable() {
        const tableContainer = document.getElementById('tableContainer');
        
        tableContainer.innerHTML = '<div style="text-align: center; padding: 20px;"><div class="loading"></div> Generating detailed table...</div>';
        
        setTimeout(() => {
            const data = this.simulationData.daily_performance || [];
            
            const table = document.createElement('table');
            table.className = 'performance-table';
            
            // Header
            const header = table.createTHead();
            const headerRow = header.insertRow();
            ['Day', 'Portfolio Value', 'Cash', 'Profit', 'Profit %', 'Trades', 'AI Top Pick'].forEach(text => {
                const th = document.createElement('th');
                th.textContent = text;
                headerRow.appendChild(th);
            });
            
            // Body
            const tbody = table.createTBody();
            data.forEach(row => {
                const tr = tbody.insertRow();
                const portfolioValue = row.value || row.portfolio_value || 0;
                const profit = row.profit || 0;
                const profitPct = row.profitPct || row.profit_pct || 0;
                
                tr.innerHTML = `
                    <td>${row.day}</td>
                    <td>₹${portfolioValue.toLocaleString()}</td>
                    <td>₹${(row.cash || 0).toLocaleString()}</td>
                    <td class="${profit >= 0 ? 'positive' : 'negative'}">₹${Math.abs(profit).toLocaleString()}</td>
                    <td class="${profitPct >= 0 ? 'positive' : 'negative'}">${profitPct >= 0 ? '+' : ''}${profitPct.toFixed(1)}%</td>
                    <td>${row.trades || 0}</td>
                    <td>${row.topAsset || row.top_asset || 'N/A'}</td>
                `;
            });
            
            tableContainer.innerHTML = '';
            tableContainer.appendChild(table);
        }, 1500);
    }
    
    // UI Effects and Interactions
    addEventListeners() {
        // Navigation
        document.querySelectorAll('.nav-link').forEach(link => {
            link.addEventListener('click', (e) => {
                e.preventDefault();
                const targetId = link.getAttribute('href');
                const targetSection = document.querySelector(targetId);
                if (targetSection) {
                    targetSection.scrollIntoView({ behavior: 'smooth' });
                }
            });
        });
        
        // Navbar scroll effect
        window.addEventListener('scroll', () => {
            const navbar = document.querySelector('.navbar');
            if (window.scrollY > 100) {
                navbar.style.background = 'rgba(255, 255, 255, 0.98)';
                navbar.style.boxShadow = '0 2px 20px rgba(0, 0, 0, 0.1)';
            } else {
                navbar.style.background = 'rgba(255, 255, 255, 0.95)';
                navbar.style.boxShadow = 'none';
            }
        });
    }
    
    addInteractiveEffects() {
        // Card hover effects
        const cards = document.querySelectorAll('.stat-card, .portfolio-card, .analytics-card');
        cards.forEach(card => {
            card.addEventListener('mouseenter', function() {
                this.style.transform = 'translateY(-8px) scale(1.02)';
                this.style.transition = 'all 0.3s ease';
            });
            
            card.addEventListener('mouseleave', function() {
                this.style.transform = 'translateY(0) scale(1)';
            });
        });
    }
    
    startRealTimeUpdates() {
        // Simulate minor price fluctuations every 5 seconds
        setInterval(() => {
            if (this.simulationData && this.simulationData.daily_performance) {
                const data = this.simulationData.daily_performance;
                const lastDay = data[data.length - 1];
                
                if (lastDay) {
                    const variation = (Math.random() - 0.5) * 0.01; // ±0.5% variation
                    const currentValue = (lastDay.value || lastDay.portfolio_value) * (1 + variation);
                    
                    const currentValueEl = document.getElementById('currentValue');
                    if (currentValueEl) {
                        currentValueEl.textContent = `₹${Math.round(currentValue).toLocaleString()}`;
                    }
                }
            }
        }, 5000);
    }
    
    generateCelebrationEffect() {
        // Create confetti effect
        const colors = ['#667eea', '#764ba2', '#ffd700', '#28a745', '#dc3545'];
        
        for (let i = 0; i < 50; i++) {
            setTimeout(() => {
                const confetti = document.createElement('div');
                confetti.style.cssText = `
                    position: fixed;
                    top: -10px;
                    left: ${Math.random() * 100}%;
                    width: 10px;
                    height: 10px;
                    background: ${colors[Math.floor(Math.random() * colors.length)]};
                    border-radius: 50%;
                    animation: fall 3s linear forwards;
                    z-index: 9999;
                    pointer-events: none;
                `;
                
                document.body.appendChild(confetti);
                
                setTimeout(() => confetti.remove(), 3000);
            }, i * 100);
        }
        
        // Add CSS animation if not exists
        if (!document.querySelector('#confetti-style')) {
            const style = document.createElement('style');
            style.id = 'confetti-style';
            style.textContent = `
                @keyframes fall {
                    to {
                        transform: translateY(100vh) rotate(360deg);
                        opacity: 0;
                    }
                }
            `;
            document.head.appendChild(style);
        }
    }
    
    showNotification(message, type = 'info') {
        const notification = document.createElement('div');
        notification.className = `notification notification-${type}`;
        notification.style.cssText = `
            position: fixed;
            top: 20px;
            right: 20px;
            padding: 15px 20px;
            border-radius: 10px;
            color: white;
            font-weight: 600;
            z-index: 10000;
            animation: slideIn 0.5s ease;
            max-width: 300px;
        `;
        
        const colors = {
            info: '#667eea',
            success: '#28a745',
            error: '#dc3545',
            warning: '#ffc107'
        };
        
        notification.style.background = colors[type] || colors.info;
        notification.textContent = message;
        
        document.body.appendChild(notification);
        
        setTimeout(() => {
            notification.style.animation = 'slideOut 0.5s ease';
            setTimeout(() => notification.remove(), 500);
        }, 4000);
    }
}

// Global functions for backward compatibility
function startSimulation() {
    window.dashboard.startSimulation();
}

function runSimulation() {
    window.dashboard.startSimulation();
}

function switchChart(type) {
    window.dashboard.switchChart(type);
}

function generateDetailedTable() {
    window.dashboard.generateDetailedTable();
}

// Initialize dashboard when page loads
document.addEventListener('DOMContentLoaded', () => {
    window.dashboard = new TradingDashboard();
});

// Add notification styles
const notificationStyles = `
    @keyframes slideIn {
        from {
            transform: translateX(100%);
            opacity: 0;
        }
        to {
            transform: translateX(0);
            opacity: 1;
        }
    }
    
    @keyframes slideOut {
        from {
            transform: translateX(0);
            opacity: 1;
        }
        to {
            transform: translateX(100%);
            opacity: 0;
        }
    }
`;

const styleSheet = document.createElement('style');
styleSheet.textContent = notificationStyles;
document.head.appendChild(styleSheet);
