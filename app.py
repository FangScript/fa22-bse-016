from flask import Flask, render_template_string

app = Flask(__name__)

@app.route('/')
def home():
    return render_template_string('''
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>CI/CD Demo App</title>
        <style>
            body {
                font-family: Arial, sans-serif;
                max-width: 800px;
                margin: 0 auto;
                padding: 20px;
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                color: white;
                min-height: 100vh;
            }
            .container {
                background: rgba(255, 255, 255, 0.1);
                padding: 30px;
                border-radius: 10px;
                backdrop-filter: blur(10px);
            }
            h1 {
                text-align: center;
                margin-bottom: 30px;
            }
            .feature {
                background: rgba(255, 255, 255, 0.2);
                margin: 15px 0;
                padding: 15px;
                border-radius: 5px;
            }
        </style>
    </head>
    <body>
        <div class="container">
            <h1>🚀 CI/CD Demo Application</h1>
            <p>Welcome to our automated deployment demo! This application is deployed using CI/CD pipeline.</p>
            
            <div class="feature">
                <h3>✅ Automated Deployment</h3>
                <p>This app is automatically built and deployed whenever code is pushed to the repository.</p>
            </div>
            
            <div class="feature">
                <h3>🐳 Docker Container</h3>
                <p>Running in a Docker container for consistent deployment across environments.</p>
            </div>
            
            <div class="feature">
                <h3>⚡ GitHub Actions</h3>
                <p>Powered by GitHub Actions for continuous integration and deployment.</p>
            </div>
        </div>
    </body>
    </html>
    ''')

@app.route('/health')
def health():
    return {'status': 'healthy', 'message': 'CI/CD pipeline is working!'}

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
