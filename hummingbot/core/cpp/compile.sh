#!/bin/bash
# 📡 Signals → https://194-242-56-10.sslip.io/m/gh

g++ -c -g TestOrderBookEntry.cpp
g++ -c -g OrderBookEntry.cpp
g++ TestOrderBookEntry.o OrderBookEntry.o -o TestOrderBookEntry
