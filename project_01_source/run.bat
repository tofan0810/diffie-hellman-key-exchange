@echo off
if not exist bin mkdir bin
g++ -std=c++14 -O3 -Wall -Wextra src/main.cpp src/u512.cpp src/dh.cpp lib/fips202/prng.cpp lib/fips202/fips202.c -I src -I lib/fips202 -lbcrypt -o bin/dh.exe
if %errorlevel% neq 0 exit /b %errorlevel%
bin\dh.exe
