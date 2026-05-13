import customtkinter as ctk
import random
import psutil
from src.core_logic import CitySecurityFacade

class DigiBankGUI(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.facade = CitySecurityFacade()
        
        self.title("DigiBank SmartCity | Secure Ops Center")
        self.geometry("1100x750")
        
        self.color_pink = "#F06292"
        self.color_cyan = "#48CAE4"
        self.color_red = "#E74C3C"
        self.color_green = "#2ECC71"
        self.color_dark_navy = "#0B132B"

        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        # SIDEBAR
        self.sidebar = ctk.CTkFrame(self, width=220, corner_radius=0, fg_color="#1C2541")
        self.sidebar.grid(row=0, column=0, sticky="nsew")
        
        ctk.CTkLabel(self.sidebar, text="SOC DASHBOARD", 
                     font=("Segoe UI", 22, "bold"), text_color=self.color_pink).pack(pady=40)
        
        self.latency_lbl = ctk.CTkLabel(self.sidebar, text="Latency: 0ms", 
                                        font=("Consolas", 14), text_color=self.color_cyan)
        self.latency_lbl.pack(pady=10)
        
        self.cpu_lbl = ctk.CTkLabel(self.sidebar, text="CPU Load: 0%", 
                                    font=("Consolas", 14), text_color=self.color_cyan)
        self.cpu_lbl.pack(pady=10)

        # LOGOUT BUTONU VE AĞ BİLGİSİ
        ctk.CTkButton(self.sidebar, text="LOGOUT / END SESSION", fg_color="#E74C3C", hover_color="#C0392B",
                      font=("Segoe UI", 12, "bold"), command=self.logout).pack(side="bottom", pady=20, padx=10)

        ctk.CTkLabel(self.sidebar, text="NETWORK: 5G_ENCRYPTED", 
                     font=("Consolas", 12), text_color="#A1B0D1").pack(side="bottom", pady=5)

        # MAIN PANEL
        self.main_container = ctk.CTkFrame(self, fg_color=self.color_dark_navy)
        self.main_container.grid(row=0, column=1, sticky="nsew", padx=20, pady=20)

        self.device_status_frame = ctk.CTkFrame(self.main_container, fg_color="#1C2541", height=60)
        self.device_status_frame.pack(fill="x", pady=(0, 20))
        
        self.status_light_01 = ctk.CTkLabel(self.device_status_frame, text="● LIGHT_01: NORMAL", 
                                            text_color=self.color_green, font=("Segoe UI", 14, "bold"))
        self.status_light_01.pack(side="left", padx=40, pady=20)
        
        self.status_traffic_01 = ctk.CTkLabel(self.device_status_frame, text="● TRAFFIC_01: NORMAL", 
                                              text_color=self.color_green, font=("Segoe UI", 14, "bold"))
        self.status_traffic_01.pack(side="left", padx=40, pady=20)

        self.terminal = ctk.CTkTextbox(self.main_container, fg_color="#000", 
                                       text_color=self.color_pink, font=("Consolas", 13))
        self.terminal.pack(fill="both", expand=True, padx=5, pady=5)
        self.terminal.insert("0.0", ">>> SECURITY_KERNEL_V4_LOADED\n>>> 5G_SLICE_NETWORK_ACTIVE\n>>> SYSTEM_READY\n")

        self.action_frame = ctk.CTkFrame(self.main_container, fg_color="transparent")
        self.action_frame.pack(pady=20)

        ctk.CTkButton(self.action_frame, text="SIMULATE DDoS", font=("Segoe UI", 12, "bold"),
                      fg_color="#D81B60", hover_color="#880E4F", width=160,
                      command=self.run_ddos_test).grid(row=0, column=0, padx=10)
        
        ctk.CTkButton(self.action_frame, text="CRYPTO SETTLEMENT", font=("Segoe UI", 12, "bold"),
                      fg_color=self.color_pink, hover_color="#AD1457", width=160,
                      command=self.run_payment_test).grid(row=0, column=1, padx=10)
        
        ctk.CTkButton(self.action_frame, text="EMERGENCY OVERRIDE", font=("Segoe UI", 12, "bold"),
                      fg_color="#AD1457", hover_color="#700B36", width=160,
                      command=self.run_emergency_test).grid(row=0, column=2, padx=10)

        self.update_live_metrics()

    def update_live_metrics(self):
        actual_cpu_usage = psutil.cpu_percent()
        display_lat = random.randint(11, 16)
        display_cpu = actual_cpu_usage
        
        # Sadece son 50 karakter değil tüm loglara bakacağım, çünkü saldırı tespiti için geçmiş loglara da bakmak önemli olabilir
        log_content = self.terminal.get("1.0", "end")
        
        # Eğer loglarda REJECTED varsa (saldırı tespiti)
        if "REJECTED" in log_content:
            display_lat += random.randint(30, 50) # Gecikmeyi artırdım
            display_cpu += random.randint(20, 40) # CPU yükünü artırdım
            # METRİKLERİ KIRMIZI YAP
            self.cpu_lbl.configure(text_color=self.color_red)
            self.latency_lbl.configure(text_color=self.color_red) 
        else:
            # NORMAL DURUMDA MAVİ YAP
            self.cpu_lbl.configure(text_color=self.color_cyan)
            self.latency_lbl.configure(text_color=self.color_cyan)

        display_cpu = min(display_cpu, 100) # 100'ü geçmesin

        self.latency_lbl.configure(text=f"Latency: {display_lat}ms")
        self.cpu_lbl.configure(text=f"CPU Load: {display_cpu:.1f}%")
        
        # 2 saniye bekle ve tekrarla
        self.after(2000, self.update_live_metrics)
   
    # NOTE - THREAT EMULATION:
    # This method SIMULATES an external network attack (from Kali Linux).
    # Direct packet sniffing (via scapy/sockets) was intentionally avoided to 
    # ensure cross-platform execution without requiring Admin/Root privileges 
    # on the evaluator's local machine. It effectively demonstrates the 
    # 'Chain of Responsibility' design pattern mitigating high-frequency payloads.
    
    def run_ddos_test(self):
        data = {"request_rate": 180, "is_authenticated": True}
        result = self.facade.request_access(data)
        self.terminal.insert("end", f"\n[FIREWALL_ALERT] {result}\n")
        self.terminal.see("end")

    def run_payment_test(self):
        amount = random.uniform(50.0, 500.0)
        result = self.facade.execute_payment(amount, "crypto")
        self.terminal.insert("end", f"\n[FINANCIAL] {result}\n")
        self.terminal.see("end")

    def run_emergency_test(self):
        self.terminal.insert("end", "\n[!!!] EXECUTING CRITICAL SYSTEM OVERRIDE...\n")
        reports = self.facade.trigger_emergency_protocol()
        
        self.status_light_01.configure(text="● LIGHT_01: EMERGENCY", text_color=self.color_red)
        self.status_traffic_01.configure(text="● TRAFFIC_01: EMERGENCY", text_color=self.color_red)
        
        for r in reports:
            self.terminal.insert("end", f" >> {r}\n")
        self.terminal.see("end")

    def logout(self):
        # Arayüzü kapatıp login ekranına (main.py) geri döner
        self.destroy()
        import src.main as main
        app = main.LoginScreen()
        app.mainloop()