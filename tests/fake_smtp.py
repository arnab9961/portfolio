"""A tiny SMTP sink for tests and local trials of the contact form.

Run ``python tests/fake_smtp.py`` and point the app at it with
``SMTP_HOST=127.0.0.1 SMTP_PORT=8025 SMTP_SECURITY=none``.
It accepts mail and prints it; nothing is ever delivered.
"""

import socketserver
import threading


class _Handler(socketserver.StreamRequestHandler):
    def handle(self) -> None:
        def reply(line: str) -> None:
            self.wfile.write(line.encode() + b"\r\n")

        reply("220 fake-smtp")
        while raw := self.rfile.readline():
            command = raw.decode(errors="replace").strip().upper()
            if command.startswith(("EHLO", "HELO")):
                reply("250 fake-smtp")
            elif command == "DATA":
                reply("354 end with .")
                lines = []
                while (line := self.rfile.readline()) not in (b".\r\n", b""):
                    lines.append(line)
                message = b"".join(lines).decode(errors="replace")
                self.server.messages.append(message)
                if self.server.echo:
                    print(message, flush=True)
                reply("250 queued")
            elif command == "QUIT":
                reply("221 bye")
                return
            else:
                reply("250 ok")


class FakeSMTP(socketserver.ThreadingTCPServer):
    daemon_threads = True

    def __init__(self, port: int = 0, echo: bool = False) -> None:
        super().__init__(("127.0.0.1", port), _Handler)
        self.messages: list[str] = []
        self.echo = echo

    def start(self) -> "FakeSMTP":
        threading.Thread(target=self.serve_forever, daemon=True).start()
        return self


if __name__ == "__main__":
    with FakeSMTP(8025, echo=True) as server:
        print("Fake SMTP listening on 127.0.0.1:8025", flush=True)
        server.serve_forever()
