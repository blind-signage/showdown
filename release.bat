@echo off
cls & python finish.py & gh release create v%1% "finish.dxf#A 2-D drawing file suitable for CNC machines or laser cutters" "finish.svg#A vector file suitable for multiline braille equipment or viewing in a web browser" "finish_bat.step#A 3-D file suitable for 3-D printing or submitting to a manufacturer"
