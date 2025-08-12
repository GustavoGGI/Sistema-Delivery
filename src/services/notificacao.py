from abc import ABC, abstractmethod

class Notificador(ABC):
    """Interface abstrata para notificações"""
    @abstractmethod
    def enviar(self, destinatario: str, mensagem: str):
        """Método abstrato para envio de notificações"""
        pass

# Implementação concreta para notificação por email
class NotificadorEmail(Notificador):
    def enviar(self, destinatario: str, mensagem: str):
        """Envia notificação por email (simulado com print)"""
        print(f"Enviando email para {destinatario}: {mensagem}")

# Implementação concreta para notificação por SMS
class NotificadorSMS(Notificador):
    def enviar(self, destinatario: str, mensagem: str):
        """Envia notificação por SMS (simulado com print)"""
        print(f"Enviando SMS para {destinatario}: {mensagem}")