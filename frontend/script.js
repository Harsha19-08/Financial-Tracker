// Initialize AOS (Animate On Scroll)
AOS.init({
    duration: 800,
    easing: 'ease-in-out',
    once: true
});

// Sample data for demonstration
const sampleData = {
    dailyPerformance: [
        { day: 1, value: 50000, cash: 0, profit: 0, profitPct: 0, trades: 5, topAsset: 'ICICI Bank' },
        { day: 2, value: 51200, cash: 0, profit: 1200, profitPct: 2.4, trades: 3, topAsset: 'ICICI Bank' },
        { day: 3, value: 52800, cash: 0, profit: 2800, profitPct: 5.6, trades: 4, topAsset: 'BPCL' },
        { day: 4, value: 51900, cash: 0, profit: 1900, profitPct: 3.8, trades: 2, topAsset: 'Bharti Airtel' },
        { day: 5, value: 53500, cash: 0, profit: 3500, profitPct: 7.0, trades: 6, topAsset: 'Asian Paints' },
        { day: 6, value: 54200, cash: 0, profit: 4200, profitPct: 8.4, trades: 1, topAsset: 'Asian Paints' },
        { day: 7, value: 55100, cash: 0, profit: 5100, profitPct: 10.2, trades: 3, topAsset: 'Divi\'s Lab' },
        { day: 8, value: 54800, cash: 0, profit: 4800, profitPct: 9.6, trades: 2, topAsset: 'ICICI Bank' },
        { day: 9, value: 56200, cash: 0, profit: 6200, profitPct: 12.4, trades: 4, topAsset: 'ICICI Bank' },
        { day: 10, value: 57500, cash: 0, profit: 7500, profitPct: 15.0, trades: 3, topAsset: 'ICICI Bank' }
    ],
    topHoldings: [
        { name: 'ICICI Bank Limited', symbol: 'ICICIBANK.NS', amount: '₹18,500', change: '+12.5%', positive: true },
        { name: 'Bharti Airtel Limited', symbol: 'BHARTIARTL.NS', amount: '₹15,200', change: '+8.3%', positive: true },
        { name: 'Asian Paints Limited', symbol: 'ASIANPAINT.NS', amount: '₹12,800', change: '+6.7%', positive: true },
        { name: 'BPCL', symbol: 'BPCL.NS', amount: '₹8,900', change: '+4.2%', positive: true },
        { name: 'Divi\'s Laboratories', symbol: 'DIVISLAB.NS', amount: '₹6,100', change: '-1.5%', positive: false }
    ],
    aiInsights: [
        {
            title: "Optimal Asset Allocation",
            description: "The AI system identified ICICI Bank as the top performer with strong momentum indicators and excellent Sharpe ratio of 0.084. Current allocation shows optimal diversification across financial and industrial sectors."
        },
        {
            title: "Risk Management Success",
            description: "Portfolio volatility maintained within acceptable limits through intelligent position sizing. Dynamic rebalancing every 3 days prevented overexposure to any single asset class."
        },
        {
            title: "Market Trend Analysis",
            description: "Real-time analysis of 50+ assets enabled quick adaptation to market changes. The system successfully avoided underperforming assets while concentrating on momentum leaders."
        },
        {
            title: "Performance Outlook",
            description: "Based on current trends and AI analysis, the portfolio shows strong potential for continued growth. Recommendation: maintain current allocation with minor adjustments to capitalize on emerging opportunities."
        }
    ]
};

// Initialize charts
let heroChart, portfolioChart;

// Hero Chart
function initHeroChart() {
    const ctx = document.getElementById('heroChart').getContext('2d');
    const gradient = ctx.createLinearGradient(0, 0, 0, 400);
    gradient.addColorStop(0, 'rgba(255, 215, 0, 0.8)');
    gradient.addColorStop(1, 'rgba(255, 215, 0, 0.1)');

    heroChart = new Chart(ctx, {
        type: 'line',
        data: {
            labels: ['Day 1', 'Day 2', 'Day 3', 'Day 4', 'Day 5', 'Day 6', 'Day 7', 'Day 8', 'Day 9', 'Day 10'],
            datasets: [{
                label: 'Portfolio Value',
                data: sampleData.dailyPerformance.map(d => d.value),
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
                legend: {
                    display: false
                }
            },
            scales: {
                x: {
                    grid: {
                        display: false
                    },
                    ticks: {
                        color: '#fff'
                    }
                },
                y: {
                    grid: {
                        color: 'rgba(255, 255, 255, 0.1)'
                    },
                    ticks: {
                        color: '#fff',
                        callback: function(value) {
                            return '₹' + (value / 1000) + 'K';
                        }
                    }
                }
            },
            elements: {
                point: {
                    hoverRadius: 8
                }
            }
        }
    });
}

// Portfolio Chart
function initPortfolioChart() {
    const ctx = document.getElementById('portfolioChart').getContext('2d');
    
    portfolioChart = new Chart(ctx, {
        type: 'line',
        data: {
            labels: sampleData.dailyPerformance.map(d => `Day ${d.day}`),
            datasets: [{
                label: 'Portfolio Value (₹)',
                data: sampleData.dailyPerformance.map(d => d.value),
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
            plugins: {
                legend: {
                    display: false
                }
            },
            scales: {
                x: {
                    grid: {
                        display: false
                    }
                },
                y: {
                    grid: {
                        color: 'rgba(0, 0, 0, 0.1)'
                    },
                    ticks: {
                        callback: function(value) {
                            return '₹' + (value / 1000) + 'K';
                        }
                    }
                }
            }
        }
    });
}

// Switch chart view
function switchChart(type) {
    const buttons = document.querySelectorAll('.chart-btn');
    buttons.forEach(btn => btn.classList.remove('active'));
    event.target.classList.add('active');

    if (type === 'return') {
        portfolioChart.data.datasets[0].data = sampleData.dailyPerformance.map(d => d.profitPct);
        portfolioChart.data.datasets[0].label = 'Return (%)';
        portfolioChart.options.scales.y.ticks.callback = function(value) {
            return value + '%';
        };
    } else {
        portfolioChart.data.datasets[0].data = sampleData.dailyPerformance.map(d => d.value);
        portfolioChart.data.datasets[0].label = 'Portfolio Value (₹)';
        portfolioChart.options.scales.y.ticks.callback = function(value) {
            return '₹' + (value / 1000) + 'K';
        };
    }
    
    portfolioChart.update('active');
}

// Start simulation
function startSimulation() {
    document.getElementById('simulation').scrollIntoView({ behavior: 'smooth' });
}

// Run simulation
async function runSimulation() {
    const investment = document.getElementById('investment').value;
    const duration = document.getElementById('duration').value;
    
    // Show progress
    document.getElementById('progressContainer').style.display = 'flex';
    document.getElementById('liveUpdates').style.display = 'block';
    
    // Simulate progress steps
    await simulateProgress();
    
    // Update portfolio summary
    updatePortfolioSummary(investment);
    
    // Populate holdings
    populateHoldings();
    
    // Populate AI insights
    populateAIInsights();
}

// Simulate progress
async function simulateProgress() {
    const steps = document.querySelectorAll('.progress-step');
    const updates = document.getElementById('updatesFeed');
    
    const progressUpdates = [
        "🔍 Discovering top 20 cryptocurrencies using Binance API...",
        "📊 Fetching 30 Indian stocks from NSE/Yahoo Finance...",
        "✅ Found 50 promising assets for analysis",
        "🧠 Calculating Sharpe ratios and momentum indicators...",
        "📈 Performing technical analysis on historical data...",
        "🎯 Ranking assets by investment potential...",
        "⚡ Executing intelligent trading decisions...",
        "💼 Optimizing portfolio allocation...",
        "📝 Recording trade history and performance metrics...",
        "🏆 Simulation complete! Generating final report..."
    ];
    
    for (let i = 0; i < steps.length; i++) {
        // Update progress step
        steps[i].classList.add('active');
        
        // Add multiple updates for each step
        const stepUpdates = progressUpdates.slice(i * 2, (i + 1) * 2 + 1);
        
        for (const update of stepUpdates) {
            if (update) {
                addUpdate(updates, update);
                await delay(800);
            }
        }
        
        steps[i].classList.remove('active');
        steps[i].classList.add('completed');
        await delay(500);
    }
}

// Add update to feed
function addUpdate(container, message) {
    const updateItem = document.createElement('div');
    updateItem.className = 'update-item';
    updateItem.textContent = message;
    container.appendChild(updateItem);
    container.scrollTop = container.scrollHeight;
}

// Delay function
function delay(ms) {
    return new Promise(resolve => setTimeout(resolve, ms));
}

// Update portfolio summary
function updatePortfolioSummary(investment) {
    const finalData = sampleData.dailyPerformance[sampleData.dailyPerformance.length - 1];
    const scaleFactor = investment / 50000; // Scale based on investment amount
    
    document.getElementById('initialInvestment').textContent = `₹${parseInt(investment).toLocaleString()}`;
    document.getElementById('currentValue').textContent = `₹${Math.round(finalData.value * scaleFactor).toLocaleString()}`;
    
    const totalReturn = Math.round((finalData.value - 50000) * scaleFactor);
    const returnPct = ((finalData.value - 50000) / 50000 * 100).toFixed(1);
    
    document.getElementById('totalReturn').textContent = `+₹${totalReturn.toLocaleString()} (${returnPct}%)`;
    document.getElementById('totalReturn').className = totalReturn > 0 ? 'stat-value positive' : 'stat-value negative';
}

// Populate holdings
function populateHoldings() {
    const holdingsList = document.getElementById('holdingsList');
    holdingsList.innerHTML = '';
    
    sampleData.topHoldings.forEach(holding => {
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

// Populate AI insights
function populateAIInsights() {
    const insightsContent = document.getElementById('insightsContent');
    insightsContent.innerHTML = '';
    
    sampleData.aiInsights.forEach(insight => {
        const insightItem = document.createElement('div');
        insightItem.className = 'insight-item';
        insightItem.innerHTML = `
            <div class="insight-title">${insight.title}</div>
            <div class="insight-description">${insight.description}</div>
        `;
        insightsContent.appendChild(insightItem);
    });
}

// Generate detailed table
function generateDetailedTable() {
    const tableContainer = document.getElementById('tableContainer');
    
    // Show loading
    tableContainer.innerHTML = '<div style="text-align: center; padding: 20px;"><div class="loading"></div> Generating table...</div>';
    
    setTimeout(() => {
        const table = document.createElement('table');
        table.className = 'performance-table';
        
        // Create header
        const header = table.createTHead();
        const headerRow = header.insertRow();
        ['Day', 'Portfolio Value', 'Cash', 'Profit', 'Profit %', 'Trades', 'AI Top Pick'].forEach(text => {
            const th = document.createElement('th');
            th.textContent = text;
            headerRow.appendChild(th);
        });
        
        // Create body
        const tbody = table.createTBody();
        sampleData.dailyPerformance.forEach(data => {
            const row = tbody.insertRow();
            row.innerHTML = `
                <td>${data.day}</td>
                <td>₹${data.value.toLocaleString()}</td>
                <td>₹${data.cash.toLocaleString()}</td>
                <td class="${data.profit >= 0 ? 'positive' : 'negative'}">₹${Math.abs(data.profit).toLocaleString()}</td>
                <td class="${data.profitPct >= 0 ? 'positive' : 'negative'}">${data.profitPct >= 0 ? '+' : ''}${data.profitPct}%</td>
                <td>${data.trades}</td>
                <td>${data.topAsset}</td>
            `;
        });
        
        tableContainer.innerHTML = '';
        tableContainer.appendChild(table);
    }, 1500);
}

// Smooth scrolling for navigation
document.querySelectorAll('.nav-link').forEach(link => {
    link.addEventListener('click', function(e) {
        e.preventDefault();
        const targetId = this.getAttribute('href');
        const targetSection = document.querySelector(targetId);
        if (targetSection) {
            targetSection.scrollIntoView({ behavior: 'smooth' });
        }
    });
});

// Navbar scroll effect
window.addEventListener('scroll', function() {
    const navbar = document.querySelector('.navbar');
    if (window.scrollY > 100) {
        navbar.style.background = 'rgba(255, 255, 255, 0.98)';
        navbar.style.boxShadow = '0 2px 20px rgba(0, 0, 0, 0.1)';
    } else {
        navbar.style.background = 'rgba(255, 255, 255, 0.95)';
        navbar.style.boxShadow = 'none';
    }
});

// Initialize charts when page loads
document.addEventListener('DOMContentLoaded', function() {
    initHeroChart();
    initPortfolioChart();
    
    // Populate initial data
    updatePortfolioSummary(100000);
    populateHoldings();
    populateAIInsights();
});

// Add interactive animations
function addInteractiveEffects() {
    // Hover effects for cards
    const cards = document.querySelectorAll('.stat-card, .portfolio-card, .analytics-card');
    cards.forEach(card => {
        card.addEventListener('mouseenter', function() {
            this.style.transform = 'translateY(-8px) scale(1.02)';
        });
        
        card.addEventListener('mouseleave', function() {
            this.style.transform = 'translateY(0) scale(1)';
        });
    });
    
    // Parallax effect for hero section
    window.addEventListener('scroll', function() {
        const scrolled = window.pageYOffset;
        const hero = document.querySelector('.hero');
        if (hero) {
            hero.style.transform = `translateY(${scrolled * 0.5}px)`;
        }
    });
}

// Call interactive effects
addInteractiveEffects();

// Real-time data simulation (for demo purposes)
function simulateRealTimeData() {
    setInterval(() => {
        // Simulate small price movements
        const lastData = sampleData.dailyPerformance[sampleData.dailyPerformance.length - 1];
        const variation = (Math.random() - 0.5) * 1000; // ±500 variation
        const newValue = Math.max(lastData.value + variation, lastData.value * 0.95);
        
        // Update current value display
        const currentValueEl = document.getElementById('currentValue');
        if (currentValueEl) {
            currentValueEl.textContent = `₹${Math.round(newValue).toLocaleString()}`;
        }
    }, 5000); // Update every 5 seconds
}

// Start real-time simulation
simulateRealTimeData();

// Export functions for potential Python integration
window.tradingDashboard = {
    runSimulation,
    updatePortfolioSummary,
    generateDetailedTable,
    populateHoldings,
    populateAIInsights
};
