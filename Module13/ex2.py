from flask import Flask, jsonify

app = Flask(__name__)

airport_db = {
    "EFHK": {"Name": "Helsinki-Vantaa Airport", "Location": "Helsinki"},
    "EGLL": {"Name": "London Heathrow Airport", "Location": "London"},
    "KJFK": {"Name": "John F. Kennedy International Airport", "Location": "New York"},
    "EDDF": {"Name": "Frankfurt Airport", "Location": "Frankfurt"}
}

@app.route("/airport/<string:icao_code>")
def get_airport_info(icao_code):
    icao_code = icao_code.upper()

    if icao_code in airport_db:
        response = {
            "ICAO": icao_code,
            "Name": airport_db[icao_code]["Name"],
            "Location": airport_db[icao_code]["Location"]
        }
    else:
        response = {
            "ICAO": icao_code,
            "Name": "Unknown",
            "Location": "Unknown"
        }

    return jsonify(response)

if __name__ == "__main__":
    print("Server is running... Try: http://127.0.0.1:5000/airport/EFHK")
    app.run(debug=True)
