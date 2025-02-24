#!/bin/bash

if ($args.Count -eq 0) {
    Write-Host "Użycie: $PSCommandPath {start|stop|restart|status}"
    exit 1
}

$action = $args[0]

switch ($action) {
    "start" {
        Write-Host "Uruchamianie MySQL..."
        Start-Service -Name MySQL80
    }
    "stop" {
        Write-Host "Zatrzymywanie MySQL..."
        Stop-Service -Name MySQL80
    }
    "restart" {
        Write-Host "Restartowanie MySQL..."
        Restart-Service -Name MySQL80
    }
    "status" {
        Write-Host "Status MySQL:"
        Get-Service -Name MySQL80
    }
    default {
        Write-Host "Nieznana komenda. Użycie: $PSCommandPath {start|stop|restart|status}"
        exit 1
    }
}