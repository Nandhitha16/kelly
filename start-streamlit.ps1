# =====================================================
# Kelly Streamlit App - Start Script
# =====================================================

Write-Host ""
Write-Host "╔════════════════════════════════════════════╗" -ForegroundColor Cyan
Write-Host "║   Kelly Streamlit App - Starting...       ║" -ForegroundColor Cyan
Write-Host "╚════════════════════════════════════════════╝" -ForegroundColor Cyan
Write-Host ""

# Check if Python is installed
Write-Host "🔍 Checking for Python..." -ForegroundColor Yellow
try {
    $pythonVersion = python --version 2>&1
    
    if ($pythonVersion -match "Python") {
        Write-Host "✅ $pythonVersion found" -ForegroundColor Green
        Write-Host ""
    } else {
        throw "Python not found"
    }
} catch {
    Write-Host "❌ Python is not installed!" -ForegroundColor Red
    Write-Host ""
    Write-Host "Please install Python from: https://www.python.org/downloads/" -ForegroundColor Yellow
    Write-Host "Download Python 3.8 or higher and check 'Add Python to PATH' during installation." -ForegroundColor Yellow
    Write-Host ""
    Read-Host "Press Enter to exit"
    exit 1
}

# Check if Streamlit is installed
Write-Host "🔍 Checking for Streamlit..." -ForegroundColor Yellow
try {
    $streamlitCheck = python -m streamlit --version 2>&1
    
    if ($streamlitCheck -match "Streamlit") {
        Write-Host "✅ Streamlit is installed" -ForegroundColor Green
        Write-Host ""
    } else {
        throw "Streamlit not found"
    }
} catch {
    Write-Host "⚠️  Streamlit is not installed. Installing now..." -ForegroundColor Yellow
    Write-Host ""
    
    pip install streamlit
    
    if ($LASTEXITCODE -eq 0) {
        Write-Host ""
        Write-Host "✅ Streamlit installed successfully!" -ForegroundColor Green
        Write-Host ""
    } else {
        Write-Host ""
        Write-Host "❌ Failed to install Streamlit!" -ForegroundColor Red
        Write-Host ""
        Read-Host "Press Enter to exit"
        exit 1
    }
}

# Navigate to streamlit-app directory
Write-Host "📁 Navigating to streamlit-app directory..." -ForegroundColor Yellow
Set-Location -Path "streamlit-app"

# Start Streamlit app
Write-Host "🚀 Starting Kelly Streamlit app..." -ForegroundColor Yellow
Write-Host ""
Write-Host "═══════════════════════════════════════════════" -ForegroundColor Cyan
Write-Host ""
Write-Host "The app will open automatically in your browser" -ForegroundColor Green
Write-Host "URL: http://localhost:8501" -ForegroundColor Cyan
Write-Host ""
Write-Host "Press Ctrl+C to stop the server" -ForegroundColor Yellow
Write-Host ""
Write-Host "═══════════════════════════════════════════════" -ForegroundColor Cyan
Write-Host ""

streamlit run app.py
