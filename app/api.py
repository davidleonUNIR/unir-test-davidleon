import http.client
from flask import Flask, make_response
from app import util
from app.calc import Calculator

app = Flask(__name__)
CALCULATOR = Calculator()

HEADERS = {
    "Content-Type": "text/html; charset=utf-8"
}

@app.after_request
def set_security_headers(response):
    response.headers["Content-Security-Policy"] = (
        "default-src 'none'; "
        "object-src 'none'; "
        "base-uri 'none'; "
        "frame-ancestors 'none'; "
        "form-action 'none'"
    )

    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["X-Frame-Options"] = "DENY"
    response.headers["Referrer-Policy"] = "no-referrer"
    response.headers["X-XSS-Protection"] = "1; mode=block"

    for obsolete in ["X-Content-Security-Policy", "X-WebKit-CSP"]:
        if obsolete in response.headers:
            del response.headers[obsolete]

    response.headers["Server"] = ""

    return response


@app.route("/")
def hello():
    html = "<!doctype html><html><head><title>Calculator</title></head><body>Hello from The Calculator!</body></html>"
    return (html, http.client.OK, HEADERS)

@app.route("/calc/add/<op_1>/<op_2>", methods=["GET"])
def add(op_1, op_2):
    try:
        n1, n2 = util.convert_to_number(op_1), util.convert_to_number(op_2)
        return ("{}".format(CALCULATOR.add(n1, n2)), http.client.OK, HEADERS)
    except TypeError as e:
        return (str(e), http.client.BAD_REQUEST, HEADERS)

@app.route("/calc/substract/<op_1>/<op_2>", methods=["GET"])
def substract(op_1, op_2):
    try:
        n1, n2 = util.convert_to_number(op_1), util.convert_to_number(op_2)
        return ("{}".format(CALCULATOR.substract(n1, n2)), http.client.OK, HEADERS)
    except TypeError as e:
        return (str(e), http.client.BAD_REQUEST, HEADERS)

@app.errorhandler(404)
def not_found(e):
    resp = make_response("<!doctype html><title>Not found</title>Not found", 404)
    resp.headers.update(HEADERS)
    return resp

@app.errorhandler(405)
def method_not_allowed(e):
    resp = make_response("<!doctype html><title>Method Not Allowed</title>", 405)
    resp.headers.update(HEADERS)
    return resp

@app.errorhandler(500)
def server_error(e):
    resp = make_response("<!doctype html><title>Server Error</title>", 500)
    resp.headers.update(HEADERS)
    return resp
