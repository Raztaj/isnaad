from flask import Flask, render_template, abort
import os

app = Flask(__name__)

def get_icon_for_file(filename):
    extension = filename.split('.')[-1].lower()
    if extension in ['py', 'js', 'html', 'css']:
        return 'fas fa-code'
    elif extension in ['txt', 'md', 'rst']:
        return 'fas fa-file-alt'
    elif extension in ['png', 'jpg', 'jpeg', 'gif']:
        return 'fas fa-file-image'
    else:
        return 'fas fa-file'

@app.route('/')
def index():
    files_with_icons = []
    for f in os.listdir('.'):
        if os.path.isfile(f):
            files_with_icons.append({
                'name': f,
                'icon': get_icon_for_file(f)
            })
    return render_template('index.html', files=files_with_icons)

@app.route('/view/<path:filename>')
def view_file(filename):
    # Sanitize the filename to prevent path traversal
    safe_path = os.path.abspath(os.path.join(os.getcwd(), filename))
    if not safe_path.startswith(os.getcwd()):
        abort(403) # Forbidden

    if not os.path.exists(safe_path) or not os.path.isfile(safe_path):
        abort(404)

    with open(safe_path, 'r') as f:
        content = f.read()
    return render_template('view.html', content=content, filename=filename)

if __name__ == '__main__':
    app.run(debug=True)
