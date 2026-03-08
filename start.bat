@echo off
:: Study Guide Personal Assistant - Windows Launcher
:: Double-click this file to start the app on Windows
title Study Guide Personal Assistant

echo.
echo ==================================================
echo   Study Guide Personal Assistant - Launcher
echo ==================================================
echo.

:: Check Python
where python >nul 2>&1
if %errorlevel% neq 0 (
    where python3 >nul 2>&1
    if %errorlevel% neq 0 (
        echo [FAIL] Python not found. Install it from https://python.org
        pause
        exit /b 1
    )
    set PYTHON=python3
) else (
    set PYTHON=python
)

:: Run the launcher script
%PYTHON% launcher.py
if %errorlevel% neq 0 (
    echo.
    echo [FAIL] Launcher exited with an error.
    pause
    exit /b 1
)
