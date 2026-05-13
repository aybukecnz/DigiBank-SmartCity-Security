import customtkinter as ctk
import random
from src.core_logic import CitySecurityFacade

class ResidentDashboard(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.facade = CitySecurityFacade()

        self.title("DigiBank | Resident Portal")
        self.geometry("850x550")
        
        self.color_primary = "#4A90E2"
        self.color_bg = "#2C3E50"
        self.configure(fg_color=self.color_bg)

        # Başlangıç Bakiyeleri (Ödev için sabit, gerçek uygulamada veritabanından çekilmeli)
        self.fiat_balance = 150.00
        self.crypto_balance = 0.05

        # Header
        self.header_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.header_frame.pack(fill="x", padx=30, pady=20)
        
        ctk.CTkLabel(self.header_frame, text="Welcome, Aybüke C.", 
                     font=("Segoe UI", 22, "bold"), text_color="white").pack(side="left")
        
        # Logout butonu
        ctk.CTkButton(self.header_frame, text="Logout", width=80, fg_color="#E74C3C", hover_color="#C0392B",
                      font=("Segoe UI", 12, "bold"), command=self.logout).pack(side="right", padx=(15, 0))

        self.balance_label = ctk.CTkLabel(self.header_frame, 
                                          text=f"Balance: {self.fiat_balance:,.2f} TRY | {self.crypto_balance:.2f} Q-BTC", 
                                          font=("Segoe UI", 16, "bold"), text_color="#2ECC71")
        self.balance_label.pack(side="right")

        # orta panel
        self.content_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.content_frame.pack(fill="both", expand=True, padx=30)

        # 1. Sol sütun: Ödemeler ve Bakiye Yükleme
        self.finance_frame = ctk.CTkFrame(self.content_frame, fg_color="#34495E", corner_radius=10)
        self.finance_frame.pack(side="left", fill="both", expand=True, padx=(0, 15))
        
        ctk.CTkLabel(self.finance_frame, text="City Payments", font=("Segoe UI", 18, "bold"), text_color=self.color_primary).pack(pady=15)
        
        ctk.CTkButton(self.finance_frame, text="Pay Smart Parking (Fiat)", font=("Segoe UI", 14),
                      fg_color=self.color_primary, command=lambda: self.pay_bill("fiat")).pack(pady=10)
        
        ctk.CTkButton(self.finance_frame, text="Buy Transit Pass (Crypto)", font=("Segoe UI", 14),
                      fg_color="#9B59B6", command=lambda: self.pay_bill("crypto")).pack(pady=10)
                      
        # Özel Bakiye Yükleme Alanı (Custom Deposit)
        self.deposit_frame = ctk.CTkFrame(self.finance_frame, fg_color="transparent")
        self.deposit_frame.pack(pady=(20, 0))

        self.amount_entry = ctk.CTkEntry(self.deposit_frame, placeholder_text="Amount...", width=100, font=("Segoe UI", 12))
        self.amount_entry.grid(row=0, column=0, padx=5)

        self.currency_combo = ctk.CTkComboBox(self.deposit_frame, values=["TRY", "Q-BTC"], width=80, font=("Segoe UI", 12))
        self.currency_combo.grid(row=0, column=1, padx=5)

        self.btn_deposit = ctk.CTkButton(self.deposit_frame, text="Deposit", width=70, font=("Segoe UI", 12, "bold"),
                                         fg_color="#27AE60", hover_color="#2ECC71", command=self.custom_deposit)
        self.btn_deposit.grid(row=0, column=2, padx=5)

        # 2. Sağ sütun: Ev Yönetimi (IoT)
        self.iot_frame = ctk.CTkFrame(self.content_frame, fg_color="#34495E", corner_radius=10)
        self.iot_frame.pack(side="right", fill="both", expand=True, padx=(15, 0))
        
        ctk.CTkLabel(self.iot_frame, text="Smart Home IoT", font=("Segoe UI", 18, "bold"), text_color=self.color_primary).pack(pady=15)
        
        self.home_status = ctk.CTkLabel(self.iot_frame, text="Home Status: SECURE", text_color="#2ECC71", font=("Segoe UI", 16, "bold"))
        self.home_status.pack(pady=10)
        
        ctk.CTkButton(self.iot_frame, text="Toggle Smart Lock", font=("Segoe UI", 14),
                      fg_color="transparent", border_width=2, border_color=self.color_primary, 
                      command=self.toggle_lock).pack(pady=10)

        # Alt kısım: Loglar 
        self.history_box = ctk.CTkTextbox(self, height=130, fg_color="#1A252F", text_color="white", font=("Consolas", 12))
        self.history_box.pack(fill="x", padx=30, pady=25)
        self.history_box.insert("0.0", "--- Recent Transaction History ---\n")

    # Custom Deposit Fonksiyonu: Kullanıcının istediği miktarı ve para birimini seçerek bakiyesine eklemesini sağlar. Gerçek uygulamada bu işlem güvenlik kontrolleri ve doğrulamalar içermelidir.
    def custom_deposit(self):
        try:
            # Kutudaki değeri float a çevir
            amount = float(self.amount_entry.get())
            currency = self.currency_combo.get()

            if amount <= 0:
                self.history_box.insert("end", "[ERROR] Please enter a positive amount.\n")
            else:
                if currency == "TRY":
                    self.fiat_balance += amount
                    self.history_box.insert("end", f"[BANK] {amount:,.2f} TRY deposited to your account.\n")
                elif currency == "Q-BTC":
                    self.crypto_balance += amount
                    self.history_box.insert("end", f"[BANK] {amount:.3f} Q-BTC deposited to your account.\n")
                
                # Ekranda bakiyeyi güncelle ve  temizle
                self.balance_label.configure(text=f"Balance: {self.fiat_balance:,.2f} TRY | {self.crypto_balance:.2f} Q-BTC")
                self.amount_entry.delete(0, "end")
        except ValueError:
            # Kullanıcı sayı yerine harf vs. girerse programın çökmesini engeller
            self.history_box.insert("end", "[ERROR] Invalid format! Please enter numeric values only.\n")
        
        self.history_box.see("end")

    # Ödeme fonk.u: Kullanıcının seçtiği hizmet için (örneğin akıllı park veya transit) uygun miktarı bakiyesinden düşer ve işlemi gerçekleştirir. Gerçek uygulamada bu işlem ödeme ağ geçidi entegrasyonu ve güvenlik kontrolleri içermelidir.
    def pay_bill(self, method):
        if method == "fiat":
            amount = random.randint(30, 100) # 30 ile 100 TL arası rastgele fatura
            if self.fiat_balance >= amount:
                self.fiat_balance -= amount
                result = self.facade.execute_payment(amount, method)
                # Daha gerçekçi olması için (Örneğin 2-5 saat arası kalınmış gibi gösterir):
                hours = amount // 20  # Saati 20 TL'den hesaplamış gibi bir mantık (mock)
                self.history_box.insert("end", f"[SUCCESS] Smart Parking ({hours} hours): {amount} TRY deducted. {result}\n")
            else:
                self.history_box.insert("end", f"[ERROR] Insufficient Fiat Funds for {amount} TRY invoice! Please Deposit.\n")
        elif method == "crypto":
            amount = random.uniform(0.01, 0.04) # 0.01 ile 0.04 Q-BTC arası rastgele ücret
            if self.crypto_balance >= amount:
                self.crypto_balance -= amount
                result = self.facade.execute_payment(amount, method)
                
                # Daha gerçekçi satır:
                stations = ["Kızılay", "Ostim", "Bilkent", "Çayyolu"]
                dest = random.choice(stations)
                self.history_box.insert("end", f"[SUCCESS] Transit Pass to {dest}: {amount:.3f} Q-BTC deducted. {result}\n")
            else:
                self.history_box.insert("end", f"[ERROR] Insufficient Crypto Funds for {amount:.3f} Q-BTC! Please Deposit.\n")

        self.balance_label.configure(text=f"Balance: {self.fiat_balance:,.2f} TRY | {self.crypto_balance:.2f} Q-BTC")
        self.history_box.see("end")

    # IoT kilit fonk.
    def toggle_lock(self):
        current = self.home_status.cget("text")
        if "SECURE" in current:
            self.home_status.configure(text="Home Status: UNLOCKED (Vulnerable)", text_color="#E74C3C")
            self.history_box.insert("end", "[WARNING] Smart Door Unlocked. Auto-lock protocol initiates in 5s...\n")
            self.history_box.see("end")
            self.after(5000, self.auto_lock)
        else:
            self.home_status.configure(text="Home Status: SECURE", text_color="#2ECC71")
            self.history_box.insert("end", "[INFO] Smart Door Locked manually.\n")
            self.history_box.see("end")

    def auto_lock(self):
        current = self.home_status.cget("text")
        if "UNLOCKED" in current:
            self.home_status.configure(text="Home Status: SECURE", text_color="#2ECC71")
            self.history_box.insert("end", "[SYSTEM ALERT] Auto-Lock Protocol engaged. Door forcibly SECURED.\n")
            self.history_box.see("end")

    # logout fonk.
    def logout(self):
        self.destroy()
        import src.main as main
        app = main.LoginScreen()
        app.mainloop()