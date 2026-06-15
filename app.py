from flask import Flask, request, render_template_string
import subprocess, os

app = Flask(__name__)

HTML = '''
<!DOCTYPE html>
<html>
<head>
    <title>DPI Engine</title>
    <style>
        body { font-family: Arial; max-width: 800px; margin: 50px auto; background: #0d1117; color: #c9d1d9; }
        h1 { color: #58a6ff; }
        input, button { padding: 10px; margin: 10px 0; width: 100%; border-radius: 6px; border: 1px solid #30363d; background: #161b22; color: #c9d1d9; }
        button { background: #238636; color: white; cursor: pointer; border: none; font-size: 16px; }
        pre { background: #161b22; padding: 20px; border-radius: 6px; overflow-x: auto; border: 1px solid #30363d; white-space: pre-wrap; }
        .blocked { color: #f85149; }
        .detected { color: #3fb950; }
    </style>
</head>
<body>
    <h1>🔍 DPI Engine — Packet Analyzer</h1>
    <p>Upload a .pcap file to analyze network traffic and detect applications.</p>
    <form method="POST" enctype="multipart/form-data">
        <input type="file" name="pcap" accept=".pcap" required>
        <input type="text" name="block_apps" placeholder="Apps to block (e.g. YouTube, TikTok)">
        <button type="submit">▶ Run DPI Engine</button>
    </form>
    {% if output %}
    <h2>Results:</h2>
    <pre>{{ output }}</pre>
    {% endif %}
</body>
</html>
'''

@app.route('/', methods=['GET', 'POST'])
def index():
    output = None
    if request.method == 'POST':
        f = request.files['pcap']
        block_apps = request.form.get('block_apps', '')
        
        # Save uploaded file
        input_path = '/tmp/input.pcap'
        output_path = '/tmp/output.pcap'
        f.save(input_path)
        
        # Build command
        cmd = ['./dpi_simple', input_path, output_path]
        for app_name in block_apps.split(','):
            app_name = app_name.strip()
            if app_name:
                cmd += ['--block-app', app_name]
        
        # Run engine
        result = subprocess.run(cmd, capture_output=True, text=True)
        output = result.stdout or result.stderr

    return render_template_string(HTML, output=output)

if __name__ == '__main__':
    app.run(debug=True, port=5000)
