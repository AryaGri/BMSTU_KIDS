"""
Бэкенд для разработки: сохраняет письма в файлы и HTML-версию отдельно
для удобного перехода по ссылкам восстановления пароля.
"""
import os
from django.core.mail.backends.filebased import EmailBackend as FileEmailBackend


class EmailBackend(FileEmailBackend):
    def write_message(self, message):
        super().write_message(message)

        # Сохраняем HTML-часть отдельно — откройте .html в браузере для кликабельной ссылки
        mime_msg = message.message()
        if mime_msg.is_multipart():
            for part in mime_msg.walk():
                if part.get_content_type() == 'text/html':
                    path = self.stream.name
                    html_path = os.path.splitext(path)[0] + '.html'
                    with open(html_path, 'wb') as f:
                        f.write(part.get_payload(decode=True))
                    break
