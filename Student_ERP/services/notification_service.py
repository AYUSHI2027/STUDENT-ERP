class NotificationService:
    def send_message(self, notif_type, message):
        notif_type.send(message)


