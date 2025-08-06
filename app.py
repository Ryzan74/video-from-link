from flask import Flask, request, send_file, render_template
from moviepy.editor import ImageClip, concatenate_videoclips
import requests
from io import BytesIO

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        image_url = request.form['image_url']
        response = requests.get(image_url)
        img_bytes = BytesIO(response.content)
        
        # Membuat video dari gambar
        clip = ImageClip(img_bytes).set_duration(5)  # 5 detik
        video = concatenate_videoclips([clip])
        video_path = "output.mp4"
        video.write_videofile(video_path, fps=24)
        
        return send_file(video_path, as_attachment=True)
    return render_template('index.html')

if __name__ == '__main__':
    app.run(debug=True)