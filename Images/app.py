"""Petite API Flask pour exposer la conversion de devises.
Usage rapide :
  python -m venv venv
  venv\Scripts\Activate.ps1   # sous PowerShell
  pip install -r requirements.txt
  python app.py
Ensuite : http://127.0.0.1:5000/convert?amount=100&from=euro&to=usd
"""
from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import os

app = Flask(__name__)
CORS(app)

RATES = {
    'euro': {'usd': 1.03, 'xof': 655.0, 'jpy': 160.5},
}
RATES['usd'] = {'euro': 1 / RATES['euro']['usd'], 'xof': 600.0, 'jpy': 146.5}
RATES['xof'] = {'euro': 1 / RATES['euro']['xof'], 'usd': 1 / RATES['usd']['xof'] if 'xof' in RATES['usd'] else 1/600.0, 'jpy': 0.245}
RATES['jpy'] = {'euro': 1 / RATES['euro']['jpy'], 'usd': 1 / RATES['usd']['jpy'] if 'jpy' in RATES['usd'] else 1/146.5, 'xof': 1 / 0.245}

@app.route('/convert')
def convert_route():
    try:
        amount = float(request.args.get('amount', '0'))
    except ValueError:
        app.logger.warning('Bad amount: %s', request.args.get('amount'))
        return jsonify({'error': 'amount must be numeric'}), 400
    frm = request.args.get('from', '').lower()
    to = request.args.get('to', '').lower()
    app.logger.info('Convert request: amount=%s from=%s to=%s', amount, frm, to)
    if not frm or not to:
        return jsonify({'error': "params 'from' and 'to' required"}), 400
    if frm == to:
        return jsonify({'amount': amount, 'from': frm, 'to': to, 'result': amount})
    if frm not in RATES or to not in RATES[frm]:
        app.logger.warning('Conversion not supported: %s -> %s', frm, to)
        return jsonify({'error': 'conversion not supported', 'supported': list(RATES.keys())}), 400
    try:
        res = amount * RATES[frm][to]
        return jsonify({'amount': amount, 'from': frm, 'to': to, 'result': round(res, 2)})
    except Exception as e:
        app.logger.exception('Error during conversion')
        return jsonify({'error': 'internal server error'}), 500


@app.route('/')
def root():
    # Sert le fichier ondex.html depuis le dossier de travail
    base = os.path.dirname(os.path.abspath(__file__))
    return send_from_directory(base, 'ondex.html')


@app.route('/<path:filename>')
def static_files(filename):
    base = os.path.dirname(os.path.abspath(__file__))
    return send_from_directory(base, filename)

if __name__ == '__main__':
    app.run(debug=True)
