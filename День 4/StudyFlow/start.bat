@echo off
chcp 65001 >nul
cd /d "%~dp0"
title StudyFlow

where py >nul 2>nul
if errorlevel 1 (
  echo Python Launcher не найден. Установите Python 3.11 или новее с python.org.
  pause
  exit /b 1
)

if not exist ".venv\Scripts\python.exe" (
  echo Создаю виртуальное окружение...
  py -3.12 -m venv .venv 2>nul
  if errorlevel 1 py -m venv .venv
  if errorlevel 1 (
    echo Не удалось создать .venv. Проверьте установку Python.
    pause
    exit /b 1
  )
)

echo Проверяю и устанавливаю зависимости...
".venv\Scripts\python.exe" -m pip install --upgrade pip
if errorlevel 1 (
  echo Не удалось обновить pip. Проверьте интернет и права доступа.
  pause
  exit /b 1
)
".venv\Scripts\python.exe" -m pip install -r requirements.txt
if errorlevel 1 (
  echo Ошибка установки зависимостей. Смотрите текст выше.
  pause
  exit /b 1
)

echo.
echo StudyFlow запускается.
echo Откройте http://127.0.0.1:8000
echo Документация API: http://127.0.0.1:8000/docs
echo Для остановки нажмите Ctrl+C.
echo.
".venv\Scripts\python.exe" -m uvicorn app.main:app --reload
pause
