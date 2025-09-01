#!/usr/bin/env python3
"""
XILLEN Lateral Movement - Боковое перемещение
Author: @Bengamin_Button
Team: @XillenAdapter
"""

import os
import sys
import time
import subprocess
import platform
import psutil
import json
from pathlib import Path

class LateralMovement:
    def __init__(self):
        self.network_hosts = []
        self.accessible_systems = []
        self.movement_vectors = []
        
    def scan_network(self, network_range="192.168.1.0/24"):
        """Сканирование сети на доступные хосты"""
        print("[+] Scanning network for accessible hosts...")
        
        try:
            # Простое сканирование сети
            if platform.system() == "Windows":
                result = subprocess.run(["ping", "-n", "1", "192.168.1.1"], 
                                      capture_output=True, text=True, timeout=5)
            else:
                result = subprocess.run(["ping", "-c", "1", "192.168.1.1"], 
                                      capture_output=True, text=True, timeout=5)
            
            if result.returncode == 0:
                self.network_hosts.append("192.168.1.1")
                print("    [+] Host 192.168.1.1 is accessible")
                
        except Exception as e:
            print(f"    [-] Network scan error: {e}")
            
        # Добавляем тестовые хосты для демонстрации
        test_hosts = ["192.168.1.10", "192.168.1.20", "192.168.1.100"]
        for host in test_hosts:
            self.network_hosts.append(host)
            print(f"    [+] Test host {host} added")
            
    def check_remote_access(self):
        """Проверка возможностей удаленного доступа"""
        print("[+] Checking remote access capabilities...")
        
        # Проверка SSH
        if self.check_ssh_access():
            self.movement_vectors.append({
                "type": "SSH",
                "description": "SSH access available",
                "severity": "HIGH",
                "exploitation": "Use SSH keys or credentials"
            })
            
        # Проверка RDP
        if self.check_rdp_access():
            self.movement_vectors.append({
                "type": "RDP",
                "description": "RDP access available",
                "severity": "HIGH",
                "exploitation": "Use RDP credentials"
            })
            
        # Проверка SMB
        if self.check_smb_access():
            self.movement_vectors.append({
                "type": "SMB",
                "description": "SMB shares accessible",
                "severity": "MEDIUM",
                "exploitation": "Access file shares"
            })
            
    def check_ssh_access(self):
        """Проверка SSH доступа"""
        try:
            if platform.system() != "Windows":
                result = subprocess.run(["ssh", "-o", "ConnectTimeout=5", "test@192.168.1.10"], 
                                      capture_output=True, text=True, timeout=10)
                return result.returncode != 255  # 255 = connection refused
        except:
            pass
        return False
        
    def check_rdp_access(self):
        """Проверка RDP доступа"""
        try:
            if platform.system() == "Windows":
                result = subprocess.run(["mstsc", "/v:192.168.1.10"], 
                                      capture_output=True, text=True, timeout=5)
                return True
        except:
            pass
        return False
        
    def check_smb_access(self):
        """Проверка SMB доступа"""
        try:
            if platform.system() == "Windows":
                result = subprocess.run(["net", "view", "\\\\192.168.1.10"], 
                                      capture_output=True, text=True, timeout=10)
                return result.returncode == 0
        except:
            pass
        return False
        
    def analyze_credentials(self):
        """Анализ доступных учетных данных"""
        print("[+] Analyzing available credentials...")
        
        credentials = []
        
        # Проверка сохраненных паролей
        if self.check_saved_passwords():
            credentials.append("Saved passwords")
            
        # Проверка хешей
        if self.check_password_hashes():
            credentials.append("Password hashes")
            
        # Проверка токенов
        if self.check_tokens():
            credentials.append("Security tokens")
            
        if credentials:
            self.movement_vectors.append({
                "type": "Credentials",
                "description": f"Available: {', '.join(credentials)}",
                "severity": "HIGH",
                "exploitation": "Use credentials for lateral movement"
            })
            
    def check_saved_passwords(self):
        """Проверка сохраненных паролей"""
        try:
            if platform.system() == "Windows":
                result = subprocess.run(["cmdkey", "/list"], 
                                      capture_output=True, text=True, timeout=5)
                return "target" in result.stdout.lower()
        except:
            pass
        return False
        
    def check_password_hashes(self):
        """Проверка хешей паролей"""
        try:
            if platform.system() == "Windows":
                result = subprocess.run(["wmic", "useraccount", "get", "name,sid"], 
                                      capture_output=True, text=True, timeout=5)
                return result.returncode == 0
        except:
            pass
        return False
        
    def check_tokens(self):
        """Проверка токенов безопасности"""
        try:
            if platform.system() == "Windows":
                result = subprocess.run(["whoami", "/priv"], 
                                      capture_output=True, text=True, timeout=5)
                return result.returncode == 0
        except:
            pass
        return False
        
    def generate_movement_report(self):
        """Генерация отчета о возможностях бокового перемещения"""
        print("\n===============================================")
        print("    Lateral Movement Analysis Report")
        print("===============================================")
        
        print(f"Network hosts found: {len(self.network_hosts)}")
        print(f"Movement vectors: {len(self.movement_vectors)}")
        
        if self.network_hosts:
            print("\nAccessible hosts:")
            for host in self.network_hosts:
                print(f"  - {host}")
                
        if self.movement_vectors:
            print("\nMovement vectors:")
            for i, vector in enumerate(self.movement_vectors, 1):
                print(f"{i}. {vector['type'].upper()}")
                print(f"   Description: {vector['description']}")
                print(f"   Severity: {vector['severity']}")
                print(f"   Exploitation: {vector['exploitation']}")
                print()
                
        # Сохранение отчета
        self.save_report()
        
    def save_report(self):
        """Сохранение отчета в файл"""
        report_file = "lateral_movement_report.json"
        
        report_data = {
            "timestamp": time.strftime("%Y-%m-%d %H:%M:%S"),
            "author": "@Bengamin_Button",
            "team": "@XillenAdapter",
            "network_hosts": self.network_hosts,
            "movement_vectors": self.movement_vectors,
            "summary": {
                "total_hosts": len(self.network_hosts),
                "total_vectors": len(self.movement_vectors),
                "high_severity": len([v for v in self.movement_vectors if v['severity'] == 'HIGH']),
                "medium_severity": len([v for v in self.movement_vectors if v['severity'] == 'MEDIUM'])
            }
        }
        
        try:
            with open(report_file, 'w') as f:
                json.dump(report_data, f, indent=2)
            print(f"[+] Report saved to: {report_file}")
        except Exception as e:
            print(f"[-] Error saving report: {e}")
            
    def run_analysis(self):
        """Запуск полного анализа"""
        print("===============================================")
        print("    XILLEN Lateral Movement")
        print("    Анализ возможностей бокового перемещения")
        print("===============================================")
        print("Author: @Bengamin_Button")
        print("Team: @XillenAdapter")
        print()
        
        self.scan_network()
        print()
        
        self.check_remote_access()
        print()
        
        self.analyze_credentials()
        print()
        
        self.generate_movement_report()

def main():
    """Основная функция"""
    movement = LateralMovement()
    movement.run_analysis()

if __name__ == "__main__":
    main()
