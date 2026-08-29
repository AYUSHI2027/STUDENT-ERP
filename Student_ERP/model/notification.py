from abc import ABC, abstractmethod

class Notification(ABC):
    @abstractmethod
    def send(self, message):
        pass

class EmailNotification(Notification):
    def send(self, message):
        print(message)
        print("Email Sent")

class WhatsAppNotification(Notification):
    def send(self, message):
        print(message)
        print("WhatsApp Message Sent")

class SMSNotification(Notification):
    def send(self, message):
        print(message)
        print("SMS Sent")


        