# CTV Ad Validation Automation (Web + API + Load Testing)


This project simulates a real Connected TV (CTV) Ad Playback and tests the Quality of Ad Experience using  
UI Automation, API Functional Testing, and Performance Testing.


#  Objectives

Validate Ad playback UI (Play, Pause, Metadata load)  
Test API reliability & SLA for ad delivery response  
Load test API under simulated traffic  
Provide measurable quality results for AdTech environments  

#  Tech Stack

| Layer | Tool |
|------|------|
| UI Automation | Selenium + Python |
| API Testing | Python `requests` |
| Performance Testing | Apache JMeter |
| Reporting | Screenshots + CLI logs |

---

#  Features Tested

| Test Type | What is Validated? | Status |
|----------|-------------------|--------|
| UI Test (CTV Ad Player UI) | Video element, metadata, play/pause actions | ✅ Passed |
| API Functional Test | Status code, JSON structure, SLA <= 2s | ✅ Passed |
| Load Testing (50 users x 5 loops) | Throughput, error %, response time | ✅ Passed |


#  Test Scenarios

# UI Scenarios (Selenium)
- Page loads successfully
- Video duration > 0 (metadata)
- Play button starts playback
- Pause button stops playback

# API Scenarios (Python)
- HTTP 200 validation
- JSON key validation
- SLA validation (under 2000ms)
- Retry logic for real-world network behavior

# Load Test (JMeter)
- 50 concurrent users
- 10s ramp-up
- 250 total requests
- Error % = **0.00%**

#  Test Results (Screenshots)

### ✔ UI Automation Success
`/screenshots/ui-test-pass.png`

### ✔ CTV Ad Player UI
`/screenshots/ad-player-ui.png`

### ✔ API Test Success
`/screenshots/api-test-pass.png`

### ✔ Load Test Summary Report
`/screenshots/jmeter-summary.png`


![alt text](image.png)
![alt text](image-1.png)