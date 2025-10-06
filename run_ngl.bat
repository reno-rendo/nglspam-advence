@echo off
echo Starting NGSPAM...
echo Choose mode:
echo 1. Basic Mode (original)
echo 2. Advanced Mode (with new features)
echo 3. Unified Mode (all features in one file)
echo 4. Unified Mode (Indonesian language)
set /p mode=Enter choice (1, 2, 3, or 4): 

if "%mode%"=="1" (
    echo Running in Basic Mode...
    python ngl.py
) else if "%mode%"=="2" (
    echo Running in Advanced Mode...
    python advanced_ngl.py
) else if "%mode%"=="3" (
    echo Running in Unified Mode...
    python ngl_unified.py
) else (
    echo Running in Unified Mode (Indonesian)...
    python ngl_unified_id.py
)

pause