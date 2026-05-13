import os
import datetime
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart # E-postaya dosya eklemek için gerekli
from email.mime.base import MIMEBase           # E-postaya dosya eklemek için gerekli
from email import encoders            # E-postaya dosya eklemek için gerekli    


# 1. OBSERVER PATTERN 
class SecurityObserver:
    def update(self, event_data: str):
        pass

class AuditLogListener(SecurityObserver):
    def __init__(self):
        if not os.path.exists("logs"):
            os.makedirs("logs")
        self.log_file = "logs/security_audit.txt"

    def update(self, event_data: str):
        timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        with open(self.log_file, "a") as f:
            f.write(f"[{timestamp}] SECURITY_EVENT: {event_data}\n")

# BONUS: Gerçek Zamanlı E-Posta Bildirimi
class EmailAlertObserver(SecurityObserver):
    def __init__(self, sender_email, app_password, receiver_email):
        self.sender_email = sender_email
        self.password = app_password
        self.receiver_email = receiver_email
        self.log_file_path = "logs/security_audit.txt" # Gönderilecek dosyanın yolu

    def update(self, event_data: str):
        if "EMERGENCY" in event_data or "DDoS" in event_data:
            try:
                timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                
                # Sadece metin değil çoklu parça (MIMEMultipart) oluşturdum
                msg = MIMEMultipart()
                msg['Subject'] = '[CRITICAL] DigiBank Smart City Alert + Audit Log'
                msg['From'] = self.sender_email
                msg['To'] = self.receiver_email

                # E-postanın ana metni
                body = f"DigiBank Security System detected a critical event at {timestamp}:\n\n{event_data}\n\nPlease find the complete security audit log attached."
                msg.attach(MIMEText(body, 'plain'))

                #DOSYAYI EKLEME ATTACHMENT BÖLÜMÜ 
                if os.path.exists(self.log_file_path):
                    with open(self.log_file_path, "rb") as attachment:
                        # Dosyayı MIME formatına çevirdim
                        part = MIMEBase('application', 'octet-stream')
                        part.set_payload(attachment.read())
                    
                    # Dosyayı Base64 ile şifreleyerek e-postaya uygun hale getirdim
                    encoders.encode_base64(part)
                    
                    # E-postada görünecek dosya adı
                    part.add_header('Content-Disposition', f"attachment; filename= {os.path.basename(self.log_file_path)}")
                    
                    # Dosyayı mesaja ekledim
                    msg.attach(part)
                else:
                    print(f"Warning: Audit log file not found at {self.log_file_path}")

                # GMAIL SUNUCUSUNA BAĞLANMA VE GÖNDERME
                with smtplib.SMTP_SSL('smtp.gmail.com', 465) as server:
                    server.login(self.sender_email, self.password)
                    server.send_message(msg)
                print(f"[{timestamp}] ALERT EMAIL WITH ATTACHMENT SENT SUCCESSFULLY!")
                
            except Exception as e:
                print(f"Email Failed: {e}")


# 2. STRATEGY PATTERN 

class PaymentStrategy:
    def pay(self, amount: float) -> str:
        pass

class FiatPayment(PaymentStrategy):
    def pay(self, amount: float) -> str:
        return f"{amount} units settled via Central Bank API."

class CryptoPayment(PaymentStrategy):
    def pay(self, amount: float) -> str:
        return f"{amount} units settled via Blockchain Gateway (Quantum-Resistant Layer Active)."


# 3. CHAIN OF RESPONSIBILITY 
class AccessHandler:
    def __init__(self, next_handler=None):
        self.next_handler = next_handler

    def handle_request(self, request: dict) -> str:
        if self.next_handler:
            return self.next_handler.handle_request(request)
        return "GRANTED"

class AccessControl(AccessHandler):
    def handle_request(self, request: dict) -> str:
        if not request.get("is_authenticated"):
            return "REJECTED: Unauthorized Access."
        return super().handle_request(request)

class DDoSProtection(AccessHandler):
    def handle_request(self, request: dict) -> str:
        if request.get("request_rate", 0) > 100:
            return "REJECTED: High-frequency traffic pattern detected (Potential DDoS)."
        return super().handle_request(request)


# 4. FACADE PATTERN (Merkezi yönetim için)
class CitySecurityFacade:
    def __init__(self):
        # Log tutucu observer başlatılıyor
        self.notifier = AuditLogListener()        
        self.email_notifier = EmailAlertObserver(
            sender_email="***.com", 
            app_password="***", 
            receiver_email="***.com"
        )
        # Authentication -> DDoS Protection
        self.security_chain = AccessControl(next_handler=DDoSProtection())
        
    def notify_all(self, event_data: str):
        # Meydana gelen bir olayı tüm gözlemcilere (Log dosyası + Email) bildir
        self.notifier.update(event_data)
        self.email_notifier.update(event_data)

    def request_access(self, data: dict) -> str:
        result = self.security_chain.handle_request(data)
        if "REJECTED" in result:
            self.notify_all(result)
        return result

    def execute_payment(self, amount: float, method: str) -> str:
        if method == "crypto":
            strategy = CryptoPayment()
        else:
            strategy = FiatPayment()
        
        result = strategy.pay(amount)
        self.notify_all(f"Financial Transaction: Confirmed: {result}")
        return result

    def trigger_emergency_protocol(self) -> list:
        self.notify_all("GLOBAL SYSTEM EMERGENCY PROTOCOL ACTIVATED")
        return [
            "Device light_01 is locked in CRITICAL SAFETY MODE. All local overrides disabled.",
            "Device traffic_01 is locked in CRITICAL SAFETY MODE. All local overrides disabled."
        ]