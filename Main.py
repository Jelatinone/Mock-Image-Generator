###------------------ IMPORTS ------------------###
from flask import Flask, render_template_string
import webbrowser

###------------------ SETUP ------------------ ###
WebApplication: Flask = Flask(__name__, static_folder='static')  # Specify the static folder

"""
This specifies the exact HTML, CSS styling content and JS that operate the main website processes
"""
HTML_CONTENT: str = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Quant</title>
    <style>
        body {
            margin: 0;
            overflow: hidden;
            display: flex;
            align-items: center;
            justify-content: center;
            height: 100vh;
            position: relative;
        }

        #background-container {
            width: 100%;
            height: 100%;
            background-size: cover;
            background-position: center;
            transition: opacity 2s ease-in-out;
        }

        #generate-btn {
            position: fixed;
            bottom: 20px;
            left: 50%;
            transform: translateX(-50%);
            padding: 10px 20px;
            font-size: 16px;
            background-color: #3498db;
            color: #fff;
            border: none;
            cursor: pointer;
            border-radius: 5px;
            transition: background-color 0.3s ease, opacity 0.3s ease;
            z-index: 2;
        }

        #download-btn {
            position: fixed;
            bottom: 20px;
            left: calc(50% + 750px);
            transform: translateX(-50%);
            padding: 10px 20px;
            font-size: 16px;
            background-color: #2ecc71;
            color: #fff;
            border: none;
            cursor: pointer;
            border-radius: 5px;
            transition: background-color 0.3s ease, opacity 0.3s ease;
            z-index: 2;
        }

        #download-link {
            display: none;
        }

        #overlay-image {
            position: absolute;
            top: 0;
            left: 0;
            width: 100%;
            height: 100%;
            object-fit: cover;
            z-index: 1;
        }
    </style>
</head>
<body>
    <div id="background-container"></div>
    <img id="overlay-image" src="{{ url_for('static', filename='ChristmasBorder.png') }}" alt="Christmas Border">
    <button id="generate-btn" onclick="generateBackground()">Generate Background</button>
    <button id="download-btn" onclick="downloadBackground()">Download</button>
    <a id="download-link" download="background.jpg"></a>

    <script>
        async function generateBackground() {
            const button = document.getElementById('generate-btn');
            button.disabled = true;
            button.style.backgroundColor = '#ccc';

            document.getElementById('background-container').style.opacity = '0';

            const seed = generateRandomSeed(2);
            const imageUrl = `https://source.unsplash.com/1920x1080/?${seed}`;

            await sleep(1000);

            document.getElementById('background-container').style.backgroundImage = `url('${imageUrl}')`;

            await sleep(500);

            document.getElementById('background-container').style.opacity = '1';

            await sleep(500);

            button.disabled = false;
            button.style.backgroundColor = '#3498db';
        }

        function downloadBackground() {
            const backgroundContainer = document.getElementById('background-container');
            const imageUrl = getComputedStyle(backgroundContainer).backgroundImage.slice(5, -2);
            const overlayImage = document.getElementById('overlay-image').src;

            const canvas = document.createElement('canvas');
            const context = canvas.getContext('2d');
            const background = new Image();
            const overlay = new Image();

            background.src = imageUrl;
            overlay.src = overlayImage;

            canvas.width = window.innerWidth;
            canvas.height = window.innerHeight;

            context.drawImage(background, 0, 0, window.innerWidth, window.innerHeight);
            context.drawImage(overlay, 0, 0, window.innerWidth, window.innerHeight);

            const dataURL = canvas.toDataURL('image/jpeg');
            const link = document.getElementById('download-link');
            link.href = dataURL;
            link.click();
        }

        function sleep(ms) {
            return new Promise(resolve => setTimeout(resolve, ms));
        }

        function generateRandomSeed(length) {
            const characters = 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789';
            let seed = '';
            for (let i = 0; i < length; i++) {
                seed += characters.charAt(Math.floor(Math.random() * characters.length));
            }
            return seed;
        }

        generateBackground();
    </script>
</body>
</html>

"""

###------------------ RUN CODE ------------------###
@WebApplication.route('/')
def index():
    return render_template_string(HTML_CONTENT)

if __name__ == '__main__':
    webbrowser.open('http://127.0.0.1:5000')
    WebApplication.run(debug=True)
