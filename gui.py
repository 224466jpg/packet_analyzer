import customtkinter as ctk
import subprocess, re, threading
from tkinter import filedialog

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

app = ctk.CTk()
app.title("DPI Engine - Packet Analyzer")
app.geometry("800x600")

# --- Top: File picker ---
frame_top = ctk.CTkFrame(app)
frame_top.pack(fill="x", padx=20, pady=10)

pcap_path = ctk.StringVar(value="No file selected")
ctk.CTkLabel(frame_top, text="Input PCAP:").pack(side="left", padx=5)
ctk.CTkLabel(frame_top, textvariable=pcap_path).pack(side="left", padx=5)

def pick_file():
    f = filedialog.askopenfilename(filetypes=[("PCAP files", "*.pcap")])
    if f: pcap_path.set(f)

ctk.CTkButton(frame_top, text="Browse", command=pick_file).pack(side="right", padx=5)

# --- Middle: Block rules ---
frame_rules = ctk.CTkFrame(app)
frame_rules.pack(fill="x", padx=20, pady=5)

ctk.CTkLabel(frame_rules, text="Block Apps (comma separated):").pack(side="left", padx=5)
block_entry = ctk.CTkEntry(frame_rules, placeholder_text="YouTube, TikTok, Facebook")
block_entry.pack(side="left", fill="x", expand=True, padx=5)

# --- Run button ---
run_btn = ctk.CTkButton(app, text="▶  Run DPI Engine", height=40)
run_btn.pack(padx=20, pady=10, fill="x")

# --- Results ---
frame_results = ctk.CTkFrame(app)
frame_results.pack(fill="both", expand=True, padx=20, pady=5)

ctk.CTkLabel(frame_results, text="Results", font=("Arial", 14, "bold")).pack(pady=5)
output_box = ctk.CTkTextbox(frame_results, font=("Courier", 12))
output_box.pack(fill="both", expand=True, padx=10, pady=5)

# --- Run logic ---
def run_engine():
    output_box.delete("1.0", "end")
    output_box.insert("end", "Running DPI Engine...\n")
    
    pcap = pcap_path.get()
    blocks = block_entry.get().split(",")
    
    cmd = ["./dpi_simple", pcap, "output.pcap"]
    for b in blocks:
        b = b.strip()
        if b: cmd += ["--block-app", b]
    
    result = subprocess.run(cmd, capture_output=True, text=True)
    output_box.insert("end", result.stdout)
    if result.stderr:
        output_box.insert("end", "\nErrors:\n" + result.stderr)

def run_thread():
    run_btn.configure(state="disabled", text="Running...")
    run_engine()
    run_btn.configure(state="normal", text="▶  Run DPI Engine")

run_btn.configure(command=lambda: threading.Thread(target=run_thread).start())

app.mainloop()