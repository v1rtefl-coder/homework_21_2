from http.server import HTTPServer, BaseHTTPRequestHandler


class SimpleHTTPHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        """Обработка GET-запросов"""
        try:
            # Читаем HTML-файл с контактами
            with open('contacts.html', 'r', encoding='utf-8') as file:
                html_content = file.read()

            # Отправляем успешный статус
            self.send_response(200)

            # Устанавливаем заголовок Content-type как text/html
            self.send_header('Content-type', 'text/html')
            self.end_headers()

            # Отправляем содержимое HTML-файла
            self.wfile.write(html_content.encode('utf-8'))

            print(f" Запрос обработан: {self.path}")

        except FileNotFoundError:
            # Если файл не найден, отправляем ошибку 404
            self.send_response(404)
            self.send_header('Content-type', 'text/html')
            self.end_headers()

            error_message = """
            <!DOCTYPE html>
            <html lang="ru">
            <head>
                <meta charset="UTF-8">
                <title>Ошибка 404</title>
                <style>
                    body { font-family: Arial; text-align: center; padding: 50px; }
                    h1 { color: #dc3545; }
                </style>
            </head>
            <body>
                <h1>Ошибка 404</h1>
                <p>Файл contacts.html не найден!</p>
            </body>
            </html>
            """
            self.wfile.write(error_message.encode('utf-8'))
            print(f" Файл contacts.html не найден")

        except Exception as e:
            # Обработка других ошибок
            self.send_response(500)
            self.send_header('Content-type', 'text/html')
            self.end_headers()

            error_message = f"""
            <!DOCTYPE html>
            <html lang="ru">
            <head>
                <meta charset="UTF-8">
                <title>Ошибка сервера</title>
                <style>
                    body {{ font-family: Arial; text-align: center; padding: 50px; }}
                    h1 {{ color: #dc3545; }}
                </style>
            </head>
            <body>
                <h1>Ошибка сервера</h1>
                <p>{str(e)}</p>
            </body>
            </html>
            """
            self.wfile.write(error_message.encode('utf-8'))
            print(f" Ошибка: {str(e)}")


def run_server(port=3000):
    """Запуск сервера"""
    server_address = ('', port)
    httpd = HTTPServer(server_address, SimpleHTTPHandler)
    print(f" Сервер запущен на порту {port}")
    print(f" Откройте в браузере: http://localhost:{port}")
    print("  Для остановки нажмите Ctrl+C")

    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\n Сервер остановлен")
        httpd.server_close()


if __name__ == '__main__':
    run_server()
