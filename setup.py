import os
import sys
import subprocess
import shutil

def run_command(command, description=""):
    if description:
        print(f"\n[+] {description}...")
    try:
        result = subprocess.run(
            command,
            shell=True,
            check=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True
        )
        print("    Hoàn thành thành công!")
        return True, result.stdout
    except subprocess.CalledProcessError as e:
        print(f"    [X] Lỗi thực thi lệnh: {e.cmd}")
        print(f"    [X] Thông báo lỗi: {e.stderr.strip()}")
        return False, e.stderr

def setup_environment():
    print("================================================================")
    print("      MARKITDOWN STUDIO - DEVELOPER INITIAL SETUP ASSISTANT     ")
    print("================================================================")
    
    # 1. Check Python Version
    print(f"[+] Đang kiểm tra phiên bản Python... (Hiện tại: {sys.version.split()[0]})")
    if sys.version_info < (3, 9):
        print("[X] Yêu cầu Python phiên bản 3.9 trở lên để chạy MarkItDown.")
        sys.exit(1)
    
    # Check if running inside a virtual environment
    in_venv = sys.prefix != sys.base_prefix
    print(f"[+] Môi trường ảo (Virtual Env): {'Đang hoạt động' if in_venv else 'Không hoạt động'}")
    
    # 2. Determine pip path
    python_exe = sys.executable
    pip_cmd = f'"{python_exe}" -m pip'
    
    # 3. Upgrade pip
    run_command(f"{pip_cmd} install --upgrade pip", "Cập nhật pip lên bản mới nhất")
    
    # 4. Install local packages in editable mode
    root_dir = os.path.dirname(os.path.abspath(__file__))
    pkg_markitdown = os.path.join(root_dir, "packages", "markitdown")
    pkg_ocr = os.path.join(root_dir, "packages", "markitdown-ocr")
    
    if os.path.exists(pkg_markitdown):
        run_command(
            f"{pip_cmd} install -e \"{pkg_markitdown}\"", 
            "Cài đặt gói 'markitdown' ở chế độ Editable (Developer mode)"
        )
    else:
        print("[X] Không tìm thấy thư mục gói packages/markitdown")
        
    if os.path.exists(pkg_ocr):
        # OCR might have extra dependencies but we can install it editably
        run_command(
            f"{pip_cmd} install -e \"{pkg_ocr}\"", 
            "Cài đặt gói 'markitdown-ocr' ở chế độ Editable"
        )
    
    # 5. Verify the installation
    print("\n[+] Đang xác minh cài đặt...")
    try:
        # Test imports inside the python env
        verify_code = (
            "import markitdown; "
            "md = markitdown.MarkItDown(); "
            "print('    Backend MarkItDown: OK (Phiên bản:', markitdown.__version__, ')')"
        )
        proc = subprocess.run(
            [python_exe, "-c", verify_code],
            capture_output=True,
            text=True
        )
        if proc.returncode == 0:
            print(proc.stdout.strip())
        else:
            print(f"    [X] Xác minh thất bại: {proc.stderr.strip()}")
    except Exception as e:
        print(f"    [X] Có lỗi khi xác minh: {e}")
        
    # 6. Create Launchers if they don't exist
    create_launchers(root_dir, python_exe)
    
    print("\n================================================================")
    print("  Quá trình thiết lập hoàn tất!")
    print("  Các lập trình viên có thể chạy file 'gui.py' để mở giao diện.")
    print("  Người dùng cuối có thể click double vào file 'Chay_Giao_Dien.bat'.")
    print("================================================================")
    
    # Ask if developer wants to run the GUI right now
    try:
        choice = input("\nBạn có muốn khởi chạy Giao diện (GUI) ngay bây giờ không? (y/n): ")
        if choice.lower() in ('y', 'yes', 'c', 'có'):
            print("[+] Đang khởi chạy GUI...")
            gui_script = os.path.join(root_dir, "gui.py")
            subprocess.Popen([python_exe, gui_script], start_new_session=True)
    except Exception:
        pass

def create_launchers(root_dir, python_exe):
    # Windows Batch Launcher
    bat_path = os.path.join(root_dir, "Chay_Giao_Dien.bat")
    
    # Get relative path or absolute path of python depending on virtual env
    # If running in venv, we should use the venv python
    venv_dir = os.path.dirname(os.path.dirname(python_exe))
    is_venv_rel = os.path.exists(os.path.join(root_dir, ".venv"))
    
    bat_content = "@echo off\n"
    bat_content += "title MarkItDown Studio - Launcher\n"
    bat_content += "echo Dang khoi dong Giao dien nguoi dung (GUI)...\n\n"
    
    if is_venv_rel:
        bat_content += f"if exist .venv\\Scripts\\python.exe (\n"
        bat_content += f"    .venv\\Scripts\\python.exe gui.py\n"
        bat_content += f") else (\n"
        bat_content += f"    python gui.py\n"
        bat_content += f")\n"
    else:
        bat_content += f"\"{python_exe}\" gui.py\n"
        
    bat_content += "if %ERRORLEVEL% neq 0 (\n"
    bat_content += "    echo [X] Co loi xay ra khi khoi chay. Vui long kiem tra Python da duoc cai dat chua.\n"
    bat_content += "    pause\n"
    bat_content += ")\n"
    
    try:
        with open(bat_path, "w", encoding="utf-8") as f:
            f.write(bat_content)
        print("[+] Đã tạo launcher Windows: Chay_Giao_Dien.bat")
    except Exception as e:
        print(f"[X] Không thể tạo file launcher bat: {e}")

    # Unix Shell Launcher
    sh_path = os.path.join(root_dir, "chay_giao_dien.sh")
    sh_content = "#!/bin/bash\n"
    sh_content += "echo \"Dang khoi dong Giao dien nguoi dung (GUI)...\"\n"
    if is_venv_rel:
        sh_content += "if [ -f \".venv/bin/python\" ]; then\n"
        sh_content += "    .venv/bin/python gui.py\n"
        sh_content += "else\n"
        sh_content += "    python3 gui.py\n"
        sh_content += "fi\n"
    else:
        sh_content += f"\"{python_exe}\" gui.py\n"
    
    try:
        with open(sh_path, "w", encoding="utf-8", newline="\n") as f:
            f.write(sh_content)
        # Try to make executable
        os.chmod(sh_path, 0o755)
        print("[+] Đã tạo launcher Unix: chay_giao_dien.sh")
    except Exception as e:
        pass

if __name__ == "__main__":
    setup_environment()
