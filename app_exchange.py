from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route('/')
def home():
    return "Welcome to the USD to INR currency converter API!"
USD_TO_INR_RATE = 87
@app.route('/convert')
def convert_currency():
    # Accept usd as query parameter, e.g. /convert?usd=10
    usd_amount = request.args.get('usd')
    if usd_amount is None:
        return jsonify({"error": "Please provide a valid 'usd' query parameter. Example: /convert?usd=10"}), 400
    try:
        usd_value = float(usd_amount)
    except (ValueError, TypeError):
        return jsonify({"error": "Invalid amount provided. Please provide a numeric value."}), 400

    inr_value = usd_value * USD_TO_INR_RATE

    return jsonify({
        'usd': usd_value,
        'inr': round(inr_value, 2),
        'exchange_rate': USD_TO_INR_RATE
    })


if __name__ == '__main__':
    app.run(debug=True)