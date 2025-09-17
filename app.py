from flask import Flask, render_template, request, send_file
import instaloader
import os
import uuid

app = Flask(__name__)

# Home page with form
@app.route('/')
def index():
    return render_template('index.html')

# Handle download request
@app.route('/download', methods=['POST'])
def download():
    url = request.form['url']
    loader = instaloader.Instaloader(dirname_pattern="downloads", save_metadata=False, download_video_thumbnails=False)

    try:
        shortcode = url.split("/")[-2]  # extract shortcode from URL
        post = instaloader.Post.from_shortcode(loader.context, shortcode)

        filename = f"downloads/{uuid.uuid4()}.mp4" if post.is_video else f"downloads/{uuid.uuid4()}.jpg"
        loader.download_post(post, target="downloads")

        # Find the actual downloaded file
        for f in os.listdir("downloads"):
            if f.endswith(".mp4") or f.endswith(".jpg"):
                return send_file(os.path.join("downloads", f), as_attachment=True)

        return "Download failed!"
    except Exception as e:
        return f"Error: {e}"

if __name__ == "__main__":
    app.run(debug=True)
