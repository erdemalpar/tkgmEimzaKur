import http.server
import socketserver
import json
import platform
import subprocess
import os
import re
import sys

PORT = 8000

class SystemCheckHandler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        if self.path == '/api/check':
            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.end_headers()
            
            report = self.check_system()
            self.wfile.write(json.dumps(report).encode())
        else:
            super().do_GET()

    def check_system(self):
        os_name = platform.system()
        report = {
            "os": os_name,
            "firefox": {"installed": False, "version": None},
            "akis": {"installed": False, "version": None},
            "java": {"installed": False, "version": None},
            "belgenet": {"installed": False, "version": None}
        }

        if os_name == 'Darwin': # macOS
            report = self.check_macos(report)
        elif os_name == 'Windows':
            report = self.check_windows(report)
        
        return report

    def check_macos(self, report):
        # 1. Firefox Check
        # Reads Info.plist for version
        firefox_path = "/Applications/Firefox.app/Contents/Info.plist"
        if os.path.exists(firefox_path):
            try:
                # Simple plist parsing (or use 'defaults read')
                cmd = ["defaults", "read", "/Applications/Firefox.app/Contents/Info", "CFBundleShortVersionString"]
                result = subprocess.run(cmd, capture_output=True, text=True)
                if result.returncode == 0:
                    report["firefox"]["installed"] = True
                    report["firefox"]["version"] = result.stdout.strip()
            except Exception as e:
                print(f"Firefox check error: {e}")

        # 2. Java Check
        try:
            cmd = ["java", "-version"]
            result = subprocess.run(cmd, capture_output=True, text=True)
            # Java outputs to stderr usually: "java version 1.8.0_..."
            output = result.stderr + result.stdout
            if "version" in output:
                report["java"]["installed"] = True
                # Extract version string roughly
                match = re.search(r'version "([^"]+)"', output)
                if match:
                    report["java"]["version"] = match.group(1)
        except:
            pass

        # 3. Akis Check
        # Akis usually installs 'Akis Kart Izleme Araci.app' or libs in /usr/local/lib
        # Checking for the App is safer for version
        akis_app = "/Applications/Akis Kart Izleme Araci.app/Contents/Info.plist"
        if os.path.exists(akis_app):
            try:
                cmd = ["defaults", "read", "/Applications/Akis Kart Izleme Araci.app/Contents/Info", "CFBundleShortVersionString"]
                result = subprocess.run(cmd, capture_output=True, text=True)
                if result.returncode == 0:
                    report["akis"]["installed"] = True
                    report["akis"]["version"] = result.stdout.strip()
                else:
                    report["akis"]["installed"] = True # Present but version unknown
            except:
                pass
        
        # 4. Belgenet Check
        # "TurksatImzaServis" check
        belgenet_path = "/Applications/TurksatImzaServis.app" # Hypothethical standard path
        if os.path.exists(belgenet_path):
             report["belgenet"]["installed"] = True
             report["belgenet"]["version"] = "Kurulu" # Version is harder to extract without plist
        
        return report

    def check_windows(self, report):
        # Helper to run PowerShell for registry checks
        def get_registry_software(name_filter):
            ps_script = f"""
            $paths = @("HKLM:\\Software\\Microsoft\\Windows\\CurrentVersion\\Uninstall\\*", "HKLM:\\Software\\Wow6432Node\\Microsoft\\Windows\\CurrentVersion\\Uninstall\\*")
            Get-ItemProperty $paths -ErrorAction SilentlyContinue | 
            Where-Object {{ $_.DisplayName -like '*{name_filter}*' }} | 
            Select-Object -ExpandProperty DisplayVersion -First 1
            """
            try:
                cmd = ["powershell", "-Command", ps_script]
                result = subprocess.run(cmd, capture_output=True, text=True)
                if result.stdout.strip():
                    return result.stdout.strip()
            except:
                pass
            return None

        # 1. Firefox
        fv = get_registry_software("Mozilla Firefox")
        if fv:
            report["firefox"]["installed"] = True
            report["firefox"]["version"] = fv
        
        # 2. Akis
        av = get_registry_software("Akis")
        if av:
            report["akis"]["installed"] = True
            report["akis"]["version"] = av

        # 3. Belgenet
        bv = get_registry_software("Belgenet") # Often "Belgenet İmza Servisi"
        if bv:
             report["belgenet"]["installed"] = True
             report["belgenet"]["version"] = bv

        # 4. Java
        try:
            cmd = ["java", "-version"]
            result = subprocess.run(cmd, capture_output=True, text=True)
            output = result.stderr + result.stdout
            if "version" in output:
                report["java"]["installed"] = True
                match = re.search(r'version "([^"]+)"', output)
                if match:
                    report["java"]["version"] = match.group(1)
        except:
             # Fallback registry check for Java
             jv = get_registry_software("Java")
             if jv: 
                 report["java"]["installed"] = True
                 report["java"]["version"] = jv

        return report

if __name__ == "__main__":
    print(f"Starting checking server at http://localhost:{PORT}")
    try:
        with socketserver.TCPServer(("", PORT), SystemCheckHandler) as httpd:
            httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nServer stopped.")
