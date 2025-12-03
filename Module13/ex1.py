from flask import Flask, jsonify

app = Flask(__name__)

def is_prime(number):
    if number < 2:
        return False

    for test in range(2, int(number**0.5) + 1):
        if number % test == 0:
            return False

    return True

@app.route("/prime_number/<int:number>")
def check_prime(number):
    response = {
        "Number": number,
        "isPrime": is_prime(number)
    }
    return jsonify(response)

if __name__ == "__main__":
    print("Server is running... Try: http://127.0.0.1:5000/prime_number/31")
    app.run(debug=True)
