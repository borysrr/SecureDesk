from app import create_app
from werkzeug.serving import WSGIRequestHandler

app = create_app()


# F-01: Prevent server version disclosure
class SecureRequestHandler(WSGIRequestHandler):

    def version_string(self):
        return "SecureDesk"


if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=5001,
        debug=False,
        request_handler=SecureRequestHandler
    )
