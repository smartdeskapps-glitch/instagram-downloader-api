from flask import Flask, request, jsonify
import yt_dlp

app = Flask(__name__)

@app.route('/', methods=['GET'])
def extraer():
    url_ig = request.args.get('url')
    if not url_ig:
        return "Servidor API Activo. Agrega ?url=LINK al final.", 200

    ydl_opts = {'quiet': True, 'skip_download': True, 'no_warnings': True}

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url_ig, download=False)
            # Intenta obtener el link directo de video o foto
            link = info.get('url') or (info.get('entries')[0].get('url') if 'entries' in info else None)

            if link:
                return jsonify({"success": True, "url_descarga": link}), 200
            return jsonify({"success": False, "error": "No se encontró el link"}), 404
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)