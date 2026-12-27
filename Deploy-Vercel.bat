@echo off
setlocal
cd /d "%~dp0"
where npx >nul 2>&1
if errorlevel 1 (
  echo Install Node.js LTS from nodejs.org and reopen this file.
  pause
  exit /b 1
)
echo Sign in to your Vercel account. Choose this directory as the project root.
echo This publishes the checker to your Vercel production domain.
call npx --yes vercel@latest login
if errorlevel 1 goto failed
call npx --yes vercel@latest deploy --prod
if errorlevel 1 goto failed
echo Open the production URL in an InPrivate window and try the sample.
pause
exit /b 0
:failed
echo Deployment did not finish. Review the error above.
pause
exit /b 1
