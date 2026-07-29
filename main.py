#!/usr/bin/env python3
"""
KENOBE - Ruijie Voucher Scanner v6.0
Usage: python3 main.py
"""

import sys
import subprocess
import os

def check_dependencies():
    """Check and install required dependencies"""
    deps = ['aiohttp', 'opencv-python-headless', 'ddddocr', 'numpy', 'requests', 'urllib3']
    
    print("=" * 50)
    print("  KENOBE - Ruijie Voucher Scanner v6.0")
    print("=" * 50)
    print()
    
    for dep in deps:
        try:
            __import__(dep.replace('-', '_').replace('opencv-python-headless', 'cv2').replace('ddddocr', 'ddddocr'))
            print(f"  [OK] {dep}")
        except ImportError:
            print(f"  [..] Installing {dep}...")
            try:
                subprocess.check_call([sys.executable, '-m', 'pip', 'install', dep], 
                                      stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                print(f"  [OK] {dep} (installed)")
            except:
                print(f"  [FAIL] Could not install {dep}")
                print(f"       Run manually: pip install {dep}")
    
    print()

def main():
    # Add current directory to path for .so import
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    
    # Check Python version
    if sys.version_info < (3, 13):
        print(f"[ERROR] Python 3.13+ required. You have {sys.version}")
        print("        Install: sudo apt install python3.13")
        sys.exit(1)
    
    check_dependencies()
    
    try:
        import kenobe
        kenobe.run()
    except SystemExit:
        raise
    except ImportError as e:
        print(f"[ERROR] Could not load kenobe.so: {e}")
        print("        Make sure kenobe.so is in the same directory.")
        sys.exit(1)
    except KeyboardInterrupt:
        print("\n[*] Interrupted. Goodbye!")
    except Exception as e:
        print(f"[ERROR] {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
