from flask import Flask, request, send_file
import os
from moviepy.editor import VideoFileClip
import moviepy.video.fx.all as vfx

app = Flask(__name__)

@app.route('/')
def home():
    return "The Factory is Online!"

@app.route('/process', methods=['POST'])
def process():
    if 'video' not in request.files:
        return "Error: No video file uploaded", 400
    
    input_path = "input.mp4"
    output_path = "output.mp4"
    
    try:
        file = request.files['video']
        file.save(input_path)
        
        # تحميل الفيديو
        clip = VideoFileClip(input_path)
        
        # كسر البصمة الرقمية بطريقة آمنة (التوافقية العالية)
        # 1. عكس الفيديو يميناً ويساراً
        processed = clip.fx(vfx.mirror_x)
        # 2. تسريع طفيف جداً 1% لكسر التوقيت الزمني
        processed = processed.fx(vfx.speedx, 1.01)
        
        # تصدير الفيديو بجودة عالية وتوافق مع تيك توك
        processed.write_videofile(output_path, codec="libx264", audio_codec="aac", temp_audiofile='temp-audio.m4a', remove_temp=True)
        
        clip.close()
        processed.close()
        
        return send_file(output_path)
        
    except Exception as e:
        return f"Error details: {str(e)}", 500
    finally:
        # تنظيف الملفات المؤقتة لتوفير مساحة السيرفر
        if os.path.exists(input_path): os.remove(input_path)

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=8080)
