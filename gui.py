import os
import sys
import threading
import tkinter as tk
from tkinter import filedialog, messagebox, ttk
import tkinter.font as tkfont
import webbrowser
from pathlib import Path

# Add package paths to sys.path to ensure we can import markitdown if not globally installed
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "packages", "markitdown", "src"))

try:
    from markitdown import MarkItDown
    MARKITDOWN_AVAILABLE = True
except ImportError:
    MARKITDOWN_AVAILABLE = False


class MarkItDownGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("MarkItDown Studio - Premium Document Converter")
        self.root.geometry("850x720")
        self.root.minsize(800, 660)
        
        # Center the window
        self.center_window(850, 720)
        
        # Color Scheme (Modern Dark Theme - Catppuccin Mocha inspired)
        self.colors = {
            "bg_main": "#1e1e2e",      # Deep dark blue-gray
            "bg_card": "#252538",      # Card background
            "bg_dark": "#11111b",      # Deeper dark for preview/inputs
            "text_main": "#cdd6f4",    # Off-white primary text
            "text_muted": "#a6adc8",   # Muted gray text
            "accent_blue": "#89b4fa",  # Pastel blue for accents/buttons
            "accent_green": "#a6e3a1", # Pastel green for success
            "accent_red": "#f38ba8",   # Pastel red for errors
            "border": "#45475a",       # Border color
            "hover_blue": "#b4befe",   # Light blue hover
            "hover_card": "#313244",   # Card hover
        }
        
        self.root.configure(bg=self.colors["bg_main"])
        
        # Initialize Variables
        self.selected_file_path = None
        self.output_directory = None
        self.is_converting = False
        self.converted_markdown = ""
        self.output_file_path = None
        
        # Setup fonts
        self.setup_fonts()
        
        # Build UI Components
        self.create_layout()
        
        # Verify markitdown backend
        self.check_backend()

    def center_window(self, width, height):
        screen_width = self.root.winfo_screenwidth()
        screen_height = self.root.winfo_screenheight()
        x = (screen_width - width) // 2
        y = (screen_height - height) // 2
        self.root.geometry(f"{width}x{height}+{x}+{y}")

    def setup_fonts(self):
        # We try to use Segoe UI (Windows standard), Helvetica, or standard Arial
        family = "Segoe UI"
        self.font_title = tkfont.Font(family=family, size=18, weight="bold")
        self.font_subtitle = tkfont.Font(family=family, size=10, weight="normal")
        self.font_header = tkfont.Font(family=family, size=12, weight="bold")
        self.font_body = tkfont.Font(family=family, size=10, weight="normal")
        self.font_body_bold = tkfont.Font(family=family, size=10, weight="bold")
        self.font_code = tkfont.Font(family="Consolas", size=10, weight="normal")
        self.font_button = tkfont.Font(family=family, size=11, weight="bold")

    def check_backend(self):
        if not MARKITDOWN_AVAILABLE:
            messagebox.showerror(
                "Lỗi Hệ Thống / Dependency Error",
                "Không tìm thấy thư viện 'markitdown' trong môi trường Python hiện tại.\n\n"
                "Vui lòng chạy file setup.py hoặc file setup batch trước để cài đặt đầy đủ các thư viện cần thiết."
            )
            self.update_status("Chưa cài đặt thư viện backend!", self.colors["accent_red"])

    def create_layout(self):
        # Top Header Banner
        header_frame = tk.Frame(self.root, bg=self.colors["bg_card"], height=80)
        header_frame.pack(fill="x", side="top", ipady=10)
        header_frame.pack_propagate(False)
        
        title_label = tk.Label(
            header_frame, 
            text="MARKITDOWN STUDIO", 
            font=self.font_title, 
            fg=self.colors["accent_blue"], 
            bg=self.colors["bg_card"]
        )
        title_label.pack(anchor="w", padx=25, pady=(5, 2))
        
        subtitle_label = tk.Label(
            header_frame, 
            text="Giải pháp chuyển đổi tài liệu thông minh sang Markdown (.md) cho LLM và lập trình viên", 
            font=self.font_subtitle, 
            fg=self.colors["text_muted"], 
            bg=self.colors["bg_card"]
        )
        subtitle_label.pack(anchor="w", padx=25)

        # Main Scrollable Container (or just structured frames)
        main_frame = tk.Frame(self.root, bg=self.colors["bg_main"])
        main_frame.pack(fill="both", expand=True, padx=25, pady=20)
        
        # --- LEFT PANEL: File Selection & Options ---
        left_panel = tk.Frame(main_frame, bg=self.colors["bg_main"])
        left_panel.pack(fill="both", side="left", expand=True, padx=(0, 10))
        
        # 1. File Selection Card
        self.file_card = tk.Frame(left_panel, bg=self.colors["bg_card"], bd=0)
        self.file_card.pack(fill="x", side="top", ipady=10)
        
        file_header = tk.Label(
            self.file_card, 
            text="1. CHỌN TÀI LIỆU CẦN CHUYỂN ĐỔI", 
            font=self.font_header, 
            fg=self.colors["accent_blue"], 
            bg=self.colors["bg_card"]
        )
        file_header.pack(anchor="w", padx=20, pady=(10, 10))
        
        # Dashed Selector Box (Canvas)
        self.dropzone = tk.Canvas(
            self.file_card, 
            bg=self.colors["bg_dark"], 
            highlightthickness=0, 
            cursor="hand2",
            height=100
        )
        self.dropzone.pack(fill="x", padx=20, pady=5)
        self.dropzone.bind("<Button-1>", lambda e: self.browse_file())
        self.dropzone.bind("<Enter>", self.on_dropzone_hover)
        self.dropzone.bind("<Leave>", self.on_dropzone_leave)
        
        # Text inside Dropzone
        self.dz_text1 = self.dropzone.create_text(
            0, 0, 
            text="Nhấp chuột vào đây để chọn File cần chuyển đổi", 
            font=self.font_body_bold, 
            fill=self.colors["text_main"],
            anchor="center"
        )
        self.dz_text2 = self.dropzone.create_text(
            0, 0, 
            text="Hỗ trợ: PDF, DOCX, XLSX, PPTX, HTML, ZIP, JPG, PNG, MP3, ...", 
            font=self.font_subtitle, 
            fill=self.colors["text_muted"],
            anchor="center"
        )
        
        # Position texts relative to canvas size dynamically
        self.dropzone.bind("<Configure>", self.reposition_dropzone_text)
        
        # Selected File Details Panel (Always visible, clean layout)
        self.details_frame = tk.Frame(self.file_card, bg=self.colors["bg_card"])
        self.details_frame.pack(fill="x", padx=20, pady=(5, 2))
        self.details_label = tk.Label(
            self.details_frame, 
            text="Đường dẫn file: (Chưa chọn tài liệu)", 
            font=self.font_body, 
            fg=self.colors["text_muted"], 
            bg=self.colors["bg_card"],
            justify="left",
            anchor="w"
        )
        self.details_label.pack(fill="x", pady=2)
        
        # 2. Settings Card
        settings_card = tk.Frame(left_panel, bg=self.colors["bg_card"])
        settings_card.pack(fill="x", side="top", pady=10, ipady=10)
        
        settings_header = tk.Label(
            settings_card, 
            text="2. CẤU HÌNH ĐẦU RA", 
            font=self.font_header, 
            fg=self.colors["accent_blue"], 
            bg=self.colors["bg_card"]
        )
        settings_header.pack(anchor="w", padx=20, pady=(10, 10))
        
        # Output Location Selector
        self.output_type = tk.IntVar(value=1) # 1: Same dir, 2: Custom dir
        
        rb_same = tk.Radiobutton(
            settings_card, 
            text="Lưu file kết quả trong cùng thư mục với file gốc", 
            font=self.font_body, 
            variable=self.output_type, 
            value=1,
            bg=self.colors["bg_card"], 
            fg=self.colors["text_main"],
            selectcolor=self.colors["bg_dark"],
            activebackground=self.colors["bg_card"],
            activeforeground=self.colors["text_main"],
            command=self.update_output_options
        )
        rb_same.pack(anchor="w", padx=20, pady=5)
        
        rb_custom = tk.Radiobutton(
            settings_card, 
            text="Chọn thư mục lưu file kết quả khác...", 
            font=self.font_body, 
            variable=self.output_type, 
            value=2,
            bg=self.colors["bg_card"], 
            fg=self.colors["text_main"],
            selectcolor=self.colors["bg_dark"],
            activebackground=self.colors["bg_card"],
            activeforeground=self.colors["text_main"],
            command=self.update_output_options
        )
        rb_custom.pack(anchor="w", padx=20, pady=5)
        
        # Custom Path display frame (Always packed to maintain static layout height)
        self.custom_path_frame = tk.Frame(settings_card, bg=self.colors["bg_card"])
        self.custom_path_frame.pack(fill="x", padx=20, pady=5)
        self.btn_select_dir = self.create_hover_button(
            self.custom_path_frame, 
            text="Duyệt thư mục...", 
            command=self.browse_output_dir,
            bg=self.colors["bg_dark"], 
            fg=self.colors["text_muted"],
            active_bg=self.colors["hover_card"],
            active_fg=self.colors["accent_blue"],
            font=self.font_body
        )
        self.btn_select_dir.pack(side="left", padx=(20, 10))
        self.btn_select_dir.config(state="disabled") # Disabled by default
        
        self.lbl_custom_path = tk.Label(
            self.custom_path_frame, 
            text="Chưa chọn thư mục...", 
            font=self.font_subtitle, 
            fg=self.colors["border"], 
            bg=self.colors["bg_card"],
            anchor="w"
        )
        self.lbl_custom_path.pack(side="left", fill="x", expand=True)
        
        # Checkbox: Auto Open
        self.auto_open_var = tk.BooleanVar(value=True)
        self.chk_auto_open = tk.Checkbutton(
            settings_card,
            text="Tự động mở file kết quả sau khi chuyển đổi xong",
            font=self.font_body,
            variable=self.auto_open_var,
            bg=self.colors["bg_card"],
            fg=self.colors["text_main"],
            selectcolor=self.colors["bg_dark"],
            activebackground=self.colors["bg_card"],
            activeforeground=self.colors["text_main"]
        )
        self.chk_auto_open.pack(anchor="w", padx=20, pady=(5, 5))
        
        # 3. Action Section
        self.btn_convert = self.create_hover_button(
            left_panel, 
            text="CHUYỂN ĐỔI NGAY", 
            command=self.start_conversion,
            bg=self.colors["accent_blue"], 
            fg=self.colors["bg_dark"],
            active_bg=self.colors["hover_blue"],
            active_fg=self.colors["bg_dark"],
            font=self.font_button,
            pady=12
        )
        self.btn_convert.pack(fill="x", side="top", pady=(10, 0))
        
        # Progress Bar and Status Label
        self.status_frame = tk.Frame(left_panel, bg=self.colors["bg_main"])
        self.status_frame.pack(fill="x", side="top", pady=10)
        
        self.lbl_status = tk.Label(
            self.status_frame, 
            text="Trạng thái: Sẵn sàng", 
            font=self.font_body_bold, 
            fg=self.colors["text_muted"], 
            bg=self.colors["bg_main"],
            anchor="w"
        )
        self.lbl_status.pack(side="top", anchor="w", pady=(0, 5))
        
        # Style standard progress bar
        style = ttk.Style()
        style.theme_use('default')
        style.configure(
            "Custom.Horizontal.TProgressbar", 
            troughcolor=self.colors["bg_card"], 
            background=self.colors["accent_blue"],
            thickness=8,
            bordercolor=self.colors["border"],
            lightcolor=self.colors["accent_blue"],
            darkcolor=self.colors["accent_blue"]
        )
        
        self.progress = ttk.Progressbar(
            self.status_frame, 
            style="Custom.Horizontal.TProgressbar",
            orient="horizontal", 
            mode="indeterminate"
        )
        
        # --- RIGHT PANEL: Live Preview / Log ---
        right_panel = tk.Frame(main_frame, bg=self.colors["bg_card"])
        right_panel.pack(fill="both", side="right", expand=True, padx=(10, 0))
        
        preview_header_frame = tk.Frame(right_panel, bg=self.colors["bg_card"])
        preview_header_frame.pack(fill="x", side="top", padx=20, pady=(15, 10))
        
        preview_header = tk.Label(
            preview_header_frame, 
            text="XEM TRƯỚC KẾT QUẢ (PREVIEW)", 
            font=self.font_header, 
            fg=self.colors["accent_blue"], 
            bg=self.colors["bg_card"]
        )
        preview_header.pack(side="left")
        
        # Clipboard and Folder Action buttons
        self.btn_copy = self.create_hover_button(
            preview_header_frame,
            text="📋 Copy",
            command=self.copy_to_clipboard,
            bg=self.colors["bg_dark"],
            fg=self.colors["text_main"],
            active_bg=self.colors["hover_card"],
            active_fg=self.colors["accent_blue"],
            font=self.font_subtitle,
            padx=10,
            pady=3
        )
        self.btn_copy.pack(side="right", padx=5)
        
        self.btn_open_folder = self.create_hover_button(
            preview_header_frame,
            text="📁 Mở Thư Mục Chứa",
            command=self.open_output_folder,
            bg=self.colors["bg_dark"],
            fg=self.colors["text_main"],
            active_bg=self.colors["hover_card"],
            active_fg=self.colors["accent_blue"],
            font=self.font_subtitle,
            padx=10,
            pady=3
        )
        self.btn_open_folder.pack(side="right", padx=5)
        self.btn_open_folder.config(state="disabled") # Disabled until output exists
        self.btn_copy.config(state="disabled")        # Disabled until conversion is done
        
        # Preview Text Area
        preview_container = tk.Frame(right_panel, bg=self.colors["bg_dark"])
        preview_container.pack(fill="both", expand=True, padx=20, pady=(0, 20))
        
        self.txt_preview = tk.Text(
            preview_container, 
            bg=self.colors["bg_dark"], 
            fg=self.colors["text_main"], 
            insertbackground=self.colors["text_main"],
            selectbackground=self.colors["border"],
            font=self.font_code, 
            bd=0, 
            wrap="word"
        )
        self.txt_preview.pack(fill="both", expand=True, side="left", padx=10, pady=10)
        
        # Add scrollbar
        scrollbar = ttk.Scrollbar(preview_container, command=self.txt_preview.yview)
        scrollbar.pack(fill="y", side="right")
        self.txt_preview.config(yscrollcommand=scrollbar.set)
        
        self.txt_preview.insert("1.0", "--- Nội dung chuyển đổi Markdown sẽ hiển thị ở đây ---")
        self.txt_preview.config(state="disabled")

    # --- Helper to create Hover-enabled flat buttons ---
    def create_hover_button(self, parent, text, command, bg, fg, active_bg, active_fg, font, padx=15, pady=6):
        btn = tk.Button(
            parent, 
            text=text, 
            command=command, 
            bg=bg, 
            fg=fg, 
            activebackground=active_bg, 
            activeforeground=active_fg,
            bd=0, 
            relief="flat", 
            font=font, 
            padx=padx, 
            pady=pady,
            cursor="hand2"
        )
        
        # Hover events (only change color if button is not disabled)
        def on_enter(e):
            if btn["state"] != "disabled":
                btn.config(bg=active_bg, fg=active_fg)
                
        def on_leave(e):
            if btn["state"] != "disabled":
                btn.config(bg=bg, fg=fg)
                
        btn.bind("<Enter>", on_enter)
        btn.bind("<Leave>", on_leave)
        return btn

    # --- Custom Drawing on Dropzone Canvas ---
    def reposition_dropzone_text(self, event):
        w = event.width
        h = event.height
        self.dropzone.coords(self.dz_text1, w // 2, h // 2 - 15)
        self.dropzone.coords(self.dz_text2, w // 2, h // 2 + 15)
        self.draw_dashed_border(w, h)

    def draw_dashed_border(self, w, h):
        self.dropzone.delete("border")
        # Draw dotted/dashed border inside canvas
        self.dropzone.create_rectangle(
            6, 6, w - 6, h - 6, 
            outline=self.colors["border"], 
            width=2, 
            dash=(6, 4), 
            tags="border"
        )

    def on_dropzone_hover(self, event):
        if not self.is_converting:
            self.dropzone.config(bg=self.colors["hover_card"])
            w = self.dropzone.winfo_width()
            h = self.dropzone.winfo_height()
            self.dropzone.delete("border")
            self.dropzone.create_rectangle(
                6, 6, w - 6, h - 6, 
                outline=self.colors["accent_blue"], 
                width=2, 
                dash=(6, 4), 
                tags="border"
            )

    def on_dropzone_leave(self, event):
        self.dropzone.config(bg=self.colors["bg_dark"])
        w = self.dropzone.winfo_width()
        h = self.dropzone.winfo_height()
        self.dropzone.delete("border")
        self.draw_dashed_border(w, h)

    # --- Event Handlers & Controller Logic ---
    def browse_file(self):
        if self.is_converting:
            return
            
        file_path = filedialog.askopenfilename(
            title="Chọn tài liệu để chuyển đổi",
            filetypes=[
                ("Tất cả định dạng hỗ trợ", "*.pdf;*.docx;*.xlsx;*.xls;*.pptx;*.html;*.htm;*.zip;*.epub;*.csv;*.txt;*.jpg;*.jpeg;*.png;*.wav;*.mp3"),
                ("Tài liệu Word", "*.docx"),
                ("Tài liệu PDF", "*.pdf"),
                ("Bảng tính Excel", "*.xlsx;*.xls"),
                ("Bản thuyết trình PowerPoint", "*.pptx"),
                ("Trang web HTML", "*.html;*.htm"),
                ("Tập tin nén ZIP", "*.zip"),
                ("Định dạng khác", "*.*")
            ]
        )
        
        if file_path:
            self.select_file(file_path)

    def select_file(self, file_path):
        self.selected_file_path = os.path.abspath(file_path)
        file_name = os.path.basename(self.selected_file_path)
        file_size = os.path.getsize(self.selected_file_path)
        ext = os.path.splitext(file_name)[1].upper()
        
        # Format size readable
        size_str = self.format_size(file_size)
        
        # Update Dropzone text
        self.dropzone.itemconfigure(self.dz_text1, text=file_name, fill=self.colors["accent_blue"])
        self.dropzone.itemconfigure(self.dz_text2, text=f"Định dạng: {ext}  |  Kích thước: {size_str}")
        
        # Show detailed path below dropzone
        self.details_label.config(text=f"Đường dẫn: {self.selected_file_path}")
        
        # Update output options based on selection
        self.update_output_options()
        self.update_status(f"Đã chọn file: {file_name}", self.colors["text_main"])
        
        # Change dropzone border highlight to active blue
        w = self.dropzone.winfo_width()
        h = self.dropzone.winfo_height()
        self.dropzone.delete("border")
        self.dropzone.create_rectangle(
            6, 6, w - 6, h - 6, 
            outline=self.colors["accent_blue"], 
            width=2, 
            dash=(6, 4), 
            tags="border"
        )

    def format_size(self, size_bytes):
        if size_bytes == 0:
            return "0 B"
        size_name = ("B", "KB", "MB", "GB")
        import math
        i = int(math.floor(math.log(size_bytes, 1024)))
        p = math.pow(1024, i)
        s = round(size_bytes / p, 2)
        return f"{s} {size_name[i]}"

    def update_output_options(self):
        # Enable or disable custom path selector widgets
        if self.output_type.get() == 2:
            self.btn_select_dir.config(state="normal", bg=self.colors["bg_dark"], fg=self.colors["text_main"])
            self.lbl_custom_path.config(fg=self.colors["text_muted"])
        else:
            self.btn_select_dir.config(state="disabled", bg=self.colors["bg_card"], fg=self.colors["border"])
            self.lbl_custom_path.config(fg=self.colors["border"])

    def browse_output_dir(self):
        dir_path = filedialog.askdirectory(title="Chọn thư mục lưu kết quả")
        if dir_path:
            self.output_directory = os.path.abspath(dir_path)
            # Truncate output path if it's too long
            display_path = self.output_directory
            if len(display_path) > 35:
                display_path = display_path[:15] + "..." + display_path[-20:]
            self.lbl_custom_path.config(text=display_path)

    def update_status(self, text, color=None):
        if color is None:
            color = self.colors["text_muted"]
        self.lbl_status.config(text=f"Trạng thái: {text}", fg=color)

    def start_conversion(self):
        if self.is_converting:
            return
            
        if not MARKITDOWN_AVAILABLE:
            messagebox.showerror("Lỗi", "Backend markitdown chưa sẵn sàng. Vui lòng cài đặt trước.")
            return

        if not self.selected_file_path:
            messagebox.showwarning("Chưa chọn file", "Vui lòng chọn một file tài liệu cần chuyển đổi.")
            return
            
        # Determine output file path
        source_dir = os.path.dirname(self.selected_file_path)
        base_name = os.path.splitext(os.path.basename(self.selected_file_path))[0]
        
        if self.output_type.get() == 1:
            self.output_file_path = os.path.join(source_dir, f"{base_name}.md")
        else:
            if not self.output_directory:
                messagebox.showwarning("Chưa chọn thư mục lưu", "Vui lòng chọn thư mục lưu kết quả hoặc chọn lưu cùng thư mục file gốc.")
                return
            self.output_file_path = os.path.join(self.output_directory, f"{base_name}.md")
            
        # UI State: Converting
        self.is_converting = True
        self.btn_convert.config(state="disabled", text="ĐANG CHUYỂN ĐỔI...", bg=self.colors["border"])
        self.btn_copy.config(state="disabled")
        self.btn_open_folder.config(state="disabled")
        self.dropzone.config(cursor="arrow")
        
        self.update_status("Đang chuyển đổi tài liệu... Vui lòng đợi.", self.colors["accent_blue"])
        self.progress.pack(fill="x", side="top", pady=5)
        self.progress.start(10)
        
        # Clear preview and display status info
        self.txt_preview.config(state="normal")
        self.txt_preview.delete("1.0", tk.END)
        self.txt_preview.insert("1.0", f"--- Đang tải và chuyển đổi file: {os.path.basename(self.selected_file_path)} ---\n")
        self.txt_preview.insert(tk.END, f"Đầu ra sẽ lưu tại: {self.output_file_path}\n\n")
        self.txt_preview.insert(tk.END, "Xin vui lòng giữ ứng dụng mở. Quá trình xử lý tài liệu lớn hoặc PDF có thể mất vài giây...")
        self.txt_preview.config(state="disabled")
        
        # Run conversion in background thread so the UI is responsive
        conversion_thread = threading.Thread(target=self.run_backend_conversion)
        conversion_thread.daemon = True
        conversion_thread.start()

    def run_backend_conversion(self):
        try:
            # Instantiate MarkItDown converter
            md = MarkItDown()
            
            # Execute conversion
            result = md.convert(self.selected_file_path)
            
            # Save output markdown file
            self.converted_markdown = result.markdown
            with open(self.output_file_path, "w", encoding="utf-8") as f:
                f.write(self.converted_markdown)
                
            # Trigger success callback on main thread
            self.root.after(0, self.on_conversion_success)
            
        except Exception as e:
            import traceback
            error_details = traceback.format_exc()
            self.root.after(0, lambda: self.on_conversion_error(e, error_details))

    def on_conversion_success(self):
        self.is_converting = False
        self.progress.stop()
        self.progress.pack_forget()
        
        self.btn_convert.config(state="normal", text="CHUYỂN ĐỔI NGAY", bg=self.colors["accent_blue"])
        self.btn_copy.config(state="normal")
        self.btn_open_folder.config(state="normal")
        self.dropzone.config(cursor="hand2")
        
        file_name = os.path.basename(self.output_file_path)
        self.update_status(f"Thành công! Đã xuất file: {file_name}", self.colors["accent_green"])
        
        # Populate Preview Text Area
        self.txt_preview.config(state="normal")
        self.txt_preview.delete("1.0", tk.END)
        
        # If markdown is too long, truncate preview to avoid lag, but inform user
        max_preview_len = 10000
        if len(self.converted_markdown) > max_preview_len:
            preview_content = self.converted_markdown[:max_preview_len] + "\n\n...\n[NỘI DUNG RẤT DÀI - XEM CHI TIẾT TRONG FILE ĐÃ XUẤT]"
        else:
            preview_content = self.converted_markdown
            
        self.txt_preview.insert("1.0", preview_content)
        self.txt_preview.config(state="disabled")
        
        # Auto-open if checkbox is checked
        if self.auto_open_var.get() and os.path.exists(self.output_file_path):
            try:
                os.startfile(self.output_file_path)
            except AttributeError:
                # Fallback for non-Windows (macOS/Linux) in case they use the .sh launcher
                import subprocess
                if sys.platform == "darwin":
                    subprocess.call(["open", self.output_file_path])
                else:
                    subprocess.call(["xdg-open", self.output_file_path])
            except Exception:
                pass
                
        messagebox.showinfo(
            "Hoàn thành", 
            f"Tài liệu đã được chuyển đổi thành công sang Markdown!\n\nFile kết quả: {file_name}\nVị trí: {self.output_file_path}"
        )

    def on_conversion_error(self, exception, error_trace):
        self.is_converting = False
        self.progress.stop()
        self.progress.pack_forget()
        
        self.btn_convert.config(state="normal", text="CHUYỂN ĐỔI NGAY", bg=self.colors["accent_blue"])
        self.dropzone.config(cursor="hand2")
        
        self.update_status("Chuyển đổi thất bại!", self.colors["accent_red"])
        
        # Show error in preview panel
        self.txt_preview.config(state="normal")
        self.txt_preview.delete("1.0", tk.END)
        self.txt_preview.insert("1.0", f"--- LỖI XẢY RA TRONG QUÁ TRÌNH CHUYỂN ĐỔI ---\n\n")
        self.txt_preview.insert(tk.END, f"Loại lỗi: {type(exception).__name__}\n")
        self.txt_preview.insert(tk.END, f"Chi tiết: {str(exception)}\n\n")
        self.txt_preview.insert(tk.END, "Traceback chi tiết (cho lập trình viên):\n")
        self.txt_preview.insert(tk.END, error_trace)
        self.txt_preview.config(state="disabled")
        
        messagebox.showerror(
            "Lỗi Chuyển Đổi", 
            f"Có lỗi xảy ra khi chuyển đổi file:\n{str(exception)}\n\nXem chi tiết lỗi trong khung xem trước."
        )

    def copy_to_clipboard(self):
        if self.converted_markdown:
            self.root.clipboard_clear()
            self.root.clipboard_append(self.converted_markdown)
            messagebox.showinfo("Đã sao chép", "Đã sao chép nội dung Markdown vào Clipboard!")

    def open_output_folder(self):
        if self.output_file_path:
            folder_path = os.path.dirname(self.output_file_path)
            if os.path.exists(folder_path):
                try:
                    os.startfile(folder_path)
                except AttributeError:
                    import subprocess
                    if sys.platform == "darwin":
                        subprocess.call(["open", folder_path])
                    else:
                        subprocess.call(["xdg-open", folder_path])


if __name__ == "__main__":
    root = tk.Tk()
    app = MarkItDownGUI(root)
    root.mainloop()
