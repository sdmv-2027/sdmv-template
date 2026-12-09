@echo off
rem Activates the SDMV module environment (sdmv) in a Windows Command Prompt.
rem Type  activate_sdmv  in this folder. It looks for Miniforge in the usual places, shared (University) installs first.
rem PowerShell can't run conda's activation script on cluster PCs, so use Command Prompt.

set "SDMV_CONDA="
for %%D in ("C:\Miniforge-all" "%ProgramData%\miniforge3" "%LOCALAPPDATA%\miniforge3" "%USERPROFILE%\miniforge3" "%LOCALAPPDATA%\anaconda3" "%USERPROFILE%\anaconda3") do (
    if not defined SDMV_CONDA if exist "%%~D\envs\sdmv\python.exe" if exist "%%~D\Scripts\activate.bat" set "SDMV_CONDA=%%~D"
)

if not defined SDMV_CONDA (
    echo Could not find the sdmv environment.
    echo   Cluster PC: start Positron from AppsAnywhere and try again.
    echo   Laptop: create it once with  conda env create -f environment.yml  in a Miniforge Prompt.
    exit /b 1
)

call "%SDMV_CONDA%\Scripts\activate.bat" sdmv
echo sdmv environment active (from %SDMV_CONDA%)
set "SDMV_CONDA="
