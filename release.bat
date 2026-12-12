@echo off
if "%~1"=="" goto :usage
if not "%2"=="" goto :usage
cls & python finish.py & gh release create v%1% "finish.dxf#A 2-D drawing file suitable for CNC machines or laser cutters" "finish.svg#A vector file suitable for multiline braille equipment or viewing in a web browser" "finish_bat.step#A 3-D file suitable for 3-D printing or submitting to a manufacturer"
exit /b %errorlevel%

:usage
echo Usage: %~nx0 ^<version^>
exit /b 1
