import customtkinter as ctk
from src.gui_app import DigiBankGUI
from src.resident_gui import ResidentDashboard
from tkinter import simpledialog

class LoginScreen(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("DigiBank Enterprise | Identity & Access Management")
        self.geometry("400x500")
        self.configure(fg_color="#0B132B")
        self.resizable(False, False)

        self.container = ctk.CTkFrame(self, fg_color="#1C2541", corner_radius=15)
        self.container.pack(pady=40, padx=40, fill="both", expand=True)

        ctk.CTkLabel(self.container, text="ZERO-TRUST\nLOGIN", 
                     font=("Segoe UI", 24, "bold"), text_color="#48CAE4").pack(pady=(30, 20))

        self.username_entry = ctk.CTkEntry(self.container, placeholder_text="Username", 
                                           width=220, height=40, font=("Segoe UI", 14))
        self.username_entry.pack(pady=10)

        self.password_entry = ctk.CTkEntry(self.container, placeholder_text="Password", show="*", 
                                           width=220, height=40, font=("Segoe UI", 14))
        self.password_entry.pack(pady=10)

        self.error_label = ctk.CTkLabel(self.container, text="", text_color="#E74C3C", font=("Segoe UI", 12))
        self.error_label.pack(pady=5)

        self.btn_login = ctk.CTkButton(self.container, text="AUTHENTICATE", 
                                       font=("Segoe UI", 14, "bold"), height=40, width=220,
                                       fg_color="#F06292", hover_color="#AD1457", command=self.authenticate)
        self.btn_login.pack(pady=20)

    def authenticate(self):
        user = self.username_entry.get()
        pwd = self.password_entry.get()

        # Kullanıcı adı ve şifre kontrolü şuan sabit, gerçek uygulamada veritabanı veya kimlik sağlayıcı entegrasyonu gerekir
        if (user == "admin" and pwd == "admin123") or (user == "resident" and pwd == "user123"):
            
            # MFA multi factor
            # Kullanıcıdan 6 haneli kodu girmesini isteyen bir pencere açar
            mfa_code = simpledialog.askstring("MFA Verification", "Enter the 6-digit code sent to your device:")
            
            # Ödev için sabit bir kod kullanıyorum, gerçek uygulamada bu kod dinamik olarak üretilip kullanıcının cihazına (SMS, Email, Authenticator App) gönderilmelidir
            if mfa_code == "123456": 
                self.destroy()
                if user == "admin":
                    app = DigiBankGUI()
                else:
                    app = ResidentDashboard()
                app.mainloop()
            else:
                # Kod yanlışsa hata ver
                self.error_label.configure(text="[!] INVALID MFA CODE")
            
        else:
            self.error_label.configure(text="[!] ACCESS DENIED")

if __name__ == "__main__":
    app = LoginScreen()
    app.mainloop()