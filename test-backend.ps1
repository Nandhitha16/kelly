# =====================================================
# Kelly Backend - Quick Test Script
# =====================================================

Write-Host ""
Write-Host "╔════════════════════════════════════════════╗" -ForegroundColor Cyan
Write-Host "║      Testing Kelly Backend API             ║" -ForegroundColor Cyan
Write-Host "╚════════════════════════════════════════════╝" -ForegroundColor Cyan
Write-Host ""

$baseUrl = "http://localhost:3001"

# Test 1: Health Check
Write-Host "🏥 Test 1: Health Check" -ForegroundColor Yellow
try {
    $response = Invoke-RestMethod -Uri "$baseUrl/api/health" -Method Get
    Write-Host "✅ Health check passed!" -ForegroundColor Green
    Write-Host "   Status: $($response.status)" -ForegroundColor Gray
    Write-Host ""
} catch {
    Write-Host "❌ Health check failed!" -ForegroundColor Red
    Write-Host "   Make sure the backend server is running on port 3001" -ForegroundColor Yellow
    Write-Host ""
    exit 1
}

# Test 2: Get Greeting
Write-Host "👋 Test 2: Get Greeting" -ForegroundColor Yellow
try {
    $response = Invoke-RestMethod -Uri "$baseUrl/api/greeting" -Method Get
    Write-Host "✅ Greeting received!" -ForegroundColor Green
    Write-Host "   Preview: $($response.content.Substring(0, 50))..." -ForegroundColor Gray
    Write-Host ""
} catch {
    Write-Host "❌ Failed to get greeting!" -ForegroundColor Red
    Write-Host ""
}

# Test 3: Get Topics
Write-Host "📚 Test 3: Get Topics" -ForegroundColor Yellow
try {
    $response = Invoke-RestMethod -Uri "$baseUrl/api/topics" -Method Get
    Write-Host "✅ Topics received!" -ForegroundColor Green
    Write-Host "   Available topics: $($response.topics.Count)" -ForegroundColor Gray
    foreach ($topic in $response.topics) {
        Write-Host "   - $($topic.name)" -ForegroundColor Gray
    }
    Write-Host ""
} catch {
    Write-Host "❌ Failed to get topics!" -ForegroundColor Red
    Write-Host ""
}

# Test 4: Chat Message
Write-Host "💬 Test 4: Send Chat Message" -ForegroundColor Yellow
try {
    $body = @{
        message = "Will AI take my job?"
    } | ConvertTo-Json
    
    Write-Host "   Sending: 'Will AI take my job?'" -ForegroundColor Gray
    $response = Invoke-RestMethod -Uri "$baseUrl/api/chat" -Method Post -Body $body -ContentType "application/json"
    Write-Host "✅ Response received!" -ForegroundColor Green
    Write-Host "   Response length: $($response.content.Length) characters" -ForegroundColor Gray
    Write-Host ""
    Write-Host "   Kelly's Response:" -ForegroundColor Cyan
    Write-Host "   ─────────────────" -ForegroundColor Cyan
    Write-Host $response.content -ForegroundColor White
    Write-Host ""
} catch {
    Write-Host "❌ Failed to send chat message!" -ForegroundColor Red
    Write-Host ""
}

# Test 5: Get Specific Poem
Write-Host "📖 Test 5: Get Specific Poem (AGI)" -ForegroundColor Yellow
try {
    $response = Invoke-RestMethod -Uri "$baseUrl/api/poem/agi" -Method Get
    Write-Host "✅ Poem received!" -ForegroundColor Green
    Write-Host "   Topic: $($response.topic)" -ForegroundColor Gray
    Write-Host "   Preview: $($response.content.Substring(0, 100))..." -ForegroundColor Gray
    Write-Host ""
} catch {
    Write-Host "❌ Failed to get poem!" -ForegroundColor Red
    Write-Host ""
}

Write-Host "═══════════════════════════════════════════════" -ForegroundColor Cyan
Write-Host "🎉 All tests completed!" -ForegroundColor Green
Write-Host "═══════════════════════════════════════════════" -ForegroundColor Cyan
Write-Host ""
