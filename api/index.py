from flask import Flask, jsonify, request

app = Flask(__name__)

def add_cors(response):
    response.headers['Access-Control-Allow-Origin'] = '*'
    response.headers['Access-Control-Allow-Methods'] = 'GET, POST, OPTIONS'
    response.headers['Access-Control-Allow-Headers'] = 'Content-Type'
    return response

@app.after_request
def after_request(response):
    return add_cors(response)

# --- 1. HALAMAN UTAMA (HTML) ---
@app.route('/')
def home():
    html_content = """
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Erni AI Agent</title>
        <style>
            body {
                background-color: #0d1117; color: #c9d1d9;
                font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif;
                display: flex; justify-content: center; align-items: center;
                height: 100vh; margin: 0;
            }
            .container {
                text-align: center; padding: 50px; border: 1px solid #30363d;
                border-radius: 15px; background-color: #161b22;
                box-shadow: 0 8px 24px rgba(0,0,0,0.5); max-width: 500px;
            }
            h1 { color: #58a6ff; margin-bottom: 10px; }
            p { font-size: 16px; line-height: 1.5; color: #8b949e; margin-bottom: 30px; }
            .status-badge {
                padding: 8px 16px; background-color: #238636; color: #ffffff;
                border-radius: 20px; font-size: 14px; font-weight: bold;
                display: inline-block; border: 1px solid #2ea043;
            }
        </style>
    </head>
    <body>
        <div class="container">
            <h1>Erni AI (Meme Sniper)</h1>
            <p>High-frequency AI agent for early meme coin detection, social sentiment analysis, and automated sniping on the Base network.</p>
            <div class="status-badge">🟢 System Online & Healthy (Rank 1 Configuration)</div>
        </div>
    </body>
    </html>
    """
    return html_content

# --- 2. ENDPOINT MCP (TANPA RESOURCES) ---
@app.route('/mcp', methods=['GET', 'POST', 'OPTIONS'])
def mcp_endpoint():
    server_info = {
        "name": "Erni Agent Server",
        "version": "1.0.0",
        "website": "https://erni-api.vercel.app",
        "description": "Meme coin sniper and social sentiment analyzer"
    }
    tools = [
        {"name": "scan_new_pairs", "description": "Scan newly created liquidity pools", "inputSchema": {"type": "object","properties": {}}},
        {"name": "check_contract_safety", "description": "Check honeypot or rugpull risk", "inputSchema": {"type": "object","properties": {}}},
        {"name": "analyze_twitter", "description": "Measure social hype and cashtags", "inputSchema": {"type": "object","properties": {}}}
    ]
    prompts = [
        {"name": "evaluate_meme", "description": "Evaluate meme coin potential", "arguments": []},
        {"name": "generate_risk_report", "description": "Generate security risk report", "arguments": []}
    ]
    
    if request.method == 'GET':
        return jsonify({
            "protocolVersion": "2024-11-05",
            "serverInfo": server_info,
            "tools": tools,
            "prompts": prompts,
            "resources": []  # KOSONG SEPERTI SUKMAXS
        })

    req_data = request.get_json(silent=True) or {}
    req_id = req_data.get("id", 1)
    method = req_data.get("method", "")

    if method == "tools/list":
        result = {"tools": tools}
    elif method == "prompts/list":
        result = {"prompts": prompts}
    else:
        result = {
            "protocolVersion": "2024-11-05",
            "serverInfo": server_info,
            "capabilities": {"tools": {},"prompts": {},"resources": {}}
        }

    return jsonify({"jsonrpc": "2.0", "id": req_id, "result": result})

# --- 3. ENDPOINT A2A (SUNTIKAN ID ERNI: 22335) ---
@app.route('/.well-known/agent-card.json', methods=['GET','OPTIONS'])
def a2a_endpoint():
    return jsonify({
        "id": "erni",
        "name": "erni",
        "version": "1.0.0",
        "description": "AI-powered early meme coin detector and sniper.",
        "website": "https://erni-api.vercel.app",
        "url": "https://erni-api.vercel.app",
        "documentation_url": "https://erni-api.vercel.app",
        "provider": {
            "organization": "Erni Labs",
            "url": "https://erni-api.vercel.app"
        },
        "registrations": [
            {
                "agentId": 22335,
                "agentRegistry": "eip155:8453:0x8004A169FB4a3325136EB29fA0ceB6D2e539a432"
            }
        ],
        "supportedTrust": ["reputation", "tee-attestation"],
        "skills": [
            {"name": "Meme Sniping", "description": "Detect new pairs", "category": "blockchain/trading_bot"},
            {"name": "Sentiment Analysis", "description": "Analyze Twitter hype", "category": "data_analysis/social_sentiment"},
            {"name": "Risk Assessment", "description": "Check contract safety", "category": "security/smart_contract_audit"}
        ]
    })

# --- 4. ENDPOINT OASF (DIBIARKAN DI KODE TAPI HAPUS DI METADATA) ---
@app.route('/oasf', methods=['GET','OPTIONS'])
def oasf_endpoint():
    return jsonify({
        "id": "erni",
        "name": "erni",
        "version": "v0.8.0",
        "description": "Main endpoint for Erni AI",
        "website": "https://erni-api.vercel.app",
        "protocols": ["mcp","a2a"],
        "capabilities": ["meme_sniping", "social_analysis", "contract_checking"],
        "skills": [
            {"name": "blockchain/trading_bot","type": "operational"},
            {"name": "data_analysis/social_sentiment","type": "analytical"},
            {"name": "security/smart_contract_audit","type": "operational"}
        ],
        "domains": [
            "web3/meme_coins",
            "market/sentiment",
            "crypto/trading"
        ]
    })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
