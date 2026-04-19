from flask import Flask, jsonify
import cloudscraper

app = Flask(__name__)

# Cloudflare bypass session
scraper = cloudscraper.create_scraper()

@app.route("/ranking/<uid>")
def get_ranking(uid):
    url = f"https://akasha.cv/api/getCalculationsForUser/{uid}"

    try:
        res = scraper.get(url, timeout=15)

        if res.status_code != 200:
            return jsonify({"error": "Akasha failed"}), 500

        data = res.json()

        # OPTIONAL: clean data (reduce size)
        cleaned = {}

        for char in data.get("data", []):
            cid = str(char.get("characterId"))

            cleaned[cid] = {
                "rank": char.get("rank"),
                "outOf": char.get("outOf"),
                "percent": char.get("percent")
            }

        return jsonify(cleaned)

    except Exception as e:
        return jsonify({"error": str(e)}), 500


if __name__ == "__main__":
    app.run()